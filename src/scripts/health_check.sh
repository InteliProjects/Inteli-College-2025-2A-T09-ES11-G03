#!/bin/bash
set -e

echo "🔍 Verificando saúde dos serviços..."

check_service() {
    local name=$1
    local url=$2
    local timeout=30
    
    echo "Testando $name..."
    if timeout $timeout bash -c "until curl -sf $url; do sleep 2; done"; then
        echo "✅ $name OK"
        return 0
    else
        echo "❌ $name FALHOU"
        return 1
    fi
}

# Verificar cada serviço
check_service "MinIO" "http://localhost:9000/minio/health/live"
check_service "ClickHouse" "http://localhost:8123/ping"  
check_service "Prefect" "http://localhost:4200/api/health"

# Verificar pipeline worker
if docker-compose ps pipeline-worker | grep -q "Up"; then
    echo "✅ Pipeline Worker rodando"
else
    echo "❌ Pipeline Worker parado"
    exit 1
fi

echo "🎉 Todos os serviços estão saudáveis!"