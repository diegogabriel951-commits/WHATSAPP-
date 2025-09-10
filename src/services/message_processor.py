import re
from src.services.tga_service import TGAService
from src.services.whatsapp_service import WhatsAppService

class MessageProcessor:
    def __init__(self):
        self.tga_service = TGAService()
        self.whatsapp_service = WhatsAppService()
        
        # Padrões de regex para identificar tipos de consulta
        self.patterns = {
            'cpf_cnpj': r'\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b|\b\d{2}\.?\d{3}\.?\d{3}\/?\d{4}-?\d{2}\b',
            'pedido': r'\b(?:pedido|ordem|order)\s*:?\s*(\d+)\b',
            'produto': r'\b(?:produto|item|código)\s*:?\s*([A-Za-z0-9\-]+)\b',
            'boleto': r'\b(?:boleto|fatura|cobrança)\b',
            'financeiro': r'\b(?:financeiro|situação|débito|crédito)\b',
            'ajuda': r'\b(?:ajuda|help|menu|opções)\b'
        }
    
    def process_message(self, from_number, message_text, message_id):
        """Processa uma mensagem recebida e retorna a resposta apropriada"""
        
        # Marca a mensagem como lida
        self.whatsapp_service.mark_message_as_read(message_id)
        
        message_lower = message_text.lower().strip()
        
        # Verifica se é uma saudação ou pedido de ajuda
        if self._is_greeting_or_help(message_lower):
            return self._send_help_menu(from_number)
        
        # Verifica se contém CPF/CNPJ
        document = self._extract_document(message_text)
        if document:
            return self._handle_client_query(from_number, document, message_lower)
        
        # Verifica se é consulta de pedido
        order_match = re.search(self.patterns['pedido'], message_lower)
        if order_match:
            order_id = order_match.group(1)
            return self._handle_order_query(from_number, order_id)
        
        # Verifica se é consulta de produto
        product_match = re.search(self.patterns['produto'], message_lower)
        if product_match:
            product_code = product_match.group(1)
            return self._handle_product_query(from_number, product_code)
        
        # Se não conseguiu identificar, envia menu de ajuda
        return self._send_help_menu(from_number)
    
    def _is_greeting_or_help(self, message):
        """Verifica se é uma saudação ou pedido de ajuda"""
        greetings = ['oi', 'olá', 'ola', 'bom dia', 'boa tarde', 'boa noite', 'help', 'ajuda', 'menu']
        return any(greeting in message for greeting in greetings)
    
    def _extract_document(self, text):
        """Extrai CPF ou CNPJ do texto"""
        match = re.search(self.patterns['cpf_cnpj'], text)
        if match:
            # Remove pontuação
            document = re.sub(r'[^\d]', '', match.group())
            return document
        return None
    
    def _send_help_menu(self, to_number):
        """Envia menu de ajuda com opções disponíveis"""
        help_text = """🤖 *Assistente Virtual TGA*

Olá! Eu posso ajudá-lo com:

📋 *Consultas disponíveis:*
• Digite seu CPF/CNPJ para consultar dados
• "Pedido: 12345" para status do pedido
• "Produto: ABC123" para informações do produto
• "Boleto" + CPF/CNPJ para boletos em aberto
• "Financeiro" + CPF/CNPJ para situação financeira

💡 *Exemplos:*
• 123.456.789-00
• Pedido: 98765
• Produto: PROD001
• Boleto 12.345.678/0001-90

Digite "ajuda" a qualquer momento para ver este menu novamente."""

        return self.whatsapp_service.send_message(to_number, help_text)
    
    def _handle_client_query(self, to_number, document, message_text):
        """Processa consultas relacionadas a clientes"""
        
        # Busca cliente por documento
        client_data = self.tga_service.get_client_by_document(document)
        
        if not client_data or not client_data.get('data'):
            return self.whatsapp_service.send_message(
                to_number, 
                f"❌ Cliente não encontrado para o documento: {document}"
            )
        
        client = client_data['data'][0]  # Assume primeiro resultado
        client_code = client.get('codcfo')
        client_name = client.get('nomcfo', 'Cliente')
        
        # Verifica o tipo específico de consulta
        if re.search(self.patterns['boleto'], message_text):
            return self._handle_invoice_query(to_number, document, client_name)
        elif re.search(self.patterns['financeiro'], message_text):
            return self._handle_financial_query(to_number, client_code, client_name)
        else:
            # Consulta geral do cliente
            return self._send_client_options(to_number, client_code, client_name, document)
    
    def _send_client_options(self, to_number, client_code, client_name, document):
        """Envia opções de consulta para o cliente"""
        buttons = [
            "📋 Últimos Pedidos",
            "💰 Situação Financeira", 
            "🧾 Boletos em Aberto"
        ]
        
        return self.whatsapp_service.send_interactive_message(
            to_number,
            f"👤 Cliente: {client_name}",
            f"Olá! Encontrei seus dados. O que você gostaria de consultar?",
            "Selecione uma opção abaixo:",
            buttons
        )
    
    def _handle_order_query(self, to_number, order_id):
        """Processa consulta de status de pedido"""
        order_status = self.tga_service.get_order_status(order_id)
        
        if not order_status:
            return self.whatsapp_service.send_message(
                to_number,
                f"❌ Pedido {order_id} não encontrado ou erro na consulta."
            )
        
        # Formata resposta do status do pedido
        status_text = f"""📦 *Status do Pedido {order_id}*

Status: {order_status.get('status', 'N/A')}
Data: {order_status.get('data', 'N/A')}
Valor: R$ {order_status.get('valor', '0,00')}

Para mais detalhes, entre em contato com nosso atendimento."""

        return self.whatsapp_service.send_message(to_number, status_text)
    
    def _handle_product_query(self, to_number, product_code):
        """Processa consulta de produto"""
        product_data = self.tga_service.get_product_details(product_code)
        
        if not product_data or not product_data.get('data'):
            # Tenta buscar por nome
            search_results = self.tga_service.search_products(product_code)
            if search_results and search_results.get('data'):
                products = search_results['data'][:3]  # Máximo 3 resultados
                
                response = "🔍 *Produtos encontrados:*\n\n"
                for product in products:
                    response += f"• {product.get('codprd')} - {product.get('desprd', 'N/A')}\n"
                    response += f"  Preço: R$ {product.get('preco', '0,00')}\n\n"
                
                response += "Digite o código exato do produto para mais detalhes."
                return self.whatsapp_service.send_message(to_number, response)
            else:
                return self.whatsapp_service.send_message(
                    to_number,
                    f"❌ Produto '{product_code}' não encontrado."
                )
        
        product = product_data['data'][0]
        
        product_text = f"""📦 *Produto: {product.get('codprd')}*

Nome: {product.get('desprd', 'N/A')}
Preço: R$ {product.get('preco', '0,00')}
Estoque: {product.get('estoque', 'N/A')}
Grupo: {product.get('grupo', 'N/A')}

Para realizar pedidos, entre em contato com nosso atendimento."""

        return self.whatsapp_service.send_message(to_number, product_text)
    
    def _handle_invoice_query(self, to_number, document, client_name):
        """Processa consulta de boletos"""
        invoices = self.tga_service.get_client_invoices(document)
        
        if not invoices or not invoices.get('data'):
            return self.whatsapp_service.send_message(
                to_number,
                f"✅ {client_name}, você não possui boletos em aberto no momento."
            )
        
        response = f"🧾 *Boletos em Aberto - {client_name}*\n\n"
        
        for invoice in invoices['data'][:5]:  # Máximo 5 boletos
            response += f"• Vencimento: {invoice.get('vencimento', 'N/A')}\n"
            response += f"  Valor: R$ {invoice.get('valor', '0,00')}\n"
            response += f"  Documento: {invoice.get('documento', 'N/A')}\n\n"
        
        response += "Para segunda via ou pagamento, entre em contato conosco."
        
        return self.whatsapp_service.send_message(to_number, response)
    
    def _handle_financial_query(self, to_number, client_code, client_name):
        """Processa consulta de situação financeira"""
        financial_status = self.tga_service.get_client_financial_status(client_code)
        
        if not financial_status:
            return self.whatsapp_service.send_message(
                to_number,
                f"❌ Não foi possível consultar a situação financeira no momento."
            )
        
        status_text = f"""💰 *Situação Financeira - {client_name}*

Limite de Crédito: R$ {financial_status.get('limite_credito', '0,00')}
Saldo Devedor: R$ {financial_status.get('saldo_devedor', '0,00')}
Situação: {financial_status.get('situacao', 'N/A')}

Para mais informações, entre em contato conosco."""

        return self.whatsapp_service.send_message(to_number, status_text)

