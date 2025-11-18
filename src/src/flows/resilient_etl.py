"""ETL Flow com resiliência simples."""
import time
import os
from typing import List, Dict, Any
from prefect import flow, task, get_run_logger
from prefect.task_runners import SequentialTaskRunner

from src.flows.etl_flow import (
    initialize_connectors, get_unprocessed_files, 
    process_file, generate_statistics
)


def retry_on_failure(max_attempts=3, delay=5):
    """Decorator simples para retry."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            logger = get_run_logger()
            
            for attempt in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_attempts - 1:
                        logger.error(f"Falha após {max_attempts} tentativas: {e}")
                        raise
                    
                    wait_time = delay * (attempt + 1)
                    logger.warning(f"Tentativa {attempt + 1} falhou: {e}. Tentando novamente em {wait_time}s")
                    time.sleep(wait_time)
            
            return None
        return wrapper
    return decorator


@task(retries=3, retry_delay_seconds=10)
@retry_on_failure(max_attempts=5, delay=2)
def safe_initialize_connectors():
    """Inicialização com retry."""
    logger = get_run_logger()
    logger.info("Inicializando conectores com retry...")
    return initialize_connectors()


@task(retries=2)
@retry_on_failure(max_attempts=3, delay=5)
def safe_get_files(minio_conn):
    """Buscar arquivos com retry."""
    logger = get_run_logger()
    logger.info("Buscando arquivos com retry...")
    return get_unprocessed_files(minio_conn)


@task(retries=3, retry_delay_seconds=5)
def safe_process_file(file_path, minio_conn, clickhouse_conn, processor):
    """Processar arquivo com fallback."""
    logger = get_run_logger()
    
    try:
        logger.info(f"Processando {file_path} com segurança...")
        result = process_file(file_path, minio_conn, clickhouse_conn, processor)
        
        # Verificar se o resultado é válido
        if result.get('status') == 'failed':
            logger.warning(f"Processamento falhou para {file_path}: {result.get('error')}")
            # Continuar mesmo com falha para não quebrar o pipeline
        
        return result
        
    except Exception as e:
        logger.error(f"Erro crítico processando {file_path}: {e}")
        # Retornar erro estruturado em vez de quebrar
        return {
            'file': file_path,
            'status': 'failed',
            'error': str(e),
            'records': 0
        }


@flow(name="ETL Resiliente Simples", task_runner=SequentialTaskRunner())
def resilient_etl_simple():
    """Pipeline ETL com resiliência simples."""
    logger = get_run_logger()
    
    logger.info("Iniciando ETL Resiliente")
    
    # Tentativa de inicialização com múltiplas tentativas
    try:
        minio_conn, clickhouse_conn, config = safe_initialize_connectors()
        from src.processors.data_processor import DataProcessor
        processor = DataProcessor()
        logger.info("✅ Conectores inicializados")
    except Exception as e:
        logger.error(f"Falha crítica na inicialização: {e}")
        return {'status': 'critical_failure', 'error': str(e)}
    
    # Buscar arquivos com retry
    try:
        files = safe_get_files(minio_conn)
        logger.info(f"{len(files)} arquivos encontrados")
    except Exception as e:
        logger.error(f"Erro buscando arquivos: {e}")
        files = []
    
    if not files:
        logger.info("Nenhum arquivo para processar")
        try:
            stats = generate_statistics(clickhouse_conn)
            return {'status': 'success', 'processed': [], 'statistics': stats}
        except:
            return {'status': 'success', 'processed': [], 'statistics': {}}
    
    # Processar arquivos com tolerância a falhas
    results = []
    successful = 0
    failed = 0
    
    for file_path in files:
        try:
            result = safe_process_file(file_path, minio_conn, clickhouse_conn, processor)
            results.append(result)
            
            if result.get('status') == 'success':
                successful += 1
                logger.info(f"✅ {file_path} processado com sucesso")
            else:
                failed += 1
                logger.warning(f"⚠️ {file_path} falhou: {result.get('error', 'Erro desconhecido')}")
                
        except Exception as e:
            logger.error(f"Erro inesperado com {file_path}: {e}")
            results.append({
                'file': file_path,
                'status': 'failed', 
                'error': str(e),
                'records': 0
            })
            failed += 1
    
    # Estatísticas finais (com fallback)
    try:
        stats = generate_statistics(clickhouse_conn)
    except Exception as e:
        logger.warning(f"Erro gerando estatísticas: {e}")
        stats = {'error': 'Estatísticas indisponíveis'}
    
    # Status do pipeline
    if successful > 0 and failed == 0:
        pipeline_status = "success"
    elif successful > 0:
        pipeline_status = "partial_success"
    else:
        pipeline_status = "failed"
    
    summary = {
        'successful': successful,
        'failed': failed,
        'total': len(files)
    }
    
    logger.info(f"Pipeline finalizado: {pipeline_status}")
    logger.info(f" Resumo: {summary}")
    
    return {
        'status': pipeline_status,
        'processed': results,
        'statistics': stats,
        'summary': summary
    }


if __name__ == "__main__":
    from src.config import get_config
    from src.logging_config import init_logging
    
    config = get_config()
    init_logging(config.log_level)
    
    resilient_etl_simple()