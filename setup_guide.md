# Quick Setup Guide

## Step-by-Step Setup Instructions

### 1. Install Python Dependencies
```bash
pip install -r requirements.txt
```

### 2. WhatsApp Business API Setup

#### Get WhatsApp Credentials:
1. Go to [Facebook Developers](https://developers.facebook.com/)
2. Create a new app or use existing
3. Add WhatsApp Business API product
4. Get your:
   - **Access Token** (WHATSAPP_TOKEN)
   - **Phone Number ID** (WHATSAPP_PHONE_NUMBER_ID)
   - **Verify Token** (create your own - WHATSAPP_VERIFY_TOKEN)

### 3. Google Sheets Setup

#### Create Google Cloud Project:
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create new project or select existing
3. Enable Google Sheets API
4. Go to "Credentials" → "Create Credentials" → "Service Account"
5. Download the JSON key file as `credentials.json`
6. Place `credentials.json` in your project folder

#### Create Google Sheet:
1. Create a new Google Sheet
2. Copy the Sheet ID from URL (long string between `/d/` and `/edit`)
3. Share the sheet with your service account email (from credentials.json)
4. Give "Editor" permissions

### 4. Environment Configuration

1. Copy `env_example.txt` to `.env`
2. Fill in your values:

```env
WHATSAPP_TOKEN=your_token_here
WHATSAPP_PHONE_NUMBER_ID=your_phone_id_here
WHATSAPP_VERIFY_TOKEN=my_verify_token_123
GOOGLE_CREDENTIALS_FILE=credentials.json
GOOGLE_SHEET_ID=your_sheet_id_here
HR_GROUP_ID=your_hr_group_id_here
UPLOAD_FOLDER=uploads
SECRET_KEY=your_secret_key_here
DEBUG=True
```

### 5. Test Locally

#### Start the application:
```bash
python app.py
```

#### Expose with ngrok:
```bash
ngrok http 5000
```

#### Set up webhook:
1. Copy the ngrok URL (e.g., `https://abc123.ngrok.io`)
2. Go to WhatsApp Business API settings
3. Set webhook URL: `https://abc123.ngrok.io/webhook`
4. Set verify token: `my_verify_token_123`
5. Subscribe to `messages` field

### 6. Test the Bot

Send a WhatsApp message to your business number:
- "I want to apply"
- "apply for job"
- "work"

The bot should respond and start the application process.

## Quick Test Checklist

- [ ] Application starts without errors
- [ ] Webhook verification works
- [ ] Bot responds to trigger words
- [ ] Data collection flow works
- [ ] Google Sheets integration works
- [ ] File upload works
- [ ] HR notification works

## Common Issues & Solutions

### "Webhook verification failed"
- Check WHATSAPP_VERIFY_TOKEN matches webhook settings
- Ensure webhook URL is accessible

### "Google Sheets access denied"
- Verify service account email has access to sheet
- Check credentials.json file path

### "Bot not responding"
- Check WHATSAPP_TOKEN is valid
- Verify phone number ID is correct
- Check webhook is properly configured

### "File upload not working"
- Ensure uploads/ directory exists
- Check file size limits
- Verify file type is supported

## Production Deployment

1. **Use a VPS/Cloud Server** (AWS, DigitalOcean, etc.)
2. **Set up domain and SSL**
3. **Use environment variables for secrets**
4. **Set up monitoring and logs**
5. **Configure firewall rules**
6. **Use production WSGI server** (Gunicorn)

### Production Commands:
```bash
# Install production dependencies
pip install gunicorn

# Run with Gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Or use systemd service
sudo systemctl start hr-whatsapp-bot
```

## Security Checklist

- [ ] All secrets in environment variables
- [ ] HTTPS enabled for webhook
- [ ] File upload size limits
- [ ] Input validation enabled
- [ ] Regular token rotation
- [ ] Access logging enabled

## Need Help?

1. Check application logs for errors
2. Verify all environment variables
3. Test each component individually
4. Check WhatsApp Business API status
5. Verify Google Sheets permissions

## Next Steps

1. Customize messages and flow
2. Add more validation rules
3. Set up monitoring
4. Configure HR notifications
5. Add analytics and reporting
