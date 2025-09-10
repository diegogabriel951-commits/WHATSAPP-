from flask import Blueprint, request, jsonify
import json
import hmac
import hashlib
from src.config import Config
from src.services.message_processor import MessageProcessor

webhook_bp = Blueprint('webhook', __name__)
message_processor = MessageProcessor()

@webhook_bp.route('/webhook', methods=['GET'])
def verify_webhook():
    """Verificação do webhook pelo WhatsApp"""
    
    # Parâmetros enviados pelo WhatsApp para verificação
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')
    
    # Verifica se o token está correto
    if mode == 'subscribe' and token == Config.WHATSAPP_VERIFY_TOKEN:
        print("Webhook verificado com sucesso!")
        return challenge
    else:
        print("Falha na verificação do webhook")
        return "Forbidden", 403

@webhook_bp.route('/webhook', methods=['POST'])
def handle_webhook():
    """Processa mensagens recebidas do WhatsApp"""
    
    try:
        # Obtém os dados da requisição
        data = request.get_json()
        
        if not data:
            return jsonify({"status": "error", "message": "No data received"}), 400
        
        # Log dos dados recebidos (para debug)
        print(f"Webhook recebido: {json.dumps(data, indent=2)}")
        
        # Verifica se é uma notificação de mensagem
        if data.get('object') == 'whatsapp_business_account':
            
            for entry in data.get('entry', []):
                for change in entry.get('changes', []):
                    
                    if change.get('field') == 'messages':
                        value = change.get('value', {})
                        
                        # Processa mensagens recebidas
                        messages = value.get('messages', [])
                        for message in messages:
                            process_incoming_message(message, value.get('metadata', {}))
                        
                        # Processa status de mensagens (entregue, lida, etc.)
                        statuses = value.get('statuses', [])
                        for status in statuses:
                            process_message_status(status)
        
        return jsonify({"status": "success"}), 200
        
    except Exception as e:
        print(f"Erro no webhook: {str(e)}")
        return jsonify({"status": "error", "message": str(e)}), 500

def process_incoming_message(message, metadata):
    """Processa uma mensagem recebida"""
    
    try:
        message_id = message.get('id')
        from_number = message.get('from')
        timestamp = message.get('timestamp')
        message_type = message.get('type')
        
        print(f"Mensagem recebida de {from_number}: {message_type}")
        
        # Processa apenas mensagens de texto por enquanto
        if message_type == 'text':
            text_content = message.get('text', {})
            message_text = text_content.get('body', '')
            
            print(f"Texto da mensagem: {message_text}")
            
            # Processa a mensagem usando o MessageProcessor
            message_processor.process_message(from_number, message_text, message_id)
            
        elif message_type == 'interactive':
            # Processa mensagens interativas (botões)
            interactive = message.get('interactive', {})
            
            if interactive.get('type') == 'button_reply':
                button_reply = interactive.get('button_reply', {})
                button_id = button_reply.get('id')
                button_title = button_reply.get('title')
                
                print(f"Botão clicado: {button_title} (ID: {button_id})")
                
                # Processa a resposta do botão
                process_button_response(from_number, button_id, button_title, message_id)
        
        else:
            print(f"Tipo de mensagem não suportado: {message_type}")
            
    except Exception as e:
        print(f"Erro ao processar mensagem: {str(e)}")

def process_button_response(from_number, button_id, button_title, message_id):
    """Processa resposta de botão interativo"""
    
    try:
        # Marca mensagem como lida
        message_processor.whatsapp_service.mark_message_as_read(message_id)
        
        # Processa baseado no título do botão
        if "Últimos Pedidos" in button_title:
            # Aqui você precisaria ter o código do cliente armazenado
            # Por simplicidade, vamos pedir o CPF/CNPJ novamente
            response = """Para consultar seus últimos pedidos, por favor digite seu CPF ou CNPJ.
            
Exemplo: 123.456.789-00"""
            
        elif "Situação Financeira" in button_title:
            response = """Para consultar sua situação financeira, por favor digite seu CPF ou CNPJ seguido da palavra "financeiro".
            
Exemplo: 123.456.789-00 financeiro"""
            
        elif "Boletos em Aberto" in button_title:
            response = """Para consultar boletos em aberto, por favor digite seu CPF ou CNPJ seguido da palavra "boleto".
            
Exemplo: 123.456.789-00 boleto"""
            
        else:
            response = "Opção não reconhecida. Digite 'ajuda' para ver o menu principal."
        
        message_processor.whatsapp_service.send_message(from_number, response)
        
    except Exception as e:
        print(f"Erro ao processar resposta de botão: {str(e)}")

def process_message_status(status):
    """Processa status de mensagem (entregue, lida, etc.)"""
    
    try:
        message_id = status.get('id')
        recipient_id = status.get('recipient_id')
        status_type = status.get('status')
        timestamp = status.get('timestamp')
        
        print(f"Status da mensagem {message_id}: {status_type}")
        
        # Aqui você pode implementar lógica para rastrear status das mensagens
        # Por exemplo, salvar no banco de dados para relatórios
        
    except Exception as e:
        print(f"Erro ao processar status da mensagem: {str(e)}")

@webhook_bp.route('/webhook/test', methods=['POST'])
def test_webhook():
    """Endpoint para testar o webhook localmente"""
    
    try:
        data = request.get_json()
        
        # Simula uma mensagem de teste
        test_message = {
            'id': 'test_message_id',
            'from': data.get('from', '5511999999999'),
            'type': 'text',
            'text': {
                'body': data.get('message', 'ajuda')
            },
            'timestamp': '1234567890'
        }
        
        test_metadata = {
            'display_phone_number': '5511888888888',
            'phone_number_id': 'test_phone_id'
        }
        
        process_incoming_message(test_message, test_metadata)
        
        return jsonify({"status": "success", "message": "Teste executado com sucesso"}), 200
        
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 500

