#!/usr/bin/env python
"""
Test script to debug bid acceptance issues
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from django.contrib.auth import get_user_model
from marketplace.models import Job, Bid, UserProfile

User = get_user_model()

def test_bid_acceptance():
    """Test bid acceptance functionality"""
    print("=== Testing Bid Acceptance ===")
    
    # Get the latest job and bid
    latest_job = Job.objects.latest('created_at')
    print(f"Latest Job: #{latest_job.id}")
    print(f"Job Requester: {latest_job.requester}")
    print(f"Job Status: {latest_job.get_status_display()}")
    
    # Get bids for this job
    bids = Bid.objects.filter(job=latest_job)
    print(f"Number of bids: {bids.count()}")
    
    for bid in bids:
        print(f"\nBid #{bid.id}:")
        print(f"  Operator: {bid.operator}")
        print(f"  Status: {bid.get_status_display()}")
        print(f"  Amount: {bid.bid_amount}")
    
    # Get user profiles
    requester_profile = UserProfile.objects.get(wallet_address=latest_job.requester)
    print(f"\nRequester Profile:")
    print(f"  User: {requester_profile.user.username}")
    print(f"  Wallet: {requester_profile.wallet_address}")
    print(f"  Type: {requester_profile.user_type}")
    
    # Check if there are any open jobs
    open_jobs = Job.objects.filter(status=0)
    print(f"\nOpen jobs count: {open_jobs.count()}")
    
    if open_jobs.exists():
        open_job = open_jobs.first()
        print(f"Open Job #{open_job.id}:")
        print(f"  Requester: {open_job.requester}")
        print(f"  Status: {open_job.get_status_display()}")
        
        # Check if there are bids for open jobs
        open_job_bids = Bid.objects.filter(job=open_job)
        print(f"  Bids for this job: {open_job_bids.count()}")
        
        for bid in open_job_bids:
            print(f"    Bid #{bid.id}: {bid.operator} - {bid.bid_amount} ETH")

if __name__ == "__main__":
    test_bid_acceptance()
