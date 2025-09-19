import os
import logging
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from config import Config

logger = logging.getLogger(__name__)

class GoogleSheetsManager:
    def __init__(self):
        self.credentials_file = Config.GOOGLE_CREDENTIALS_FILE
        self.sheet_id = Config.GOOGLE_SHEET_ID
        self.service = None
        self.sheet_name = "Applications"
        
    def initialize(self):
        """Initialize Google Sheets API connection"""
        try:
            if not os.path.exists(self.credentials_file):
                raise FileNotFoundError(f"Credentials file not found: {self.credentials_file}")
            
            credentials = service_account.Credentials.from_service_account_file(
                self.credentials_file,
                scopes=['https://www.googleapis.com/auth/spreadsheets']
            )
            
            self.service = build('sheets', 'v4', credentials=credentials)
            logger.info("Google Sheets API initialized successfully")
            
            # Create headers if sheet doesn't exist
            self._ensure_headers()
            
        except Exception as e:
            logger.error(f"Failed to initialize Google Sheets: {str(e)}")
            raise
    
    def _ensure_headers(self):
        """Ensure the sheet has proper headers"""
        try:
            headers = [
                "Timestamp", "Full Name", "Email", "Phone Number", "NIC Number", 
                "Age", "Experience", "Education", "Current Work Status", 
                "Position Applied For", "CV File Name", "Status"
            ]
            
            # Check if headers exist
            range_name = f"{self.sheet_name}!A1:L1"
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.sheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            
            if not values or values[0] != headers:
                # Add headers
                body = {
                    'values': [headers]
                }
                
                self.service.spreadsheets().values().update(
                    spreadsheetId=self.sheet_id,
                    range=range_name,
                    valueInputOption='RAW',
                    body=body
                ).execute()
                
                logger.info("Headers added to Google Sheet")
                
        except Exception as e:
            logger.error(f"Error ensuring headers: {str(e)}")
    
    def add_application(self, application_data):
        """Add a new application to Google Sheets"""
        try:
            if not self.service:
                raise Exception("Google Sheets not initialized")
            
            # Prepare row data
            row_data = [
                application_data.get('timestamp', ''),
                application_data.get('full_name', ''),
                application_data.get('email', ''),
                application_data.get('phone_number', ''),
                application_data.get('nic_number', ''),
                application_data.get('age', ''),
                application_data.get('experience', ''),
                application_data.get('education', ''),
                application_data.get('current_work_status', ''),
                application_data.get('position_applied_for', ''),
                application_data.get('cv_file_name', ''),
                'New'
            ]
            
            # Append to sheet
            range_name = f"{self.sheet_name}!A:L"
            body = {
                'values': [row_data]
            }
            
            result = self.service.spreadsheets().values().append(
                spreadsheetId=self.sheet_id,
                range=range_name,
                valueInputOption='RAW',
                insertDataOption='INSERT_ROWS',
                body=body
            ).execute()
            
            logger.info(f"Application added to Google Sheets: {application_data.get('full_name')}")
            return True
            
        except Exception as e:
            logger.error(f"Error adding application to Google Sheets: {str(e)}")
            return False
    
    def get_applications_count(self):
        """Get total number of applications"""
        try:
            range_name = f"{self.sheet_name}!A:A"
            result = self.service.spreadsheets().values().get(
                spreadsheetId=self.sheet_id,
                range=range_name
            ).execute()
            
            values = result.get('values', [])
            return len(values) - 1  # Subtract 1 for header row
            
        except Exception as e:
            logger.error(f"Error getting applications count: {str(e)}")
            return 0
