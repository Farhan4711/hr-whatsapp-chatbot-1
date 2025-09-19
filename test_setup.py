#!/usr/bin/env python3
"""
Test script to verify HR WhatsApp Bot setup
Run this script to check if all components are properly configured
"""

import os
import sys
import json
from config import Config

def test_environment_variables():
    """Test if all required environment variables are set"""
    print("🔍 Testing environment variables...")
    
    required_vars = [
        'WHATSAPP_TOKEN',
        'WHATSAPP_PHONE_NUMBER_ID', 
        'WHATSAPP_VERIFY_TOKEN',
        'GOOGLE_CREDENTIALS_FILE',
        'GOOGLE_SHEET_ID'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not getattr(Config, var, None):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"❌ Missing environment variables: {', '.join(missing_vars)}")
        return False
    else:
        print("✅ All environment variables are set")
        return True

def test_google_credentials():
    """Test Google credentials file"""
    print("🔍 Testing Google credentials...")
    
    try:
        if not os.path.exists(Config.GOOGLE_CREDENTIALS_FILE):
            print(f"❌ Google credentials file not found: {Config.GOOGLE_CREDENTIALS_FILE}")
            return False
        
        with open(Config.GOOGLE_CREDENTIALS_FILE, 'r') as f:
            creds = json.load(f)
        
        required_fields = ['type', 'project_id', 'private_key', 'client_email']
        missing_fields = [field for field in required_fields if field not in creds]
        
        if missing_fields:
            print(f"❌ Missing fields in credentials file: {', '.join(missing_fields)}")
            return False
        
        print("✅ Google credentials file is valid")
        return True
        
    except Exception as e:
        print(f"❌ Error reading Google credentials: {str(e)}")
        return False

def test_google_sheets_connection():
    """Test Google Sheets API connection"""
    print("🔍 Testing Google Sheets connection...")
    
    try:
        from google_sheets import GoogleSheetsManager
        
        sheets_manager = GoogleSheetsManager()
        sheets_manager.initialize()
        
        # Try to get applications count
        count = sheets_manager.get_applications_count()
        print(f"✅ Google Sheets connected successfully (Current applications: {count})")
        return True
        
    except Exception as e:
        print(f"❌ Google Sheets connection failed: {str(e)}")
        return False

def test_whatsapp_config():
    """Test WhatsApp configuration"""
    print("🔍 Testing WhatsApp configuration...")
    
    try:
        from whatsapp_bot import WhatsAppBot
        
        bot = WhatsAppBot()
        
        if not bot.token or not bot.phone_number_id:
            print("❌ WhatsApp token or phone number ID not set")
            return False
        
        print("✅ WhatsApp configuration is valid")
        return True
        
    except Exception as e:
        print(f"❌ WhatsApp configuration error: {str(e)}")
        return False

def test_upload_directory():
    """Test upload directory"""
    print("🔍 Testing upload directory...")
    
    try:
        upload_dir = Config.UPLOAD_FOLDER
        
        if not os.path.exists(upload_dir):
            os.makedirs(upload_dir)
            print(f"✅ Created upload directory: {upload_dir}")
        else:
            print(f"✅ Upload directory exists: {upload_dir}")
        
        # Test write permissions
        test_file = os.path.join(upload_dir, 'test.txt')
        with open(test_file, 'w') as f:
            f.write('test')
        os.remove(test_file)
        
        print("✅ Upload directory is writable")
        return True
        
    except Exception as e:
        print(f"❌ Upload directory error: {str(e)}")
        return False

def test_imports():
    """Test if all modules can be imported"""
    print("🔍 Testing module imports...")
    
    modules = [
        'app',
        'whatsapp_bot', 
        'conversation_manager',
        'google_sheets',
        'validators'
    ]
    
    failed_imports = []
    
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module} imported successfully")
        except Exception as e:
            print(f"❌ Failed to import {module}: {str(e)}")
            failed_imports.append(module)
    
    return len(failed_imports) == 0

def main():
    """Run all tests"""
    print("🚀 HR WhatsApp Bot Setup Test")
    print("=" * 40)
    
    tests = [
        test_environment_variables,
        test_google_credentials,
        test_google_sheets_connection,
        test_whatsapp_config,
        test_upload_directory,
        test_imports
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"❌ Test {test.__name__} failed with exception: {str(e)}")
        print()
    
    print("=" * 40)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Run: python app.py")
        print("2. Set up ngrok: ngrok http 5000")
        print("3. Configure webhook in WhatsApp Business API")
        print("4. Test with a WhatsApp message")
    else:
        print("⚠️  Some tests failed. Please fix the issues above.")
        print("\nCommon solutions:")
        print("1. Check your .env file")
        print("2. Verify Google credentials file")
        print("3. Ensure Google Sheet is shared with service account")
        print("4. Check WhatsApp Business API settings")
    
    return passed == total

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
