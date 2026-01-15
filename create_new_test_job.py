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

def create_new_test_job():
    print("=== Creating New Test Job ===")
    
    try:
        # Get demo users
        requester = User.objects.get(username='demo_requester')
        operator = User.objects.get(username='demo_operator')
        
        requester_profile = requester.userprofile
        operator_profile = operator.userprofile
        
        print(f"Requester: {requester.username}")
        print(f"Operator: {operator.username}")
        
        # Create a new job
        job = Job.objects.create(
            container_digest="sha256:new_test_container_hash",
            input_cid="QmNewTestInputCID",
            expected_output_cid="QmNewTestOutputCID",
            payout_amount=Decimal('0.5'),
            deadline=datetime.now() + timedelta(days=7),
            requester=requester_profile.wallet_address,
            status=0  # Open
        )
        
        print(f"✅ Created new job #{job.id}")
        
        # Create a pending bid for this job
        bid = Bid.objects.create(
            job=job,
            operator=operator_profile.wallet_address,
            bid_amount=Decimal('0.3'),
            estimated_completion_time=datetime.now() + timedelta(days=2),
            status=0  # Pending
        )
        
        print(f"✅ Created pending bid #{bid.id} for job #{job.id}")
        print(f"\n🎯 Now you can test accepting bid #{bid.id}!")
        print(f"📝 Login as demo_requester@example.com and go to requester dashboard")
        print(f"🔍 Look for Job #{job.id} and click 'View Bids'")
        print(f"✅ Bid #{bid.id} should show 'Pending' status and be acceptabl")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_new_test_job()
