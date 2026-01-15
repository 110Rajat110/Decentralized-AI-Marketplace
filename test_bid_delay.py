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
from django.test import Client

def test_bid_acceptance_delay():
    print("=== Testing Bid Acceptance Delay ===")
    
    try:
        # Get demo users
        requester = User.objects.get(username='demo_requester')
        operator = User.objects.get(username='demo_operator')
        
        requester_profile = requester.userprofile
        operator_profile = operator.userprofile
        
        print(f"Requester: {requester.username}")
        print(f"Operator: {operator.username}")
        
        # Create a new job (fresh)
        job = Job.objects.create(
            container_digest="sha256:fresh_job_hash",
            input_cid="QmFreshInputCID",
            expected_output_cid="QmFreshOutputCID",
            payout_amount=Decimal('0.5'),
            deadline=datetime.now() + timedelta(days=7),
            requester=requester_profile.wallet_address,
            status=0  # Open
        )
        
        print(f"✅ Created fresh job #{job.id} at {job.created_at}")
        
        # Create a pending bid
        bid = Bid.objects.create(
            job=job,
            operator=operator_profile.wallet_address,
            bid_amount=Decimal('0.3'),
            estimated_completion_time=datetime.now() + timedelta(days=2),
            status=0  # Pending
        )
        
        print(f"✅ Created pending bid #{bid.id}")
        
        # Test 1: Try to accept immediately (should fail)
        print(f"\n--- Test 1: Immediate Acceptance (should fail) ---")
        client = Client()
        client.force_login(requester)
        
        response = client.post(f'/api/bids/{bid.id}/accept/')
        print(f"Response status: {response.status_code}")
        print(f"Response: {response.content.decode()}")
        
        if response.status_code == 400:
            print("✅ CORRECT: Immediate acceptance blocked")
        else:
            print("❌ ERROR: Immediate acceptance should have been blocked")
        
        # Test 2: Wait 6 minutes and try again (should succeed)
        print(f"\n--- Test 2: Acceptance after 6 minutes (should succeed) ---")
        
        # Simulate time passing by updating job created_at
        from django.utils import timezone
        old_time = job.created_at
        job.created_at = old_time - timedelta(minutes=6)
        job.save()
        
        response = client.post(f'/api/bids/{bid.id}/accept/')
        print(f"Response status: {response.status_code}")
        print(f"Response: {response.content.decode()}")
        
        if response.status_code == 200:
            print("✅ CORRECT: Delayed acceptance succeeded")
        else:
            print("❌ ERROR: Delayed acceptance should have succeeded")
        
        # Restore original time
        job.created_at = old_time
        job.save()
        
        print(f"\n🎯 Summary:")
        print(f"Job #{job.id} created at: {job.created_at}")
        print(f"Bid #{bid.id} can be accepted after: {job.created_at + timedelta(minutes=5)}")
        print(f"Current time: {datetime.now()}")
        print(f"\n📝 Test this in the web interface:")
        print(f"1. Login as demo_requester@example.com")
        print(f"2. Find Job #{job.id}")
        print(f"3. Click 'View Bids' - should see countdown timer")
        print(f"4. Wait 5 minutes, then 'Accept Bid' button will be enabled")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_bid_acceptance_delay()
