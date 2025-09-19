from flask import Flask, request, jsonify
import os
from config import Config
from whatsapp_bot import WhatsAppBot
from google_sheets import GoogleSheetsManager
from conversation_manager import ConversationManager
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.config.from_object(Config)

# Initialize components
whatsapp_bot = WhatsAppBot()
sheets_manager = GoogleSheetsManager()
conversation_manager = ConversationManager(whatsapp_bot, sheets_manager)

@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    if request.method == 'GET':
        # Verify webhook
        verify_token = request.args.get('hub.verify_token')
        if verify_token == app.config['WHATSAPP_VERIFY_TOKEN']:
            challenge = request.args.get('hub.challenge')
            logger.info("Webhook verified successfully")
            return challenge
        else:
            logger.error("Webhook verification failed")
            return 'Verification failed', 403
    
    elif request.method == 'POST':
        # Handle incoming messages
        try:
            data = request.get_json()
            logger.info(f"Received webhook data: {data}")
            
            if data.get('object') == 'whatsapp_business_account':
                for entry in data.get('entry', []):
                    for change in entry.get('changes', []):
                        if change.get('field') == 'messages':
                            for message in change.get('value', {}).get('messages', []):
                                conversation_manager.handle_message(message)
            
            return jsonify({'status': 'success'}), 200
            
        except Exception as e:
            logger.error(f"Error processing webhook: {str(e)}")
            return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'service': 'HR WhatsApp Bot'}), 200

if __name__ == '__main__':
    # Create uploads directory if it doesn't exist
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # Initialize Google Sheets connection
    try:
        sheets_manager.initialize()
        logger.info("Google Sheets initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize Google Sheets: {str(e)}")
    
    app.run(host='0.0.0.0', port=5000, debug=app.config['DEBUG'])
