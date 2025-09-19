import re
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class Validators:
    def __init__(self):
        # Email regex pattern
        self.email_pattern = re.compile(
            r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        )
        
        # Phone number patterns (supports various formats)
        self.phone_patterns = [
            re.compile(r'^\+?1?[2-9]\d{2}[2-9]\d{2}\d{4}$'),  # US format
            re.compile(r'^\+?[1-9]\d{1,14}$'),  # International format
            re.compile(r'^\d{10,15}$')  # Simple numeric format
        ]
        
        # NIC patterns (adjust based on your country's format)
        self.nic_pattern = re.compile(r'^\d{13}$')  # 13-digit NIC
    
    def is_valid_email(self, email):
        """Validate email format"""
        try:
            if not email or not isinstance(email, str):
                return False
            
            email = email.strip().lower()
            return bool(self.email_pattern.match(email))
            
        except Exception as e:
            logger.error(f"Error validating email {email}: {str(e)}")
            return False
    
    def is_valid_phone(self, phone):
        """Validate phone number format"""
        try:
            if not phone or not isinstance(phone, str):
                return False
            
            # Clean phone number
            cleaned_phone = re.sub(r'[^\d+]', '', phone.strip())
            
            # Check against patterns
            for pattern in self.phone_patterns:
                if pattern.match(cleaned_phone):
                    return True
            
            return False
            
        except Exception as e:
            logger.error(f"Error validating phone {phone}: {str(e)}")
            return False
    
    def is_valid_nic(self, nic):
        """Validate NIC number format"""
        try:
            if not nic or not isinstance(nic, str):
                return False
            
            # Clean NIC (remove spaces, dashes)
            cleaned_nic = re.sub(r'[^\d]', '', nic.strip())
            
            # Check length and format
            if len(cleaned_nic) != 13:
                return False
            
            # Check if all digits
            if not cleaned_nic.isdigit():
                return False
            
            return bool(self.nic_pattern.match(cleaned_nic))
            
        except Exception as e:
            logger.error(f"Error validating NIC {nic}: {str(e)}")
            return False
    
    def calculate_age_from_nic(self, nic):
        """Calculate age from NIC number (adjust logic based on your country's NIC format)"""
        try:
            if not self.is_valid_nic(nic):
                return 0
            
            # This is a simplified example for a 13-digit NIC
            # You'll need to adjust this based on your country's NIC format
            # For example, in some countries, the first 2 digits represent birth year
            
            # Extract year (assuming first 2 digits are year)
            year_str = nic[:2]
            
            # Convert to full year (assuming 20xx for years 00-30, 19xx for 31-99)
            if int(year_str) <= 30:
                birth_year = 2000 + int(year_str)
            else:
                birth_year = 1900 + int(year_str)
            
            # Calculate age
            current_year = datetime.now().year
            age = current_year - birth_year
            
            return max(0, age)  # Ensure non-negative age
            
        except Exception as e:
            logger.error(f"Error calculating age from NIC {nic}: {str(e)}")
            return 0
    
    def is_valid_file_type(self, filename, allowed_extensions=None):
        """Validate file type based on extension"""
        try:
            if not filename or not isinstance(filename, str):
                return False
            
            if allowed_extensions is None:
                allowed_extensions = ['.pdf', '.doc', '.docx']
            
            # Get file extension
            file_extension = filename.lower().split('.')[-1]
            
            return f'.{file_extension}' in allowed_extensions
            
        except Exception as e:
            logger.error(f"Error validating file type {filename}: {str(e)}")
            return False
    
    def is_valid_file_size(self, file_size, max_size_mb=10):
        """Validate file size"""
        try:
            if not isinstance(file_size, (int, float)):
                return False
            
            max_size_bytes = max_size_mb * 1024 * 1024
            return file_size <= max_size_bytes
            
        except Exception as e:
            logger.error(f"Error validating file size {file_size}: {str(e)}")
            return False
