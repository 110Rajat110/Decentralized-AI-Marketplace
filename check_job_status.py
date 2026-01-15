#!/usr/bin/env python
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid

def check_job_status():
    print("=== Checking Job Status ===")
    
    # Check recent jobs
    jobs = Job.objects.all().order_by('-id')[:5]
    
    for job in jobs:
        print(f"\nJob {job.id}:")
        print(f"  Requester: {job.requester}")
        print(f"  Status: {job.status} ({job.get_status_display()})")
        print(f"  Assigned Operator: {job.assigned_operator}")
        
        # Check bids
        bids = job.bids.all()
        for bid in bids:
            print(f"  Bid {bid.id}: {bid.get_status_display()} by {bid.operator}")

if __name__ == "__main__":
    check_job_status()
