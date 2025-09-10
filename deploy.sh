#!/bin/bash

# WhatsApp TGA Integration - Deploy Script
# Este script automatiza o processo de deploy da aplicação

set -e

echo "🚀 Iniciando deploy da WhatsApp TGA Integration..."

# Verificar se está no diretório correto
if [ ! -f "src/main.py" ]; then
    echo "❌ Erro: Execute este script no diretório raiz do projeto"
    exit 1
fi

# Verificar se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "📦 Criando ambiente virtual..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Instalar dependências
echo "📥 Instalando dependências..."
pip install -r requirements.txt

# Verificar se o arquivo .env existe
if [ ! -f ".env" ]; then
    echo "⚠️  Arquivo .env não encontrado. Copiando exemplo..."
    cp .env.example .env
    echo "📝 Configure o arquivo .env com suas credenciais antes de continuar"
    echo "   Edite o arquivo .env e execute este script novamente"
    exit 1
fi

# Carregar variáveis de ambiente
source .env

# Verificar configurações obrigatórias
if [ -z "$WHATSAPP_ACCESS_TOKEN" ] || [ "$WHATSAPP_ACCESS_TOKEN" = "your_whatsapp_access_token_here" ]; then
    echo "❌ Erro: Configure WHATSAPP_ACCESS_TOKEN no arquivo .env"
    exit 1
fi

if [ -z "$TGA_USERNAME" ] || [ "$TGA_USERNAME" = "your_tga_username_here" ]; then
    echo "❌ Erro: Configure TGA_USERNAME no arquivo .env"
    exit 1
fi

# Criar diretórios necessários
echo "📁 Criando diretórios necessários..."
mkdir -p logs
mkdir -p src/database

# Testar conexão com APIs
echo "🔍 Testando configurações..."

# Função para testar TGA API
test_tga_api() {
    echo "   Testando conexão com TGA API..."
    python3 -c "
import sys
sys.path.append('src')
from services.tga_service import TGAService
try:
    tga = TGAService()
    result = tga.login()
    if result:
        print('   ✅ TGA API: Conexão bem-sucedida')
    else:
        print('   ❌ TGA API: Falha na autenticação')
        sys.exit(1)
except Exception as e:
    print(f'   ❌ TGA API: Erro - {e}')
    sys.exit(1)
"
}

# Executar testes
test_tga_api

# Verificar se a porta está disponível
PORT=${FLASK_PORT:-5000}
if lsof -Pi :$PORT -sTCP:LISTEN -t >/dev/null ; then
    echo "⚠️  Porta $PORT já está em uso. Parando processo existente..."
    pkill -f "python.*main.py" || true
    sleep 2
fi

# Modo de deploy
echo "🎯 Selecione o modo de deploy:"
echo "1) Desenvolvimento (local)"
echo "2) Produção (com gunicorn)"
echo "3) Teste (apenas verificar configuração)"
read -p "Escolha uma opção (1-3): " deploy_mode

case $deploy_mode in
    1)
        echo "🔧 Iniciando em modo desenvolvimento..."
        export FLASK_DEBUG=1
        python src/main.py
        ;;
    2)
        echo "🚀 Iniciando em modo produção..."
        # Instalar gunicorn se não estiver instalado
        pip install gunicorn
        
        # Criar arquivo de configuração do gunicorn
        cat > gunicorn.conf.py << EOF
bind = "0.0.0.0:$PORT"
workers = 4
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2
max_requests = 1000
max_requests_jitter = 100
preload_app = True
accesslog = "logs/access.log"
errorlog = "logs/error.log"
loglevel = "info"
EOF
        
        # Iniciar com gunicorn
        cd src && gunicorn -c ../gunicorn.conf.py main:app
        ;;
    3)
        echo "✅ Configuração verificada com sucesso!"
        echo "📋 Resumo da configuração:"
        echo "   - WhatsApp Token: Configurado"
        echo "   - TGA Credentials: Configurado"
        echo "   - Porta: $PORT"
        echo "   - Webhook URL: http://localhost:$PORT/api/webhook"
        echo ""
        echo "🔗 Para configurar o webhook no WhatsApp:"
        echo "   URL: https://seu-dominio.com/api/webhook"
        echo "   Verify Token: manus_webhook_verify_token"
        ;;
    *)
        echo "❌ Opção inválida"
        exit 1
        ;;
esac

echo "✅ Deploy concluído!"

