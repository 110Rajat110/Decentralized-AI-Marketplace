#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User
from django.test import Client
from django.contrib.auth import authenticate, login

def test_accept_bid():
    print("=== Testing Bid Acceptance ===")
    
    # Get the demo requester user
    try:
        user = User.objects.get(username='demo_requester')
        print(f"Found user: {user.username}")
        
        # Get user profile
        profile = user.userprofile
        print(f"User wallet: {profile.wallet_address}")
        
        # Find a pending bid for a job created by this user
        pending_bids = Bid.objects.filter(
            job__requester=profile.wallet_address,
            status=0  # Pending
        ).select_related('job')
        
        print(f"Found {pending_bids.count()} pending bids")
        
        if pending_bids.exists():
            bid = pending_bids.first()
            print(f"Testing with bid {bid.id} for job {bid.job.id}")
            print(f"Job requester: {bid.job.requester}")
            print(f"User wallet: {profile.wallet_address}")
            
            # Test the comparison logic
            job_requester = str(bid.job.requester).strip().lower()
            user_wallet = str(profile.wallet_address).strip().lower()
            
            print(f"Job requester (normalized): '{job_requester}'")
            print(f"User wallet (normalized): '{user_wallet}'")
            print(f"Match: {job_requester == user_wallet}")
            
            # Simulate API call
            client = Client()
            client.force_login(user)
            
            response = client.post(f'/api/bids/{bid.id}/accept/')
            print(f"Response status: {response.status_code}")
            print(f"Response content: {response.content.decode()}")
            
        else:
            print("No pending bids found to test")
            
    except User.DoesNotExist:
        print("Demo requester user not found")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_accept_bid()
