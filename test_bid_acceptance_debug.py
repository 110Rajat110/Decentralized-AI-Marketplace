#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User

def test_bid_acceptance():
    print("=== Testing Bid Acceptance ===")
    
    # Get all bids
    bids = Bid.objects.all()
    print(f"Total bids: {bids.count()}")
    
    for bid in bids:
        print(f"\n--- Bid {bid.id} ---")
        print(f"Job ID: {bid.job.id}")
        print(f"Job Requester: {bid.job.requester}")
        print(f"Job Status: {bid.job.status}")
        print(f"Operator: {bid.operator}")
        print(f"Status: {bid.status}")
        
        # Check if there's a user with matching wallet
        try:
            user_profile = UserProfile.objects.get(wallet_address=bid.job.requester)
            user = user_profile.user
            print(f"Found matching user: {user.username}")
            print(f"User authenticated: {user.is_authenticated}")
        except UserProfile.DoesNotExist:
            print("No user found with this wallet address")
    
    # Check demo users
    print("\n=== Demo Users ===")
    users = User.objects.all()
    for user in users:
        try:
            profile = user.userprofile
            print(f"User: {user.username}, Wallet: {profile.wallet_address}")
        except UserProfile.DoesNotExist:
            print(f"User: {user.username}, No profile")

if __name__ == "__main__":
    test_bid_acceptance()
