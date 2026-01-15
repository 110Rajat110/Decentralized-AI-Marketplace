#!/usr/bin/env python
import os
import sys
import django
from decimal import Decimal
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User

def create_test_job_and_bid():
    print("=== Creating Test Job and Bid ===")
    
    try:
        # Get demo users
        requester = User.objects.get(username='demo_requester')
        operator = User.objects.get(username='demo_operator')
        
        requester_profile = requester.userprofile
        operator_profile = operator.userprofile
        
        print(f"Requester: {requester.username}, Wallet: {requester_profile.wallet_address}")
        print(f"Operator: {operator.username}, Wallet: {operator_profile.wallet_address}")
        
        # Create a new job
        job = Job.objects.create(
            container_digest="sha256:abc123def456",
            input_cid="QmTestInputCID123",
            expected_output_cid="QmTestOutputCID456",
            payout_amount=Decimal('0.5'),
            deadline=datetime.now() + timedelta(days=7),
            requester=requester_profile.wallet_address,
            status=0  # Open
        )
        
        print(f"Created job #{job.id}")
        
        # Create a bid for this job
        bid = Bid.objects.create(
            job=job,
            operator=operator_profile.wallet_address,
            bid_amount=Decimal('0.3'),
            estimated_completion_time=datetime.now() + timedelta(days=2),
            status=0  # Pending
        )
        
        print(f"Created bid #{bid.id} for job #{job.id}")
        print(f"\nNow you can test accepting bid #{bid.id} in the web interface!")
        print(f"Login as demo_requester@example.com and go to the requester dashboard.")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_test_job_and_bid()
