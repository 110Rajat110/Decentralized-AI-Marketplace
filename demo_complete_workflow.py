#!/usr/bin/env python
import os
import sys
import django
from decimal import Decimal
from datetime import datetime, timedelta

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_project.settings')
django.setup()

from marketplace.models import Job, Bid, UserProfile, User, WorkSubmission

def demo_complete_workflow():
    print("=== Complete Job Workflow Demo ===")
    
    try:
        # Get demo users
        requester = User.objects.get(username='demo_requester')
        operator = User.objects.get(username='demo_operator')
        
        requester_profile = requester.userprofile
        operator_profile = operator.userprofile
        
        print(f"1. Requester: {requester.username}")
        print(f"2. Operator: {operator.username}")
        
        # Step 1: Create a job
        print("\n--- Step 1: Creating Job ---")
        job = Job.objects.create(
            container_digest="sha256:demo_container_hash",
            input_cid="QmDemoInputCID",
            expected_output_cid="QmDemoOutputCID",
            payout_amount=Decimal('1.0'),
            deadline=datetime.now() + timedelta(days=7),
            requester=requester_profile.wallet_address,
            status=0  # Open
        )
        print(f"Created job #{job.id}")
        
        # Step 2: Operator places bid
        print("\n--- Step 2: Operator Placing Bid ---")
        bid = Bid.objects.create(
            job=job,
            operator=operator_profile.wallet_address,
            bid_amount=Decimal('0.8'),
            estimated_completion_time=datetime.now() + timedelta(days=3),
            status=0  # Pending
        )
        print(f"Created bid #{bid.id}")
        
        # Step 3: Requester accepts bid
        print("\n--- Step 3: Requester Accepting Bid ---")
        job.status = 2  # Assigned
        job.assigned_operator = operator_profile.wallet_address
        job.save()
        bid.status = 1  # Accepted
        bid.save()
        print(f"Accepted bid #{bid.id}, assigned to {operator_profile.wallet_address}")
        
        # Step 4: Operator submits work
        print("\n--- Step 4: Operator Submitting Work ---")
        
        # Create a simple text file for demo
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as temp_file:
            temp_file.write("This is the completed work output file content.")
            temp_file_path = temp_file.name
        
        # Open the file for Django's FileField
        from django.core.files import File
        with open(temp_file_path, 'rb') as f:
            submission = WorkSubmission.objects.create(
                job=job,
                operator=operator_profile.wallet_address,
                output_file=File(f, 'output.txt'),
                output_cid="QmDemoOutputResultCID",
                notes="Work completed successfully with all requirements met."
            )
        
        # Clean up temp file
        os.unlink(temp_file_path)
        print(f"Submitted work #{submission.id}")
        
        # Step 5: Update job status to running
        job.status = 3  # Running
        job.save()
        print("Job status updated to Running")
        
        print("\n=== Workflow Complete ===")
        print(f"Job #{job.id} is ready for verification!")
        print(f"Login as demo_requester@example.com to verify the submitted work.")
        print(f"Look for the 'Work Submitted' section on the job card.")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    demo_complete_workflow()
