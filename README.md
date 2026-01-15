# AI Marketplace - Django Version

A professional Django implementation of the AI Marketplace with the same beautiful frontend as the Flask demo.

## 🚀 Quick Start

### Method 1: Direct Setup
```bash
# Clone or copy this folder to your system
cd DJANGO_VERSION

# Install dependencies
pip install -r requirements.txt

# Run database migrations
python manage.py migrate

# Start the development server
python manage.py runserver 0.0.0.0:5000

# Or use the quick start script
python run.py
```

### Method 2: Git Repository (Recommended for deployment)
```bash
# Create a git repository
git init
git add .
git commit -m "Initial AI Marketplace Django implementation"

# Push to GitHub/GitLab
git remote add origin <your-repo-url>
git push -u origin main

# On another system:
git clone <your-repo-url>
cd DJANGO_VERSION
python run.py
```

## 🌐 Access Points

- **Main Platform**: http://127.0.0.1:5000/
- **Authentication**: http://127.0.0.1:5000/auth/
- **Requester Dashboard**: http://127.0.0.1:5000/requester/
- **Operator Dashboard**: http://127.0.0.1:5000/operator/
- **Admin Dashboard**: http://127.0.0.1:5000/admin/
- **Blockchain Monitor**: http://127.0.0.1:5000/blockchain/

## 🔑 Default Accounts

After first run, create accounts through the web interface:
- Visit http://127.0.0.1:5000/auth/
- Click "Sign Up" tab
- Create accounts with different roles

## 📁 Project Structure

```
DJANGO_VERSION/
├── manage.py                 # Django management script
├── run.py                   # Quick start script
├── requirements.txt           # Python dependencies
├── django_project/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── marketplace/             # Main Django app
│   ├── models.py           # Database models
│   ├── views.py            # Business logic
│   ├── urls.py             # App URLs
│   └── admin.py            # Django admin
└── templates/
    └── marketplace/
        ├── base.html          # Base template
        ├── index.html         # Landing page
        ├── auth.html          # Authentication
        ├── requester.html     # Requester dashboard
        ├── operator.html      # Operator dashboard
        ├── admin.html         # Admin dashboard
        └── blockchain.html    # Blockchain monitor
```

## 🛠️ Requirements

- Python 3.8+
- Django 4.2.7
- Django REST Framework 3.14.0
- Pillow 10.0.0

## 🌟 Features

- ✅ Professional Django backend
- ✅ Real database persistence (SQLite)
- ✅ Django authentication system
- ✅ RESTful APIs
- ✅ Django admin interface
- ✅ Beautiful glass morphism UI
- ✅ Multi-role system (Requester/Operator/Admin)
- ✅ Job creation and bidding
- ✅ Real-time statistics
- ✅ Blockchain monitoring interface
- ✅ Responsive design
- ✅ Production-ready architecture

## 🚀 Deployment

### Development
```bash
python run.py
```

### Production
```bash
# Install production dependencies
pip install gunicorn

# Collect static files
python manage.py collectstatic

# Run with Gunicorn
gunicorn django_project.wsgi:application --bind 0.0.0.0:8000
```

## 📧 Environment Variables

```bash
export DJANGO_SETTINGS_MODULE=django_project.settings
export SECRET_KEY=your-production-secret-key
export DEBUG=False
```

## 🎯 Demo Flow

1. **Landing Page** → Professional introduction
2. **Authentication** → Login/Signup system
3. **Role Selection** → Requester or Operator
4. **Dashboard Access** → Role-based interface
5. **Job Management** → Create, bid, track
6. **Admin Panel** → System monitoring

This Django implementation provides the same beautiful user experience as the Flask demo but with enterprise-grade backend capabilities!
