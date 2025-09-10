# 🚀 Guia de Início Rápido - WhatsApp TGA Integration

## ⚡ Instalação Rápida

```bash
# 1. Clone o projeto
git clone <repository-url>
cd whatsapp-tga-integration

# 2. Execute o script de deploy
./deploy.sh
```

## 🔧 Configuração Mínima

1. **Copie o arquivo de configuração**
```bash
cp .env.example .env
```

2. **Edite o arquivo .env com suas credenciais**
```bash
nano .env
```

3. **Configure as variáveis obrigatórias**
```env
WHATSAPP_ACCESS_TOKEN=seu_token_aqui
WHATSAPP_PHONE_NUMBER_ID=seu_phone_id_aqui
TGA_USERNAME=seu_usuario_tga
TGA_PASSWORD=sua_senha_tga
```

## 🎯 Configuração do WhatsApp

### 1. Meta App Dashboard
- Acesse: https://developers.facebook.com/apps/
- Crie uma aplicação Business
- Adicione o produto WhatsApp

### 2. Webhook Configuration
```
URL: https://seu-dominio.com/api/webhook
Verify Token: manus_webhook_verify_token
```

### 3. Campos obrigatórios para webhook
- ✅ messages
- ✅ message_deliveries
- ✅ message_reads

## 🧪 Teste Local

```bash
# Iniciar servidor
python src/main.py

# Acessar interface
http://localhost:5000

# Testar webhook
curl -X POST http://localhost:5000/api/webhook/test \
  -H "Content-Type: application/json" \
  -d '{"from": "5511999999999", "message": "ajuda"}'
```

## 📱 Comandos do Bot

### Comandos Básicos
- `oi`, `olá`, `ajuda` → Menu principal
- `123.456.789-00` → Consulta cliente
- `pedido: 12345` → Status do pedido
- `produto: ABC123` → Info do produto

### Comandos Específicos
- `123.456.789-00 boleto` → Boletos em aberto
- `123.456.789-00 financeiro` → Situação financeira

## 🔍 Verificação de Status

### Logs em Tempo Real
```bash
tail -f logs/app.log
```

### Interface Web
- Status: http://localhost:5000
- Configuração: Seção "Configuração"
- Teste: Seção "Teste da Integração"

## 🚨 Solução Rápida de Problemas

### Webhook não funciona
```bash
# Verificar se o servidor está rodando
curl http://localhost:5000/api/webhook

# Verificar logs
tail -f logs/app.log
```

### Erro de autenticação TGA
```bash
# Testar credenciais
python -c "
from src.services.tga_service import TGAService
tga = TGAService()
print(tga.login())
"
```

### Mensagens não são enviadas
- ✅ Verificar Access Token
- ✅ Verificar Phone Number ID
- ✅ Verificar se o número está verificado no Meta

## 📞 URLs Importantes

- **Meta App Dashboard**: https://developers.facebook.com/apps/
- **WhatsApp API Docs**: https://developers.facebook.com/docs/whatsapp/
- **TGA API Docs**: https://api.tgasistemas.com.br/v1/docs/
- **Interface Local**: http://localhost:5000

## 🔄 Deploy em Produção

### Usando o script de deploy
```bash
./deploy.sh
# Escolha opção 2 (Produção)
```

### Manual com gunicorn
```bash
pip install gunicorn
cd src
gunicorn -w 4 -b 0.0.0.0:5000 main:app
```

### Com Docker (opcional)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "src.main:app"]
```

## ✅ Checklist de Deploy

- [ ] Arquivo .env configurado
- [ ] Credenciais TGA testadas
- [ ] Token WhatsApp válido
- [ ] Webhook URL configurado no Meta
- [ ] HTTPS configurado (produção)
- [ ] Firewall liberado para porta 5000
- [ ] Logs funcionando
- [ ] Teste de mensagem realizado

## 🎉 Pronto!

Seu sistema de atendimento WhatsApp + TGA está funcionando!

Para suporte, consulte o README.md completo ou os logs do sistema.

