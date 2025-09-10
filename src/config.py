import os

class Config:
    # WhatsApp Business API Configuration
    WHATSAPP_ACCESS_TOKEN = os.getenv('WHATSAPP_ACCESS_TOKEN', 'YOUR_WHATSAPP_ACCESS_TOKEN')
    WHATSAPP_PHONE_NUMBER_ID = os.getenv('WHATSAPP_PHONE_NUMBER_ID', 'YOUR_PHONE_NUMBER_ID')
    WHATSAPP_VERIFY_TOKEN = os.getenv('WHATSAPP_VERIFY_TOKEN', 'manus_webhook_verify_token')
    WHATSAPP_API_URL = 'https://graph.facebook.com/v18.0'
    
    # TGA Sistemas API Configuration
    TGA_API_URL = 'https://api.tgasistemas.com.br/v1'
    TGA_USERNAME = os.getenv('TGA_USERNAME', 'YOUR_TGA_USERNAME')
    TGA_PASSWORD = os.getenv('TGA_PASSWORD', 'YOUR_TGA_PASSWORD')
    TGA_TOKEN = None  # Will be set after authentication
    
    # Flask Configuration
    SECRET_KEY = os.getenv('SECRET_KEY', 'asdf#FGSgvasgf$5$WGT')
    
    # Database Configuration
    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(os.path.dirname(__file__), 'database', 'app.db')}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

