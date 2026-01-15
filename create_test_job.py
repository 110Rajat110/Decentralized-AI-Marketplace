#!/usr/bin/env python
"""
Create a test job for bid acceptance testing
"""

import os
import sys
import django
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from marketplace.models import Job, Bid, UserProfile

User = get_user_model()

def create_test_job():
    """Create a test job"""
    print("=== Creating Test Job ===")
    
    # Get requester user
    requester_user = User.objects.get(username='demo_requester')
    requester_profile = UserProfile.objects.get(user=requester_user)
    
    # Create a new job
    job = Job.objects.create(
        requester=requester_profile.wallet_address,
        container_digest='sha256:test1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef',
        input_cid='QmTest1234567890abcdef',
        expected_output_cid='QmExpected1234567890abcdef',
        payout_amount=0.1,
        deadline=datetime.now() + timedelta(days=7),
        status=0  # Open
    )
    
    print(f"✓ Created Job #{job.id}")
    print(f"  - Requester: {job.requester}")
    print(f"  - Status: {job.get_status_display()}")
    
    # Create a test bid
    operator_user = User.objects.get(username='demo_operator')
    operator_profile = UserProfile.objects.get(user=operator_user)
    
    bid = Bid.objects.create(
        job=job,
        operator=operator_profile.wallet_address,
        bid_amount=0.08,
        estimated_completion_time=datetime.now() + timedelta(hours=24),
        status=0  # Pending
    )
    
    print(f"✓ Created Bid #{bid.id}")
    print(f"  - Operator: {bid.operator}")
    print(f"  - Amount: {bid.bid_amount} ETH")
    print(f"  - Status: {bid.get_status_display()}")
    
    print(f"\n📝 Test Data Ready!")
    print(f"Login as: demo_requester@example.com / demo123")
    print(f"Try to accept Bid #{bid.id} for Job #{job.id}")

if __name__ == "__main__":
    create_test_job()
