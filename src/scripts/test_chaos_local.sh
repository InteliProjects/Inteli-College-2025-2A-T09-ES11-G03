#!/bin/bash

echo "🧪 Teste de Chaos Local Simples"

# Verificar se o Docker está rodando
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker não está rodando"
    exit 1
fi

# Subir serviços
echo "🚀 Subindo serviços..."
docker-compose up -d

# Aguardar inicialização
echo "⏳ Aguardando serviços ficarem prontos..."
sleep 60

# Verificar saúde inicial
echo "🔍 Verificando saúde inicial..."
./scripts/health_check.sh

# Executar teste simples de latência
echo "🌪️ Executando teste de latência (30s)..."
timeout 30s docker run --rm -it --network container:minio \
    alpine sh -c "
    apk add --no-cache curl
    while true; do 
        sleep 2
        echo 'Testando conectividade...'
        curl -sf http://localhost:9000/minio/health/live || echo 'MinIO inacessível'
    done
    " &

# Simular latência de rede
echo "⚡ Injetando latência de rede..."
docker exec minio sh -c "
    apk add --no-cache iproute2
    tc qdisc add dev eth0 root netem delay 500ms
    sleep 30
    tc qdisc del dev eth0 root
" 2>/dev/null || echo "Latência não pôde ser aplicada (normal em alguns ambientes)"

sleep 35

# Verificar saúde final
echo "🔍 Verificando saúde final..."
./scripts/health_check.sh

# Limpar
echo "🧹 Limpando..."
docker-compose down -v

echo "✅ Teste de chaos local concluído!"