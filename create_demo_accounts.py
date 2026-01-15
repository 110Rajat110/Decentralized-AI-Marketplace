#!/usr/bin/env python
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from django.contrib.auth.models import User
from marketplace.models import UserProfile

print('Creating email-based accounts...')

# Create email-based accounts for your system
users = [
    ('admin', 'admin@example.com', 'admin123', 'admin'),
    ('operator', 'operator@example.com', 'operator123', 'operator'),
    ('requestor', 'requestor@example.com', 'requestor123', 'requester'),
]

for username, email, password, user_type in users:
    try:
        user = User.objects.create_user(
            username=f'{username}_{email}',  # Make username unique
            email=email,
            password=password,
        )
        UserProfile.objects.create(
            user=user,
            user_type=user_type,
            wallet_address=f'0x{username}1234567890abcdef'
        )
        print(f'Created {user_type}: {email}')
    except Exception as e:
        print(f'Error creating {email}: {e}')

print('\n=== Email Login Accounts ===')
for user in User.objects.all():
    try:
        profile = user.userprofile
        print(f'Email: {user.email}')
        print(f'Password: {user.username.split("_")[0]}123')
        print(f'Role: {profile.user_type}')
        print('---')
    except UserProfile.DoesNotExist:
        print(f'Email: {user.email} - No profile')
        print('---')
