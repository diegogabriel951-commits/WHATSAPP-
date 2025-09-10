import requests
import json
from datetime import datetime, timedelta
from src.config import Config

class TGAService:
    def __init__(self):
        self.base_url = Config.TGA_API_URL
        self.username = Config.TGA_USERNAME
        self.password = Config.TGA_PASSWORD
        self.token = None
        self.token_expires = None
    
    def authenticate(self):
        """Autentica na API do TGA e obtém o token"""
        try:
            url = f"{self.base_url}/usuarios-api/login"
            payload = {
                "username": self.username,
                "password": self.password
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                if data.get('ok'):
                    self.token = data.get('token')
                    # Token válido por 24 horas (assumindo)
                    self.token_expires = datetime.now() + timedelta(hours=23)
                    return True
                else:
                    print(f"Erro na autenticação TGA: {data.get('message', 'Erro desconhecido')}")
                    return False
            else:
                print(f"Erro HTTP na autenticação TGA: {response.status_code}")
                return False
                
        except Exception as e:
            print(f"Exceção na autenticação TGA: {str(e)}")
            return False
    
    def _ensure_authenticated(self):
        """Garante que temos um token válido"""
        if not self.token or (self.token_expires and datetime.now() >= self.token_expires):
            return self.authenticate()
        return True
    
    def _make_request(self, endpoint, method='GET', params=None, data=None):
        """Faz uma requisição autenticada para a API do TGA"""
        if not self._ensure_authenticated():
            return None
        
        url = f"{self.base_url}{endpoint}"
        headers = {
            'Authorization': f'Bearer {self.token}',
            'Content-Type': 'application/json'
        }
        
        try:
            if method == 'GET':
                response = requests.get(url, headers=headers, params=params, timeout=10)
            elif method == 'POST':
                response = requests.post(url, headers=headers, json=data, timeout=10)
            else:
                return None
            
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erro na requisição TGA: {response.status_code} - {response.text}")
                return None
                
        except Exception as e:
            print(f"Exceção na requisição TGA: {str(e)}")
            return None
    
    def get_client_by_document(self, document):
        """Busca cliente por CPF/CNPJ"""
        params = {'filter': f'cgccfo|eq|{document}'}
        return self._make_request('/clientes', params=params)
    
    def get_client_orders(self, client_code):
        """Busca pedidos de um cliente"""
        return self._make_request(f'/clientes/{client_code}/pedidos')
    
    def get_client_financial_status(self, client_code):
        """Busca situação financeira de um cliente"""
        return self._make_request(f'/clientes/{client_code}/status-financeiro')
    
    def get_client_invoices(self, client_document):
        """Busca boletos em aberto de um cliente"""
        return self._make_request(f'/clientes/{client_document}/boletos')
    
    def search_products(self, query):
        """Busca produtos por nome ou código"""
        params = {'q': query, 'page': 1}
        return self._make_request('/produtos', params=params)
    
    def get_product_details(self, product_code):
        """Busca detalhes de um produto específico"""
        params = {'filter': f'codprd|eq|{product_code}'}
        return self._make_request('/produtos', params=params)
    
    def get_product_price_rules(self, product_code):
        """Busca regras de preço de um produto"""
        return self._make_request(f'/produtos/{product_code}/regras-preco')
    
    def create_order(self, order_data):
        """Cria um novo pedido"""
        return self._make_request('/movimentos', method='POST', data=order_data)
    
    def get_order_status(self, order_id):
        """Busca status de um pedido"""
        return self._make_request(f'/movimentos/{order_id}/status')

