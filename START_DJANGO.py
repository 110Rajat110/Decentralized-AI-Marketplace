#!/usr/bin/env python3
"""
AI Marketplace - Django Version Quick Start
"""

import subprocess
import webbrowser
import time
import os
import sys

def install_requirements():
    """Install Django requirements"""
    print("📦 Installing Django requirements...")
    try:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'], 
                     check=True, capture_output=True)
        print("✅ Requirements installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        print("🔧 Try running: pip install -r requirements.txt")
        return False
    return True

def run_migrations():
    """Run Django migrations"""
    print("🗄️ Running database migrations...")
    try:
        subprocess.run([sys.executable, 'manage.py', 'migrate'], 
                     check=True, capture_output=True)
        print("✅ Migrations completed!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Migration failed: {e}")
        return False
    return True

def create_superuser():
    """Create demo superuser"""
    print("👤 Creating demo superuser...")
    try:
        # Create superuser non-interactively
        result = subprocess.run([
            sys.executable, 'manage.py', 'createsuperuser', 
            '--noinput', 
            '--username', 'admin',
            '--email', 'admin@demo.com'
        ], check=True, capture_output=True, text=True)
        
        # Set password
        from django.contrib.auth.models import User
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
        import django
        django.setup()
        
        user = User.objects.get(username='admin')
        user.set_password('admin123')
        user.save()
        
        print("✅ Demo superuser created!")
        print("   Username: admin")
        print("   Password: admin123")
    except Exception as e:
        print(f"❌ Failed to create superuser: {e}")
        return False
    return True

def start_django_server():
    """Start Django development server"""
    print("🚀 Starting Django AI Marketplace...")
    print("=" * 60)
    
    try:
        # Start Django server
        server_process = subprocess.Popen([sys.executable, 'manage.py', 'runserver', '127.0.0.1:8000'], 
                                       cwd=os.getcwd(),
                                       stdout=subprocess.PIPE, 
                                       stderr=subprocess.PIPE)
        print("✅ Django server starting...")
        time.sleep(3)  # Wait for server to start
        
    except Exception as e:
        print(f"❌ Failed to start server: {e}")
        return
    
    # Open browser
    print("🌐 Opening AI Marketplace in browser...")
    try:
        webbrowser.open('http://127.0.0.1:8000/')
        print("✅ Browser opened")
    except Exception as e:
        print(f"❌ Could not open browser: {e}")
    
    print("\n" + "=" * 60)
    print("🎉 Django AI Marketplace is Ready!")
    print("=" * 60)
    
    print("\n📱 Access Points:")
    print("🏠 Main Platform: http://127.0.0.1:8000/")
    print("🔐 Authentication: http://127.0.0.1:8000/auth/")
    print("👔 Requester: http://127.0.0.1:8000/requester/")
    print("⚙️ Operator: http://127.0.0.1:8000/operator/")
    print("🛡️ Admin: http://127.0.0.1:8000/admin/")
    
    print("\n🔑 Demo Accounts:")
    print("📧 Requester: requester@demo.com / demo123")
    print("👷 Operator: operator@demo.com / demo123")
    print("👨‍💻 Django Admin: admin / admin123")
    
    print("\n🛑 To stop: Press Ctrl+C in terminal")
    print("=" * 60)
    
    # Keep server running
    try:
        server_process.wait()
    except KeyboardInterrupt:
        print("\n🛑 Stopping Django server...")
        server_process.terminate()

def main():
    """Main setup function"""
    print("🐍 Django AI Marketplace - Setup & Start")
    print("=" * 60)
    
    # Step 1: Install requirements
    if not install_requirements():
        return
    
    # Step 2: Run migrations
    if not run_migrations():
        return
    
    # Step 3: Create superuser
    if not create_superuser():
        return
    
    # Step 4: Start server
    start_django_server()

if __name__ == "__main__":
    main()
