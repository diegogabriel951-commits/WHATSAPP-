import requests
import json
from src.config import Config

class WhatsAppService:
    def __init__(self):
        self.access_token = Config.WHATSAPP_ACCESS_TOKEN
        self.phone_number_id = Config.WHATSAPP_PHONE_NUMBER_ID
        self.api_url = Config.WHATSAPP_API_URL
    
    def send_message(self, to_number, message_text):
        """Envia uma mensagem de texto simples"""
        url = f"{self.api_url}/{self.phone_number_id}/messages"
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "messaging_product": "whatsapp",
            "to": to_number,
            "type": "text",
            "text": {
                "body": message_text
            }
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erro ao enviar mensagem WhatsApp: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Exceção ao enviar mensagem WhatsApp: {str(e)}")
            return None
    
    def send_template_message(self, to_number, template_name, language_code="pt_BR", parameters=None):
        """Envia uma mensagem de template"""
        url = f"{self.api_url}/{self.phone_number_id}/messages"
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        template_data = {
            "name": template_name,
            "language": {
                "code": language_code
            }
        }
        
        if parameters:
            template_data["components"] = [
                {
                    "type": "body",
                    "parameters": parameters
                }
            ]
        
        payload = {
            "messaging_product": "whatsapp",
            "to": to_number,
            "type": "template",
            "template": template_data
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erro ao enviar template WhatsApp: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Exceção ao enviar template WhatsApp: {str(e)}")
            return None
    
    def send_interactive_message(self, to_number, header_text, body_text, footer_text, buttons):
        """Envia uma mensagem interativa com botões"""
        url = f"{self.api_url}/{self.phone_number_id}/messages"
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        interactive_buttons = []
        for i, button in enumerate(buttons):
            interactive_buttons.append({
                "type": "reply",
                "reply": {
                    "id": f"btn_{i}",
                    "title": button
                }
            })
        
        payload = {
            "messaging_product": "whatsapp",
            "to": to_number,
            "type": "interactive",
            "interactive": {
                "type": "button",
                "header": {
                    "type": "text",
                    "text": header_text
                },
                "body": {
                    "text": body_text
                },
                "footer": {
                    "text": footer_text
                },
                "action": {
                    "buttons": interactive_buttons
                }
            }
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erro ao enviar mensagem interativa WhatsApp: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Exceção ao enviar mensagem interativa WhatsApp: {str(e)}")
            return None
    
    def mark_message_as_read(self, message_id):
        """Marca uma mensagem como lida"""
        url = f"{self.api_url}/{self.phone_number_id}/messages"
        
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        
        payload = {
            "messaging_product": "whatsapp",
            "status": "read",
            "message_id": message_id
        }
        
        try:
            response = requests.post(url, headers=headers, json=payload, timeout=10)
            return response.status_code == 200
        except Exception as e:
            print(f"Erro ao marcar mensagem como lida: {str(e)}")
            return False

