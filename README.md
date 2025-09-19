# HR WhatsApp Chatbot

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.3.3-green.svg)](https://flask.palletsprojects.com/)
[![WhatsApp Business API](https://img.shields.io/badge/WhatsApp-Business%20API-25D366.svg)](https://developers.facebook.com/docs/whatsapp)

A comprehensive WhatsApp chatbot system for collecting job applications and storing them in Google Sheets.

## 🚀 Quick Start

```bash
# Clone the repository
git clone https://github.com/your-username/hr-whatsapp-chatbot.git
cd hr-whatsapp-chatbot

# Install dependencies
pip install -r requirements.txt

# Configure environment variables
cp env_example.txt .env
# Edit .env with your credentials

# Test setup
python test_setup.py

# Run the application
python app.py
```

## 📱 Demo

![Application Flow](docs/images/flow-diagram.png)

*Complete application flow from WhatsApp message to Google Sheets storage*

## ⭐ Features

- 🤖 **Interactive WhatsApp Bot** - Step-by-step application collection
- 📊 **Google Sheets Integration** - Automatic data storage and management  
- ✅ **Data Validation** - Email, phone, NIC, and file validation
- 📄 **CV Upload Support** - Handle PDF, DOC, and DOCX files
- 🔔 **HR Notifications** - Automatic alerts for new applications
- 🛡️ **Age Verification** - Automatic age calculation from NIC numbers
- 📱 **User-Friendly** - Intuitive conversation flow with clear instructions

## Application Flow

1. **Trigger Detection**: Bot responds to keywords like "apply", "work", "teacher"
2. **Data Collection**: Collects 9 key pieces of information:
   - Full Name
   - Email Address
   - Phone Number
   - NIC Number (with age verification)
   - Work Experience
   - Education Background
   - Current Work Status
   - Position Applied For
   - CV/Resume Upload
3. **Validation**: Real-time validation of all inputs
4. **Storage**: Data saved to Google Sheets
5. **Notification**: HR team receives instant notification

## Setup Instructions

### 1. Prerequisites

- Python 3.7 or higher
- WhatsApp Business API access
- Google Cloud Project with Sheets API enabled
- ngrok (for local development)

### 2. Installation

```bash
# Clone or download the project
cd "HR Whatsapp chatbot"

# Install dependencies
pip install -r requirements.txt
```

### 3. WhatsApp Business API Setup

1. Create a WhatsApp Business Account
2. Get your access token and phone number ID
3. Set up webhook URL (use ngrok for local development)

### 4. Google Sheets API Setup

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing one
3. Enable Google Sheets API
4. Create a service account and download credentials JSON
5. Share your Google Sheet with the service account email

### 5. Environment Configuration

1. Copy `env_example.txt` to `.env`
2. Fill in your credentials:

```env
# WhatsApp Business API Configuration
WHATSAPP_TOKEN=your_whatsapp_access_token
WHATSAPP_PHONE_NUMBER_ID=your_phone_number_id
WHATSAPP_VERIFY_TOKEN=your_verify_token

# Google Sheets Configuration
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SHEET_ID=your_google_sheet_id

# HR Notification
HR_GROUP_ID=your_hr_group_whatsapp_id

# File Storage
UPLOAD_FOLDER=uploads

# Application Settings
SECRET_KEY=your-secret-key-here
DEBUG=False
```

### 6. Google Sheet Setup

Create a Google Sheet with the following columns:
- Timestamp
- Full Name
- Email
- Phone Number
- NIC Number
- Age
- Experience
- Education
- Current Work Status
- Position Applied For
- CV File Name
- Status

### 7. Running the Application

```bash
# For development
python app.py

# For production
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

### 8. Webhook Setup

1. Use ngrok to expose your local server:
```bash
ngrok http 5000
```

2. Set webhook URL in WhatsApp Business API:
   - URL: `https://your-ngrok-url.ngrok.io/webhook`
   - Verify Token: Your `WHATSAPP_VERIFY_TOKEN`

## File Structure

```
HR Whatsapp chatbot/
├── app.py                 # Main Flask application
├── whatsapp_bot.py        # WhatsApp API integration
├── conversation_manager.py # Conversation flow logic
├── google_sheets.py       # Google Sheets integration
├── validators.py          # Data validation functions
├── config.py              # Configuration management
├── requirements.txt       # Python dependencies
├── env_example.txt        # Environment variables template
├── uploads/               # CV file storage directory
└── README.md             # This file
```

## Usage Examples

### Starting an Application
User sends: "I want to apply" or "apply for job"
Bot responds with welcome message and asks for full name.

### Data Collection Flow
1. **Name**: "John Doe"
2. **Email**: "john.doe@email.com"
3. **Phone**: "+1234567890"
4. **NIC**: "1234567890123"
5. **Experience**: "5 years in teaching"
6. **Education**: "Master's in Education"
7. **Work Status**: "Employed" (or select 1, 2, 3, 4)
8. **Position**: "Quran Teacher"
9. **CV**: Upload PDF/DOC file

### Validation Features
- ✅ Email format validation
- ✅ Phone number format validation
- ✅ NIC number format and age verification (18+ required)
- ✅ File type validation (PDF, DOC, DOCX)
- ✅ File size validation (10MB max)

## Customization

### Adding New Validation Rules
Edit `validators.py` to add custom validation logic.

### Modifying Conversation Flow
Edit `conversation_manager.py` to change the application process.

### Customizing Messages
Update message templates in `conversation_manager.py`.

### Adding New Data Fields
1. Update the `STEPS` dictionary in `conversation_manager.py`
2. Add new handlers for the fields
3. Update Google Sheets headers in `google_sheets.py`

## Troubleshooting

### Common Issues

1. **Webhook Verification Failed**
   - Check your `WHATSAPP_VERIFY_TOKEN` matches the webhook settings
   - Ensure the webhook URL is accessible

2. **Google Sheets Access Denied**
   - Verify service account has access to the sheet
   - Check credentials file path and format

3. **File Upload Issues**
   - Ensure uploads directory exists and is writable
   - Check file size limits

4. **WhatsApp API Errors**
   - Verify access token is valid and not expired
   - Check phone number ID is correct

### Logs
Check application logs for detailed error information. Logs are configured in `app.py`.

## Security Considerations

- Store sensitive credentials in environment variables
- Use HTTPS for webhook URLs in production
- Implement rate limiting for production use
- Regularly rotate access tokens
- Validate all user inputs

## Production Deployment

1. Use a production WSGI server (Gunicorn)
2. Set up proper logging
3. Use environment variables for all secrets
4. Implement monitoring and alerting
5. Set up SSL certificates
6. Configure firewall rules

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review application logs
3. Verify all configuration settings
4. Test with a simple message first

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This project is for educational and business use. Please ensure compliance with:
- WhatsApp Business API terms of service
- Local data protection regulations (GDPR, etc.)
- Your organization's security policies
- Applicable employment laws

## Support

If you encounter any issues or have questions:
1. Check the [troubleshooting section](#troubleshooting)
2. Review the [setup guide](setup_guide.md)
3. Open an issue on GitHub
4. Check the application logs
