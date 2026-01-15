#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User

def check_bid_20():
    print("=== Checking Bid #20 ===")
    
    try:
        bid = Bid.objects.get(id=20)
        job = bid.job
        
        print(f"Bid ID: {bid.id}")
        print(f"Job ID: {job.id}")
        print(f"Job Requester: {job.requester}")
        print(f"Job Status: {job.status}")
        print(f"Operator: {bid.operator}")
        print(f"Bid Status: {bid.status}")
        
        # Check if there's a user with matching wallet
        try:
            user_profile = UserProfile.objects.get(wallet_address=job.requester)
            user = user_profile.user
            print(f"Found matching user: {user.username}")
            print(f"User authenticated: {user.is_authenticated}")
            
            # Test the exact comparison logic from api_accept_bid
            job_requester = str(job.requester).strip().lower()
            user_wallet = str(user_profile.wallet_address).strip().lower()
            
            print(f"Job requester (normalized): '{job_requester}'")
            print(f"User wallet (normalized): '{user_wallet}'")
            print(f"Match: {job_requester == user_wallet}")
            
        except UserProfile.DoesNotExist:
            print("No user found with this wallet address")
            
    except Bid.DoesNotExist:
        print("Bid #20 not found")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_bid_20()
