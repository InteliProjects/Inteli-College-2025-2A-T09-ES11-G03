from typing import List, Dict, Any
import pandas as pd
from prefect import flow, task, get_run_logger
from prefect.task_runners import SequentialTaskRunner
import time
import os
from prometheus_client import start_http_server, Counter

from custom_scripts.implantacaoAgricola.transform import DataTransformer
from custom_scripts.adubacao import AdubacaoProcessor
from custom_scripts.tratamento_semente import PlanilhaProcessor

from src.config import get_config
from src.connectors.minio_connector import MinIOConnector
from src.connectors.clickhouse_connector import ClickHouseConnector
from src.processors.data_processor import DataProcessor
from src.logging_config import init_logging

#Cria metricas Prometheus
files_processed = Counter("etl_files_processed_total", "Total de arquivos processados")

#Contador de erros
files_failed = Counter("etl_files_failed_total", "Número de arquivos que falharam no processamento")

# Inicia um servidor HTTP que expõe as métricas (porta 8000)
start_http_server(8000)

@task(retries=3, retry_delay_seconds=10)
def initialize_connectors():
    """Initialize MinIO and ClickHouse connectors."""
    logger = get_run_logger()
    config = get_config()
    
    logger.info("Initializing connectors...")
    minio_conn = MinIOConnector(config)
    clickhouse_conn = ClickHouseConnector(config)
    
    return minio_conn, clickhouse_conn, config


@task(retries=2)
def get_unprocessed_files(minio_conn: MinIOConnector) -> List[str]:
    """Get list of unprocessed files from MinIO."""
    logger = get_run_logger()
    
    logger.info("Fetching unprocessed files...")
    files = minio_conn.get_unprocessed_files()
    logger.info(f"Found {len(files)} unprocessed files")
    
    return files


@task(retries=3, retry_delay_seconds=5)
def process_file(
    file_path: str,
    minio_conn: MinIOConnector,
    clickhouse_conn: ClickHouseConnector,
    processor: DataProcessor
) -> Dict[str, Any]:
    logger = get_run_logger()
    
    try:
        logger.info(f"Processing file: {file_path}")
        
        # Download file from MinIO
        file_data = minio_conn.get_object(file_path)
        
        # Calculate file hash
        file_hash = processor.calculate_file_hash(file_data)
        
        # Check if already processed
        if clickhouse_conn.is_file_processed(file_hash):
            logger.info(f"File already processed: {file_path}")
            return {
                'file': file_path,
                'status': 'skipped',
                'reason': 'already_processed'
            }
        
        ENABLE_IMPLANTACAO = os.getenv("ENABLE_IMPLANTACAO_2016_2024", "true").lower() == "true"

        # Detecta pipeline pelo nome do arquivo
        file_name = os.path.basename(file_path)

        if "04-Implantacao_Agricola_2016a2024" in file_name and ENABLE_IMPLANTACAO:
            logger.info("Rodando Pipeline 04-Implantacao_Agricola_2016a2024")
            transformer = DataTransformer(file_data, file_path)
            records = transformer.transform()
            logger.info("Pipeline 04-Implantacao_Agricola_2016a2024 completa")

        elif "Adubacao" in file_name:
            logger.info("Rodando Pipeline Adubacao")
            adubacao_processor = AdubacaoProcessor(file_data)
            records = adubacao_processor.process()
            logger.info("Pipeline Adubacao completa")

        elif "TratamentoSemente" in file_name:
            logger.info("Rodando Pipeline Tratamento de Semente")
            ts_processor = PlanilhaProcessor(file_data, file_path)
            records = ts_processor.process()
            logger.info("Pipeline Tratamento de Semente completa")

        else:
            logger.info("Rodando Pipeline genérico DataProcessor")
            records = processor.process_file(file_data, file_path)
        
        if not records:
            logger.warning(f"No records extracted from {file_path}")
            return {
                'file': file_path,
                'status': 'empty',
                'records': 0
            }
        
        # Insert raw data to ClickHouse
        rows_inserted = clickhouse_conn.insert_raw_data(records, file_path)
        
        # Convert to DataFrame for processing
        df = pd.DataFrame(records)
        if 'value' not in df.columns:
            df['value'] = df.apply(lambda row: str(row), axis=1)
        
        # Insert processed data with aggregations
        clickhouse_conn.insert_processed_data(df, file_path, file_hash)
        
        # Log processing
        clickhouse_conn.log_file_processing(
            file_name=file_path,
            file_hash=file_hash,
            rows_processed=rows_inserted,
            status="success"
        )
        
        # Mark file as processed in MinIO
        minio_conn.mark_as_processed(file_path)
        
        logger.info(f"Successfully processed {file_path}: {rows_inserted} records")

        files_processed.inc()

        
        return {
            'file': file_path,
            'status': 'success',
            'records': rows_inserted
        }
        
    except Exception as e:
        logger.error(f"Error processing {file_path}: {e}")
        files_failed.inc()
        
        # Log failure
        clickhouse_conn.log_file_processing(
            file_name=file_path,
            file_hash="error",
            rows_processed=0,
            status="failed",
            error_message=str(e)
        )
        
        return {
            'file': file_path,
            'status': 'failed',
            'error': str(e)
        }


