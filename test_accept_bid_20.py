#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User
from django.test import Client

def test_accept_bid_20():
    print("=== Testing Accept Bid #20 ===")
    
    try:
        # Get demo requester user
        user = User.objects.get(username='demo_requester')
        print(f"Testing as user: {user.username}")
        
        # Simulate API call
        client = Client()
        client.force_login(user)
        
        response = client.post('/api/bids/20/accept/')
        
        print(f"Response status: {response.status_code}")
        print(f"Response content: {response.content.decode()}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"Success: {result}")
        else:
            print(f"Error response: {response.content.decode()}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_accept_bid_20()
