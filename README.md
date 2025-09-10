# WhatsApp TGA Integration

Sistema de Atendimento Automatizado via WhatsApp Business API integrado com ERP TGA Sistemas.

## 🚀 Visão Geral

Este projeto implementa uma integração completa entre o WhatsApp Business API e o ERP TGA Sistemas, permitindo que clientes consultem informações diretamente via WhatsApp, incluindo:

- Consulta de pedidos
- Situação financeira
- Boletos em aberto
- Catálogo de produtos
- Histórico de compras

## 📋 Funcionalidades

### Consultas Disponíveis

1. **Consultas de Cliente**
   - CPF/CNPJ: `123.456.789-00`
   - Boletos: `123.456.789-00 boleto`
   - Financeiro: `123.456.789-00 financeiro`

2. **Consultas de Produtos**
   - Produto específico: `produto: ABC123`
   - Busca por nome: `produto: nome do produto`

3. **Consultas de Pedidos**
   - Status do pedido: `pedido: 12345`
   - Menu de ajuda: `ajuda`, `menu`, `oi`

### Recursos Técnicos

- ✅ Webhook para recebimento de mensagens
- ✅ Processamento inteligente de mensagens
- ✅ Integração com API TGA Sistemas
- ✅ Interface web para configuração
- ✅ Mensagens interativas com botões
- ✅ Autenticação automática com APIs
- ✅ Tratamento de erros e fallbacks

## 🛠️ Tecnologias Utilizadas

- **Backend**: Python 3.11, Flask
- **APIs**: WhatsApp Business API, TGA Sistemas API
- **Frontend**: HTML5, CSS3, JavaScript
- **Banco de Dados**: SQLite
- **Bibliotecas**: requests, flask-cors

## 📦 Instalação

### Pré-requisitos

1. Python 3.11+
2. Conta WhatsApp Business API
3. Credenciais da API TGA Sistemas
4. Meta App Dashboard configurado

### Passos de Instalação

1. **Clone o repositório**
```bash
git clone <repository-url>
cd whatsapp-tga-integration
```

2. **Ative o ambiente virtual**
```bash
source venv/bin/activate
```

3. **Instale as dependências**
```bash
pip install -r requirements.txt
```

4. **Configure as variáveis de ambiente**
```bash
export WHATSAPP_ACCESS_TOKEN="seu_token_whatsapp"
export WHATSAPP_PHONE_NUMBER_ID="seu_phone_number_id"
export TGA_USERNAME="seu_usuario_tga"
export TGA_PASSWORD="sua_senha_tga"
```

5. **Execute a aplicação**
```bash
python src/main.py
```

## ⚙️ Configuração

### 1. WhatsApp Business API

1. Acesse o [Meta App Dashboard](https://developers.facebook.com/apps/)
2. Crie uma aplicação business
3. Adicione o produto WhatsApp
4. Configure o webhook URL: `https://seu-dominio.com/api/webhook`
5. Use o verify token: `manus_webhook_verify_token`
6. Obtenha o Access Token e Phone Number ID

### 2. TGA Sistemas API

1. Obtenha as credenciais de acesso à API TGA
2. Configure usuário e senha no sistema
3. Teste a conexão através da interface web

### 3. Interface Web

Acesse `http://localhost:5000` para:
- Configurar credenciais das APIs
- Testar a integração
- Monitorar o status do sistema
- Ver comandos disponíveis

## 🔧 Estrutura do Projeto

```
whatsapp-tga-integration/
├── src/
│   ├── config.py              # Configurações do sistema
│   ├── main.py                # Aplicação principal Flask
│   ├── routes/
│   │   ├── webhook.py         # Rotas do webhook WhatsApp
│   │   └── user.py            # Rotas de usuário (template)
│   ├── services/
│   │   ├── tga_service.py     # Serviço de integração TGA
│   │   ├── whatsapp_service.py # Serviço WhatsApp API
│   │   └── message_processor.py # Processador de mensagens
│   ├── models/
│   │   └── user.py            # Modelos de banco de dados
│   └── static/
│       └── index.html         # Interface web
├── requirements.txt           # Dependências Python
└── README.md                 # Esta documentação
```

## 🚀 Deploy

### Deploy Local

```bash
python src/main.py
```

### Deploy em Produção

1. Configure um servidor web (nginx/apache)
2. Use um WSGI server (gunicorn/uwsgi)
3. Configure HTTPS (obrigatório para webhooks)
4. Configure variáveis de ambiente
5. Configure domínio no webhook do WhatsApp

## 📱 Como Usar

### Para Clientes

1. **Iniciar conversa**: Envie qualquer mensagem para o número business
2. **Menu de ajuda**: Digite `ajuda` ou `menu`
3. **Consultar dados**: Use os comandos listados no menu

### Exemplos de Uso

```
Cliente: oi
Bot: [Menu de opções com botões]

Cliente: 123.456.789-00
Bot: [Opções para o cliente: Pedidos, Financeiro, Boletos]

Cliente: pedido: 12345
Bot: [Status detalhado do pedido]

Cliente: produto: ABC123
Bot: [Informações do produto com preço e estoque]
```

## 🔍 Monitoramento

### Logs do Sistema

- Logs são exibidos no console durante execução
- Mensagens recebidas e enviadas são registradas
- Erros de API são capturados e logados

### Interface de Monitoramento

Acesse a interface web para:
- Verificar status da integração
- Testar funcionalidades
- Monitorar conexões com APIs

## 🛡️ Segurança

- ✅ Tokens de acesso protegidos via variáveis de ambiente
- ✅ Verificação de webhook com verify token
- ✅ Validação de requisições do WhatsApp
- ✅ Tratamento seguro de dados do cliente
- ✅ HTTPS obrigatório para webhooks

## 🐛 Solução de Problemas

### Problemas Comuns

1. **Webhook não recebe mensagens**
   - Verifique se a URL está acessível publicamente
   - Confirme o verify token
   - Verifique se o app está em modo Live

2. **Erro de autenticação TGA**
   - Verifique credenciais de usuário e senha
   - Confirme se a API TGA está acessível
   - Verifique se o token não expirou

3. **Mensagens não são enviadas**
   - Verifique o Access Token do WhatsApp
   - Confirme o Phone Number ID
   - Verifique se o número está verificado

### Debug

```bash
# Executar em modo debug
export FLASK_DEBUG=1
python src/main.py

# Testar webhook localmente
curl -X POST http://localhost:5000/api/webhook/test \
  -H "Content-Type: application/json" \
  -d '{"from": "5511999999999", "message": "ajuda"}'
```

## 📞 Suporte

Para suporte técnico ou dúvidas sobre a integração:

1. Verifique a documentação das APIs:
   - [WhatsApp Business API](https://developers.facebook.com/docs/whatsapp/)
   - [TGA Sistemas API](https://api.tgasistemas.com.br/v1/docs/)

2. Consulte os logs do sistema para identificar erros

3. Use a interface de teste para validar configurações

## 📄 Licença

Este projeto é desenvolvido para integração específica com TGA Sistemas e WhatsApp Business API.

## 🔄 Atualizações

### Versão 1.0.0
- ✅ Integração básica WhatsApp + TGA
- ✅ Interface web de configuração
- ✅ Processamento de mensagens inteligente
- ✅ Consultas de cliente, produto e pedido
- ✅ Mensagens interativas com botões

### Próximas Funcionalidades
- 🔄 Dashboard de analytics
- 🔄 Integração com sistema de tickets
- 🔄 Notificações automáticas
- 🔄 Relatórios de atendimento
- 🔄 Múltiplos idiomas

