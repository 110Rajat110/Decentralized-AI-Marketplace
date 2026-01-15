#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User

def check_job_18():
    print("=== Checking Job #18 ===")
    
    try:
        job = Job.objects.get(id=18)
        print(f"Job ID: {job.id}")
        print(f"Job Status: {job.status} ({job.get_status_display()})")
        print(f"Job Requester: {job.requester}")
        print(f"Assigned Operator: {job.assigned_operator}")
        
        # Check all bids for this job
        bids = Bid.objects.filter(job=job).order_by('-id')
        print(f"\nTotal bids for Job #18: {bids.count()}")
        
        for bid in bids:
            print(f"\nBid #{bid.id}:")
            print(f"  Operator: {bid.operator}")
            print(f"  Status: {bid.status} ({bid.get_status_display()})")
            print(f"  Amount: {bid.bid_amount}")
            print(f"  Created: {bid.created_at}")
            
            # Check if this bid can be accepted
            if bid.status == 0:  # Pending
                print(f"  ✅ This bid CAN be accepted")
            else:
                print(f"  ❌ This bid cannot be accepted (already {bid.get_status_display()})")
        
        # Check who can accept bids for this job
        try:
            requester_profile = UserProfile.objects.get(wallet_address=job.requester)
            requester_user = requester_profile.user
            print(f"\n✅ Job requester found: {requester_user.username}")
            print(f"   User is authenticated: {requester_user.is_authenticated}")
            print(f"   User wallet: {requester_profile.wallet_address}")
        except UserProfile.DoesNotExist:
            print(f"\n❌ No user found with wallet: {job.requester}")
            
    except Job.DoesNotExist:
        print("Job #18 not found")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_job_18()
