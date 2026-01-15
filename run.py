#!/usr/bin/env python3
"""
Quick Django Start
"""

import os
import sys
import subprocess
import webbrowser

def main():
    print("🐍 Django AI Marketplace")
    print("=" * 40)
    
    # Set environment
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
    
    # Install requirements
    print("📦 Installing Django...")
    subprocess.run([sys.executable, '-m', 'pip', 'install', 'Django==4.2.7', 'djangorestframework==3.14.0'], 
                 capture_output=True)
    
    # Migrate
    print("🗄️ Migrating database...")
    subprocess.run([sys.executable, 'manage.py', 'migrate'], capture_output=True)
    
    # Start server
    print("🚀 Starting server on http://127.0.0.1:5000")
    subprocess.Popen([sys.executable, 'manage.py', 'runserver', '127.0.0.1:5000'])
    
    # Open browser
    webbrowser.open('http://127.0.0.1:5000/')
    
    print("✅ Ready! Access at http://127.0.0.1:5000/")

if __name__ == "__main__":
    main()
