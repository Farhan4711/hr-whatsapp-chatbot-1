import re
import json
import logging
from datetime import datetime
from whatsapp_bot import WhatsAppBot
from google_sheets import GoogleSheetsManager
from validators import Validators
import os

logger = logging.getLogger(__name__)

class ConversationManager:
    def __init__(self, whatsapp_bot, sheets_manager):
        self.whatsapp_bot = whatsapp_bot
        self.sheets_manager = sheets_manager
        self.validators = Validators()
        
        # Store user conversations
        self.conversations = {}
        
        # Application flow steps
        self.STEPS = {
            'WELCOME': 'welcome',
            'FULL_NAME': 'full_name',
            'EMAIL': 'email',
            'PHONE': 'phone',
            'NIC': 'nic',
            'EXPERIENCE': 'experience',
            'EDUCATION': 'education',
            'WORK_STATUS': 'work_status',
            'POSITION': 'position',
            'CV': 'cv',
            'CONFIRMATION': 'confirmation',
            'COMPLETED': 'completed'
        }
        
        # Trigger keywords for starting application
        self.APPLICATION_TRIGGERS = ['apply', 'application', 'job', 'work', 'teacher', 'position', 'career']
    
    def handle_message(self, message):
        """Handle incoming WhatsApp message"""
        try:
            from_number = message.get('from')
            message_text = message.get('text', {}).get('body', '').lower()
            message_id = message.get('id')
            
            # Mark message as read
            self.whatsapp_bot.mark_as_read(message_id)
            
            # Check if user wants to start application
            if self._is_application_trigger(message_text):
                self._start_application(from_number)
            else:
                # Continue existing conversation
                self._continue_conversation(from_number, message_text, message)
                
        except Exception as e:
            logger.error(f"Error handling message: {str(e)}")
            self.whatsapp_bot.send_message(
                from_number, 
                "Sorry, there was an error processing your message. Please try again."
            )
    
    def _is_application_trigger(self, message_text):
        """Check if message contains application trigger keywords"""
        return any(trigger in message_text for trigger in self.APPLICATION_TRIGGERS)
    
    def _start_application(self, from_number):
        """Start new application process"""
        self.conversations[from_number] = {
            'step': self.STEPS['WELCOME'],
            'data': {},
            'start_time': datetime.now()
        }
        
        welcome_message = """🎉 *Welcome to Our HR Application System!*

I'll help you apply for a position with us. Let me collect some information from you step by step.

*Please provide your full name:*"""
        
        self.whatsapp_bot.send_message(from_number, welcome_message)
    
    def _continue_conversation(self, from_number, message_text, message):
        """Continue existing conversation based on current step"""
        if from_number not in self.conversations:
            # No active conversation, check for triggers
            if self._is_application_trigger(message_text):
                self._start_application(from_number)
            else:
                self.whatsapp_bot.send_message(
                    from_number,
                    "Hi! 👋 To start an application, please type 'apply' or 'I want to apply'."
                )
            return
        
        conversation = self.conversations[from_number]
        current_step = conversation['step']
        
        # Handle file attachments (CV)
        if message.get('type') == 'document' and current_step == self.STEPS['CV']:
            self._handle_cv_upload(from_number, message)
            return
        
        # Process text responses based on current step
        if current_step == self.STEPS['FULL_NAME']:
            self._handle_full_name(from_number, message_text)
        elif current_step == self.STEPS['EMAIL']:
            self._handle_email(from_number, message_text)
        elif current_step == self.STEPS['PHONE']:
            self._handle_phone(from_number, message_text)
        elif current_step == self.STEPS['NIC']:
            self._handle_nic(from_number, message_text)
        elif current_step == self.STEPS['EXPERIENCE']:
            self._handle_experience(from_number, message_text)
        elif current_step == self.STEPS['EDUCATION']:
            self._handle_education(from_number, message_text)
        elif current_step == self.STEPS['WORK_STATUS']:
            self._handle_work_status(from_number, message_text)
        elif current_step == self.STEPS['POSITION']:
            self._handle_position(from_number, message_text)
        elif current_step == self.STEPS['CONFIRMATION']:
            self._handle_confirmation(from_number, message_text)
    
    def _handle_full_name(self, from_number, message_text):
        """Handle full name input"""
        if len(message_text.strip()) < 2:
            self.whatsapp_bot.send_message(
                from_number,
                "Please provide a valid full name (at least 2 characters)."
            )
            return
        
        self.conversations[from_number]['data']['full_name'] = message_text.strip().title()
        self.conversations[from_number]['step'] = self.STEPS['EMAIL']
        
        self.whatsapp_bot.send_message(
            from_number,
            f"Thanks {message_text.strip().title()}! 📧\n\n*Please provide your email address:*"
        )
    
    def _handle_email(self, from_number, message_text):
        """Handle email input"""
        if not self.validators.is_valid_email(message_text):
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Please provide a valid email address.\n\n*Example: john.doe@email.com*"
            )
            return
        
        self.conversations[from_number]['data']['email'] = message_text.strip().lower()
        self.conversations[from_number]['step'] = self.STEPS['PHONE']
        
        self.whatsapp_bot.send_message(
            from_number,
            "✅ Email saved!\n\n📱 *Please provide your phone number:*"
        )
    
    def _handle_phone(self, from_number, message_text):
        """Handle phone number input"""
        if not self.validators.is_valid_phone(message_text):
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Please provide a valid phone number.\n\n*Example: +1234567890 or 1234567890*"
            )
            return
        
        self.conversations[from_number]['data']['phone_number'] = message_text.strip()
        self.conversations[from_number]['step'] = self.STEPS['NIC']
        
        self.whatsapp_bot.send_message(
            from_number,
            "✅ Phone number saved!\n\n🆔 *Please provide your NIC number:*"
        )
    
    def _handle_nic(self, from_number, message_text):
        """Handle NIC number input"""
        nic_number = message_text.strip().replace('-', '').replace(' ', '')
        
        if not self.validators.is_valid_nic(nic_number):
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Please provide a valid NIC number.\n\n*Example: 1234567890123*"
            )
            return
        
        # Calculate age from NIC
        age = self.validators.calculate_age_from_nic(nic_number)
        if age < 18:
            self.whatsapp_bot.send_message(
                from_number,
                f"❌ Sorry, you must be at least 18 years old to apply. Your age is {age} years."
            )
            # Reset conversation
            del self.conversations[from_number]
            return
        
        self.conversations[from_number]['data']['nic_number'] = nic_number
        self.conversations[from_number]['data']['age'] = age
        self.conversations[from_number]['step'] = self.STEPS['EXPERIENCE']
        
        self.whatsapp_bot.send_message(
            from_number,
            f"✅ NIC number saved! (Age: {age} years)\n\n💼 *Please describe your work experience:*"
        )
    
    def _handle_experience(self, from_number, message_text):
        """Handle experience input"""
        if len(message_text.strip()) < 10:
            self.whatsapp_bot.send_message(
                from_number,
                "Please provide more details about your experience (at least 10 characters)."
            )
            return
        
        self.conversations[from_number]['data']['experience'] = message_text.strip()
        self.conversations[from_number]['step'] = self.STEPS['EDUCATION']
        
        self.whatsapp_bot.send_message(
            from_number,
            "✅ Experience saved!\n\n🎓 *Please provide your educational background:*"
        )
    
    def _handle_education(self, from_number, message_text):
        """Handle education input"""
        if len(message_text.strip()) < 5:
            self.whatsapp_bot.send_message(
                from_number,
                "Please provide your educational details (at least 5 characters)."
            )
            return
        
        self.conversations[from_number]['data']['education'] = message_text.strip()
        self.conversations[from_number]['step'] = self.STEPS['WORK_STATUS']
        
        self.whatsapp_bot.send_message(
            from_number,
            "✅ Education saved!\n\n💼 *What is your current work status?*\n\n1️⃣ Employed\n2️⃣ Unemployed\n3️⃣ Student\n4️⃣ Self-employed\n\n*Please type the number or your status:*"
        )
    
    def _handle_work_status(self, from_number, message_text):
        """Handle work status input"""
        status_map = {
            '1': 'Employed',
            '2': 'Unemployed', 
            '3': 'Student',
            '4': 'Self-employed',
            'employed': 'Employed',
            'unemployed': 'Unemployed',
            'student': 'Student',
            'self-employed': 'Self-employed',
            'self employed': 'Self-employed'
        }
        
        status = status_map.get(message_text.strip().lower())
        if not status:
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Please select a valid option:\n\n1️⃣ Employed\n2️⃣ Unemployed\n3️⃣ Student\n4️⃣ Self-employed"
            )
            return
        
        self.conversations[from_number]['data']['current_work_status'] = status
        self.conversations[from_number]['step'] = self.STEPS['POSITION']
        
        self.whatsapp_bot.send_message(
            from_number,
            f"✅ Work status saved: {status}\n\n🎯 *Which position are you applying for?*\n\n*Please specify the position:*"
        )
    
    def _handle_position(self, from_number, message_text):
        """Handle position input"""
        if len(message_text.strip()) < 3:
            self.whatsapp_bot.send_message(
                from_number,
                "Please provide the position you're applying for (at least 3 characters)."
            )
            return
        
        self.conversations[from_number]['data']['position_applied_for'] = message_text.strip()
        self.conversations[from_number]['step'] = self.STEPS['CV']
        
        self.whatsapp_bot.send_message(
            from_number,
            f"✅ Position saved: {message_text.strip()}\n\n📄 *Please upload your CV/Resume as a document.*\n\n*Supported formats: PDF, DOC, DOCX*"
        )
    
    def _handle_cv_upload(self, from_number, message):
        """Handle CV file upload"""
        try:
            document = message.get('document', {})
            file_name = document.get('filename', '')
            mime_type = document.get('mime_type', '')
            
            # Validate file type
            allowed_types = ['application/pdf', 'application/msword', 
                           'application/vnd.openxmlformats-officedocument.wordprocessingml.document']
            
            if mime_type not in allowed_types:
                self.whatsapp_bot.send_message(
                    from_number,
                    "❌ Please upload a valid CV file (PDF, DOC, or DOCX format)."
                )
                return
            
            # Store file info
            self.conversations[from_number]['data']['cv_file_name'] = file_name
            self.conversations[from_number]['step'] = self.STEPS['CONFIRMATION']
            
            # Show confirmation
            self._show_confirmation(from_number)
            
        except Exception as e:
            logger.error(f"Error handling CV upload: {str(e)}")
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Error processing your CV. Please try uploading again."
            )
    
    def _show_confirmation(self, from_number):
        """Show application summary for confirmation"""
        data = self.conversations[from_number]['data']
        
        confirmation_message = f"""📋 *Application Summary*

*Name:* {data.get('full_name', 'N/A')}
*Email:* {data.get('email', 'N/A')}
*Phone:* {data.get('phone_number', 'N/A')}
*NIC:* {data.get('nic_number', 'N/A')}
*Age:* {data.get('age', 'N/A')} years
*Experience:* {data.get('experience', 'N/A')}
*Education:* {data.get('education', 'N/A')}
*Work Status:* {data.get('current_work_status', 'N/A')}
*Position:* {data.get('position_applied_for', 'N/A')}
*CV:* {data.get('cv_file_name', 'N/A')}

*Is this information correct?*

✅ Type 'yes' to submit
❌ Type 'no' to restart"""
        
        self.whatsapp_bot.send_message(from_number, confirmation_message)
    
    def _handle_confirmation(self, from_number, message_text):
        """Handle confirmation response"""
        response = message_text.strip().lower()
        
        if response in ['yes', 'y', 'confirm', 'submit']:
            self._submit_application(from_number)
        elif response in ['no', 'n', 'restart', 'cancel']:
            self._restart_application(from_number)
        else:
            self.whatsapp_bot.send_message(
                from_number,
                "Please type 'yes' to submit or 'no' to restart your application."
            )
    
    def _submit_application(self, from_number):
        """Submit application to Google Sheets"""
        try:
            conversation = self.conversations[from_number]
            data = conversation['data']
            
            # Add timestamp
            data['timestamp'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            
            # Save to Google Sheets
            success = self.sheets_manager.add_application(data)
            
            if success:
                # Send confirmation to candidate
                self.whatsapp_bot.send_message(
                    from_number,
                    """🎉 *Application Submitted Successfully!*

Thank you for your interest in joining our team. We have received your application and will review it shortly.

Our HR team will contact you within 2-3 business days.

*Application ID:* #APP-{}

Best regards,
HR Team""".format(self.sheets_manager.get_applications_count())
                )
                
                # Send notification to HR group
                self._notify_hr_team(data)
                
                # Mark conversation as completed
                conversation['step'] = self.STEPS['COMPLETED']
                
            else:
                self.whatsapp_bot.send_message(
                    from_number,
                    "❌ Sorry, there was an error submitting your application. Please try again later."
                )
                
        except Exception as e:
            logger.error(f"Error submitting application: {str(e)}")
            self.whatsapp_bot.send_message(
                from_number,
                "❌ Sorry, there was an error submitting your application. Please try again later."
            )
    
    def _restart_application(self, from_number):
        """Restart application process"""
        self.conversations[from_number] = {
            'step': self.STEPS['WELCOME'],
            'data': {},
            'start_time': datetime.now()
        }
        
        self.whatsapp_bot.send_message(
            from_number,
            "🔄 *Application Restarted*\n\nLet's start over. Please provide your full name:"
        )
    
    def _notify_hr_team(self, application_data):
        """Send notification to HR team WhatsApp group"""
        try:
            hr_message = f"""📢 *New Application Received*

*Name:* {application_data.get('full_name', 'N/A')}
*Position:* {application_data.get('position_applied_for', 'N/A')}
*Email:* {application_data.get('email', 'N/A')}
*Phone:* {application_data.get('phone_number', 'N/A')}
*Age:* {application_data.get('age', 'N/A')} years
*Experience:* {application_data.get('experience', 'N/A')[:100]}...

*Check Google Sheet for full details.*

*Application ID:* #APP-{self.sheets_manager.get_applications_count()}"""
            
            # Send to HR group (you'll need to implement this based on your setup)
            # self.whatsapp_bot.send_message(Config.HR_GROUP_ID, hr_message)
            
            logger.info(f"HR notification sent for application: {application_data.get('full_name')}")
            
        except Exception as e:
            logger.error(f"Error sending HR notification: {str(e)}")