@task
def generate_statistics(clickhouse_conn: ClickHouseConnector) -> Dict[str, Any]:
    """Generate processing statistics."""
    logger = get_run_logger()
    
    logger.info("Generating statistics...")
    stats = clickhouse_conn.get_statistics()
    
    logger.info(f"Statistics: {stats}")
    return stats


@flow(name="ETL Pipeline", task_runner=SequentialTaskRunner())
def etl_pipeline():
    """Main ETL pipeline flow."""
    logger = get_run_logger()
    
    logger.info("Starting ETL Pipeline")
    
    # Initialize
    minio_conn, clickhouse_conn, config = initialize_connectors()
    processor = DataProcessor()
    
    # Get unprocessed files
    files = get_unprocessed_files(minio_conn)
    
    if not files:
        logger.info("No files to process")
        return
    
    # Process files
    results = []
    for file_path in files:
        result = process_file(file_path, minio_conn, clickhouse_conn, processor)
        results.append(result)
    
    # Generate statistics
    stats = generate_statistics(clickhouse_conn)
    
    # Summary
    successful = sum(1 for r in results if r['status'] == 'success')
    failed = sum(1 for r in results if r['status'] == 'failed')
    skipped = sum(1 for r in results if r['status'] == 'skipped')
    
    logger.info(f"Pipeline completed: {successful} successful, {failed} failed, {skipped} skipped")
    logger.info(f"Database statistics: {stats}")
    
    return {
        'processed': results,
        'statistics': stats,
        'summary': {
            'successful': successful,
            'failed': failed,
            'skipped': skipped
        }
    }


@flow(name="Continuous ETL Pipeline")
def continuous_etl_pipeline(interval_seconds: int = 60):
    """Continuous ETL pipeline that runs periodically."""
    logger = get_run_logger()
    
    logger.info(f"Starting continuous ETL pipeline with {interval_seconds}s interval")
    
    while True:
        try:
            # Run the ETL pipeline
            result = etl_pipeline()
            
            # Wait before next run
            logger.info(f"Waiting {interval_seconds} seconds before next run...")
            time.sleep(interval_seconds)
            
        except KeyboardInterrupt:
            logger.info("Stopping continuous pipeline...")
            break
        except Exception as e:
            logger.error(f"Pipeline error: {e}")
            logger.info(f"Retrying in {interval_seconds} seconds...")
            time.sleep(interval_seconds)


if __name__ == "__main__":
    # Initialize logging
    config = get_config()
    init_logging(config.log_level)
    
    # Run pipeline
    etl_pipeline()
