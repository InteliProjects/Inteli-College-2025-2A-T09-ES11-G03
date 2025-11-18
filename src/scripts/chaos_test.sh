#!/bin/bash

CHAOS_TYPE=${1:-"network"}
DURATION=120  # 2 minutos

echo "🌪️ Iniciando Chaos Test: $CHAOS_TYPE"
mkdir -p logs

# Função para executar chaos e medir impacto
run_chaos() {
    local test_name=$1
    local chaos_cmd=$2
    
    echo "🔥 Executando: $test_name"
    echo "$(date): Iniciando $test_name" >> logs/chaos.log
    
    # Rodar chaos em background
    eval "$chaos_cmd" &
    CHAOS_PID=$!
    
    # Aguardar duração do teste
    sleep $DURATION
    
    # Parar chaos
    kill $CHAOS_PID 2>/dev/null || true
    
    echo "$(date): Finalizou $test_name" >> logs/chaos.log
    echo "✅ $test_name concluído"
    
    # Aguardar recuperação
    sleep 30
}

case $CHAOS_TYPE in
    "network")
        echo "🔌 Testes de Rede"
        run_chaos "Latência de Rede" \
            "pumba netem --duration ${DURATION}s delay --time 200 minio clickhouse"
        
        run_chaos "Perda de Pacotes" \
            "pumba netem --duration ${DURATION}s loss --percent 10 minio"
        ;;
        
    "resource")
        echo "💻 Testes de Recursos"
        run_chaos "CPU Stress MinIO" \
            "pumba stress --duration ${DURATION}s --stressors '--cpu 2 --cpu-load 80' minio"
        
        run_chaos "Memory Stress ClickHouse" \
            "pumba stress --duration ${DURATION}s --stressors '--vm 1 --vm-bytes 256M' clickhouse"
        ;;
        
    "service")
        echo "🔄 Testes de Serviço"
        run_chaos "Restart MinIO" \
            "docker restart minio"
        
        run_chaos "Pause ClickHouse" \
            "docker pause clickhouse && sleep 60 && docker unpause clickhouse"
        ;;
        
    "all")
        echo "💥 Teste Completo"
        run_chaos "Chaos Combinado" \
            "pumba netem --duration ${DURATION}s delay --time 100 minio & pumba stress --duration ${DURATION}s --stressors '--cpu 1' clickhouse"
        ;;
esac

echo "🎉 Chaos Test $CHAOS_TYPE finalizado!"