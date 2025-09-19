#!/usr/bin/env python3
"""
Production deployment script for HR WhatsApp Bot
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def run_command(command, description):
    """Run a command and handle errors"""
    print(f"🔧 {description}...")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✅ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ {description} failed: {e.stderr}")
        return False

def check_requirements():
    """Check if all requirements are met"""
    print("🔍 Checking requirements...")
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required")
        return False
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("❌ .env file not found. Please create it from env_example.txt")
        return False
    
    # Check if credentials.json exists
    if not os.path.exists('credentials.json'):
        print("❌ credentials.json not found. Please add your Google service account credentials")
        return False
    
    print("✅ All requirements met")
    return True

def install_dependencies():
    """Install Python dependencies"""
    return run_command("pip install -r requirements.txt", "Installing dependencies")

def create_systemd_service():
    """Create systemd service file"""
    print("🔧 Creating systemd service...")
    
    service_content = f"""[Unit]
Description=HR WhatsApp Bot
After=network.target

[Service]
Type=simple
User=www-data
WorkingDirectory={os.getcwd()}
Environment=PATH={os.getcwd()}/venv/bin
ExecStart={os.getcwd()}/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
"""
    
    try:
        with open('/etc/systemd/system/hr-whatsapp-bot.service', 'w') as f:
            f.write(service_content)
        print("✅ Systemd service created")
        return True
    except PermissionError:
        print("❌ Permission denied. Run with sudo or create service file manually")
        return False

def setup_nginx():
    """Setup nginx configuration"""
    print("🔧 Setting up nginx configuration...")
    
    nginx_config = """
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
"""
    
    try:
        with open('/etc/nginx/sites-available/hr-whatsapp-bot', 'w') as f:
            f.write(nginx_config)
        print("✅ Nginx configuration created")
        print("📝 Don't forget to:")
        print("   1. Update server_name in nginx config")
        print("   2. Enable site: sudo ln -s /etc/nginx/sites-available/hr-whatsapp-bot /etc/nginx/sites-enabled/")
        print("   3. Test config: sudo nginx -t")
        print("   4. Reload nginx: sudo systemctl reload nginx")
        return True
    except PermissionError:
        print("❌ Permission denied. Run with sudo or create nginx config manually")
        return False

def setup_ssl():
    """Setup SSL certificate with Let's Encrypt"""
    print("🔧 Setting up SSL certificate...")
    
    commands = [
        "sudo apt update",
        "sudo apt install certbot python3-certbot-nginx -y",
        "sudo certbot --nginx -d your-domain.com"
    ]
    
    for command in commands:
        if not run_command(command, f"Running: {command}"):
            print("⚠️  SSL setup may need manual intervention")
            break
    
    return True

def create_log_directory():
    """Create log directory"""
    log_dir = "logs"
    os.makedirs(log_dir, exist_ok=True)
    print(f"✅ Log directory created: {log_dir}")
    return True

def setup_firewall():
    """Setup basic firewall rules"""
    print("🔧 Setting up firewall...")
    
    commands = [
        "sudo ufw allow 22/tcp",  # SSH
        "sudo ufw allow 80/tcp",  # HTTP
        "sudo ufw allow 443/tcp", # HTTPS
        "sudo ufw --force enable"
    ]
    
    for command in commands:
        run_command(command, f"Running: {command}")
    
    return True

def main():
    """Main deployment function"""
    print("🚀 HR WhatsApp Bot Production Deployment")
    print("=" * 50)
    
    if not check_requirements():
        print("❌ Requirements check failed. Please fix the issues above.")
        return False
    
    # Create virtual environment
    if not os.path.exists('venv'):
        if not run_command("python3 -m venv venv", "Creating virtual environment"):
            return False
    
    # Activate virtual environment and install dependencies
    if not run_command("source venv/bin/activate && pip install -r requirements.txt", "Installing dependencies"):
        return False
    
    # Create necessary directories
    create_log_directory()
    
    # Setup systemd service
    create_systemd_service()
    
    # Setup nginx
    setup_nginx()
    
    # Setup SSL (optional)
    ssl_choice = input("Do you want to setup SSL certificate? (y/n): ").lower()
    if ssl_choice == 'y':
        setup_ssl()
    
    # Setup firewall
    firewall_choice = input("Do you want to setup firewall rules? (y/n): ").lower()
    if firewall_choice == 'y':
        setup_firewall()
    
    print("\n" + "=" * 50)
    print("🎉 Deployment completed!")
    print("\nNext steps:")
    print("1. Update nginx configuration with your domain")
    print("2. Enable and start the service:")
    print("   sudo systemctl enable hr-whatsapp-bot")
    print("   sudo systemctl start hr-whatsapp-bot")
    print("3. Configure WhatsApp webhook with your domain")
    print("4. Monitor logs: sudo journalctl -u hr-whatsapp-bot -f")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
