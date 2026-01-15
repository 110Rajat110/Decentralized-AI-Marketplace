import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from marketplace.models import UserProfile

User = get_user_model()

def create_demo_users():
    users_data = [
        {
            'email': 'admin@example.com',
            'password': 'admin123',
            'user_type': 'admin',
            'username': 'admin_user'
        },
        {
            'email': 'operator@example.com',
            'password': 'operator123',
            'user_type': 'operator',
            'username': 'operator_user'
        },
        {
            'email': 'requestor@example.com',
            'password': 'requestor123',
            'user_type': 'requester',
            'username': 'requester_user'
        }
    ]

    for user_data in users_data:
        try:
            # Create or get user
            user, created = User.objects.get_or_create(
                email=user_data['email'],
                defaults={
                    'username': user_data['username'],
                    'is_staff': user_data['user_type'] == 'admin'
                }
            )
            
            if created:
                user.set_password(user_data['password'])
                user.save()
                print(f"Created user: {user.email}")

            # Create or update profile
            profile, _ = UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'user_type': user_data['user_type'],
                    'wallet_address': f"0x{user_data['username']}1234567890abcdef",
                    'balance': 1000.00
                }
            )
            print(f"Profile updated for: {user.email}")

        except Exception as e:
            print(f"Error creating {user_data['email']}: {str(e)}")

if __name__ == "__main__":
    print("Creating demo users...")
    create_demo_users()
    print("Done!")
