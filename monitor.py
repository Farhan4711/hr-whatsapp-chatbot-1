#!/usr/bin/env python3
"""
Monitoring script for HR WhatsApp Bot
Checks system health and sends alerts if needed
"""

import os
import sys
import time
import requests
import json
import logging
from datetime import datetime, timedelta
from config import Config

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/monitor.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class BotMonitor:
    def __init__(self):
        self.app_url = "http://localhost:5000"
        self.health_endpoint = f"{self.app_url}/health"
        self.check_interval = 60  # seconds
        self.max_failures = 3
        self.failure_count = 0
        self.last_check = None
        
    def check_health(self):
        """Check if the bot is healthy"""
        try:
            response = requests.get(self.health_endpoint, timeout=10)
            if response.status_code == 200:
                data = response.json()
                if data.get('status') == 'healthy':
                    logger.info("✅ Bot is healthy")
                    self.failure_count = 0
                    return True
            
            logger.warning(f"⚠️  Bot health check returned status {response.status_code}")
            self.failure_count += 1
            return False
            
        except requests.exceptions.RequestException as e:
            logger.error(f"❌ Health check failed: {str(e)}")
            self.failure_count += 1
            return False
    
    def check_disk_space(self):
        """Check available disk space"""
        try:
            statvfs = os.statvfs('.')
            free_bytes = statvfs.f_frsize * statvfs.f_bavail
            total_bytes = statvfs.f_frsize * statvfs.f_blocks
            free_percent = (free_bytes / total_bytes) * 100
            
            if free_percent < 10:
                logger.warning(f"⚠️  Low disk space: {free_percent:.1f}% free")
                return False
            else:
                logger.info(f"✅ Disk space OK: {free_percent:.1f}% free")
                return True
                
        except Exception as e:
            logger.error(f"❌ Disk space check failed: {str(e)}")
            return False
    
    def check_log_size(self):
        """Check if log files are getting too large"""
        try:
            log_files = ['logs/monitor.log', 'logs/app.log']
            max_size = 100 * 1024 * 1024  # 100MB
            
            for log_file in log_files:
                if os.path.exists(log_file):
                    size = os.path.getsize(log_file)
                    if size > max_size:
                        logger.warning(f"⚠️  Log file {log_file} is large: {size / 1024 / 1024:.1f}MB")
                        # Rotate log file
                        self.rotate_log_file(log_file)
                    else:
                        logger.info(f"✅ Log file {log_file} size OK: {size / 1024 / 1024:.1f}MB")
            
            return True
            
        except Exception as e:
            logger.error(f"❌ Log size check failed: {str(e)}")
            return False
    
    def rotate_log_file(self, log_file):
        """Rotate log file when it gets too large"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            backup_file = f"{log_file}.{timestamp}"
            os.rename(log_file, backup_file)
            
            # Create new empty log file
            with open(log_file, 'w') as f:
                f.write('')
            
            logger.info(f"✅ Log file rotated: {log_file} -> {backup_file}")
            
        except Exception as e:
            logger.error(f"❌ Log rotation failed: {str(e)}")
    
    def check_google_sheets_connection(self):
        """Check Google Sheets connection"""
        try:
            from google_sheets import GoogleSheetsManager
            
            sheets_manager = GoogleSheetsManager()
            sheets_manager.initialize()
            
            # Try to get applications count
            count = sheets_manager.get_applications_count()
            logger.info(f"✅ Google Sheets connected (Applications: {count})")
            return True
            
        except Exception as e:
            logger.error(f"❌ Google Sheets connection failed: {str(e)}")
            return False
    
    def check_whatsapp_config(self):
        """Check WhatsApp configuration"""
        try:
            if not Config.WHATSAPP_TOKEN or not Config.WHATSAPP_PHONE_NUMBER_ID:
                logger.error("❌ WhatsApp configuration incomplete")
                return False
            
            logger.info("✅ WhatsApp configuration OK")
            return True
            
        except Exception as e:
            logger.error(f"❌ WhatsApp configuration check failed: {str(e)}")
            return False
    
    def send_alert(self, message):
        """Send alert notification (implement based on your needs)"""
        logger.critical(f"🚨 ALERT: {message}")
        
        # Here you can implement various alert methods:
        # - Email notification
        # - SMS notification
        # - Slack notification
        # - Discord notification
        # - etc.
        
        # For now, just log the alert
        with open('logs/alerts.log', 'a') as f:
            f.write(f"{datetime.now().isoformat()} - {message}\n")
    
    def run_checks(self):
        """Run all health checks"""
        logger.info("🔍 Running health checks...")
        
        checks = [
            ("Health Check", self.check_health),
            ("Disk Space", self.check_disk_space),
            ("Log Size", self.check_log_size),
            ("Google Sheets", self.check_google_sheets_connection),
            ("WhatsApp Config", self.check_whatsapp_config)
        ]
        
        failed_checks = []
        
        for check_name, check_func in checks:
            try:
                if not check_func():
                    failed_checks.append(check_name)
            except Exception as e:
                logger.error(f"❌ {check_name} check failed with exception: {str(e)}")
                failed_checks.append(check_name)
        
        if failed_checks:
            self.failure_count += 1
            if self.failure_count >= self.max_failures:
                self.send_alert(f"Multiple health checks failed: {', '.join(failed_checks)}")
        else:
            self.failure_count = 0
        
        self.last_check = datetime.now()
        return len(failed_checks) == 0
    
    def run_continuous_monitoring(self):
        """Run continuous monitoring"""
        logger.info("🚀 Starting continuous monitoring...")
        
        while True:
            try:
                self.run_checks()
                time.sleep(self.check_interval)
                
            except KeyboardInterrupt:
                logger.info("🛑 Monitoring stopped by user")
                break
            except Exception as e:
                logger.error(f"❌ Monitoring error: {str(e)}")
                time.sleep(self.check_interval)
    
    def run_single_check(self):
        """Run a single health check"""
        logger.info("🔍 Running single health check...")
        success = self.run_checks()
        
        if success:
            logger.info("✅ All checks passed")
            sys.exit(0)
        else:
            logger.error("❌ Some checks failed")
            sys.exit(1)

def main():
    """Main function"""
    if len(sys.argv) > 1 and sys.argv[1] == '--once':
        # Run single check
        monitor = BotMonitor()
        monitor.run_single_check()
    else:
        # Run continuous monitoring
        monitor = BotMonitor()
        monitor.run_continuous_monitoring()

if __name__ == "__main__":
    main()
