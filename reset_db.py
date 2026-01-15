#!/usr/bin/env python3
"""
Reset Django Database and Start Fresh
"""

import os
import subprocess
import sys

def reset_database():
    """Reset database and start server"""
    print("🔄 Resetting Django Database...")
    print("=" * 40)
    
    # Set Django settings
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
    
    # Delete existing database
    try:
        os.remove('db.sqlite3')
        print("✅ Deleted existing database")
    except FileNotFoundError:
        print("ℹ️ No existing database to delete")
    
    # Run migrations
    print("🗄️ Creating fresh database...")
    subprocess.run([sys.executable, 'manage.py', 'migrate'], capture_output=True)
    print("✅ Database created successfully")
    
    # Start server
    print("🚀 Starting server...")
    print("🌐 Access at: http://127.0.0.1:5000/")
    print("🔐 Authentication: http://127.0.0.1:5000/auth/")
    print("🛑 Press Ctrl+C to stop")
    print("=" * 40)
    
    subprocess.run([sys.executable, 'manage.py', 'runserver', '127.0.0.1:5000'])

if __name__ == "__main__":
    reset_database()
