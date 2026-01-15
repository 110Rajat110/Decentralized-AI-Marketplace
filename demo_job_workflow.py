#!/usr/bin/env python
"""
Demo script to simulate a complete job workflow in the AI Marketplace
This script will:
1. Create a realistic job with proper container digest and CID
2. Place a bid as an operator
3. Accept the bid as a requester
4. Complete the job
5. Show the final result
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

def create_demo_job():
    """Create a realistic job with proper container digest and CID"""
    print("\n=== Creating Demo Job ===")
    
    # Get or create requester user
    requester_user, created = User.objects.get_or_create(
        username='demo_requester',
        defaults={
            'email': 'demo_requester@example.com',
            'first_name': 'Demo',
            'last_name': 'Requester'
        }
    )
    
    if created:
        requester_user.set_password('demo123')
        requester_user.save()
        print(f"Created requester user: {requester_user.username}")
    
    # Create or update user profile
    profile, profile_created = UserProfile.objects.get_or_create(
        user=requester_user,
        defaults={
            'user_type': 'requester',
            'wallet_address': '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266',
            'balance': 100.0
        }
    )
    
    if profile_created:
        print(f"Created profile for requester: {requester_user.username}")
    else:
        # Update existing profile
        profile.user_type = 'requester'
        profile.wallet_address = '0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266'
        profile.balance = 100.0
        profile.save()
        print(f"Updated profile for requester: {requester_user.username}")
    
    # Create a realistic job
    job = Job.objects.create(
        requester=requester_user.userprofile.wallet_address,
        container_digest='sha256:8b3b9a1a8b3b9a1a8b3b9a1a8b3b9a1a8b3b9a1a8b3b9a1a8b3b9a1a8b3b9a1a',
        input_cid='QmXoypizjW3WcaeFiV7aiDGw41FGVRNqGzLzX1Ck2z1uvH',
        expected_output_cid='QmYwAPJzv5CZsnA625s7Xf2tT7crEiTy6RzrFmNqYUQrY7',
        payout_amount=0.5,
        deadline=datetime.now() + timedelta(days=7),
        status=0  # Open
    )
    
    print(f"✓ Created Job #{job.id}")
    print(f"  - Container: {job.container_digest[:20]}...")
    print(f"  - Input CID: {job.input_cid}")
    print(f"  - Expected Output: {job.expected_output_cid}")
    print(f"  - Payout: {job.payout_amount} ETH")
    print(f"  - Deadline: {job.deadline.strftime('%Y-%m-%d')}")
    
    return job

def place_demo_bid(job):
    """Place a bid as an operator"""
    print("\n=== Placing Bid ===")
    
    # Get or create operator user
    operator_user, created = User.objects.get_or_create(
        username='demo_operator',
        defaults={
            'email': 'demo_operator@example.com',
            'first_name': 'Demo',
            'last_name': 'Operator'
        }
    )
    
    if created:
        operator_user.set_password('demo123')
        operator_user.save()
        print(f"Created operator user: {operator_user.username}")
    
    # Create or update user profile
    profile, profile_created = UserProfile.objects.get_or_create(
        user=operator_user,
        defaults={
            'user_type': 'operator',
            'wallet_address': '0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC',
            'balance': 10.0
        }
    )
    
    if profile_created:
        print(f"Created profile for operator: {operator_user.username}")
    else:
        # Update existing profile
        profile.user_type = 'operator'
        profile.wallet_address = '0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC'
        profile.balance = 10.0
        profile.save()
        print(f"Updated profile for operator: {operator_user.username}")
    
    # Place a bid
    bid = Bid.objects.create(
        job=job,
        operator=operator_user.userprofile.wallet_address,
        bid_amount=0.45,  # Slightly lower than payout
        estimated_completion_time=datetime.now() + timedelta(hours=24),
        status=0  # Pending
    )
    
    print(f"✓ Placed Bid #{bid.id}")
    print(f"  - Operator: {bid.operator}")
    print(f"  - Bid Amount: {bid.bid_amount} ETH")
    print(f"  - Est. Completion: {bid.estimated_completion_time.strftime('%Y-%m-%d %H:%M')}")
    
    return bid

def accept_demo_bid(job, bid):
    """Accept the bid as a requester"""
    print("\n=== Accepting Bid ===")
    
    # Update job status to assigned
    job.status = 2  # Assigned
    job.assigned_operator = bid.operator
    job.save()
    
    # Update bid status to accepted
    bid.status = 1  # Accepted
    bid.save()
    
    # Reject all other bids for this job
    Bid.objects.filter(job=job).exclude(id=bid.id).update(status=2)  # Rejected
    
    print(f"✓ Accepted Bid #{bid.id}")
    print(f"  - Job #{job.id} status: Assigned")
    print(f"  - Assigned Operator: {job.assigned_operator}")
    
    return job, bid

def complete_demo_job(job, bid):
    """Complete the job and show results"""
    print("\n=== Completing Job ===")
    
    # Update job status to completed
    job.status = 4  # Completed
    job.save()
    
    # Simulate payment
    requester_profile = UserProfile.objects.get(wallet_address=job.requester)
    operator_profile = UserProfile.objects.get(wallet_address=bid.operator)
    
    # Transfer funds (simplified)
    from decimal import Decimal
    requester_profile.balance -= Decimal(str(job.payout_amount))
    operator_profile.balance += Decimal(str(bid.bid_amount))
    
    requester_profile.save()
    operator_profile.save()
    
    print(f"✓ Completed Job #{job.id}")
    print(f"  - Final Status: {job.get_status_display()}")
    print(f"  - Payment Processed: {job.payout_amount} ETH")
    print(f"  - Operator Earned: {bid.bid_amount} ETH")
    
    return job, bid

def show_final_summary(job, bid):
    """Show the final summary of the completed job"""
    print("\n" + "="*50)
    print("FINAL JOB SUMMARY")
    print("="*50)
    print(f"Job ID: #{job.id}")
    print(f"Requester: {job.requester}")
    print(f"Operator: {bid.operator}")
    print(f"Container: {job.container_digest[:20]}...")
    print(f"Input CID: {job.input_cid}")
    print(f"Expected Output: {job.expected_output_cid}")
    print(f"Original Payout: {job.payout_amount} ETH")
    print(f"Accepted Bid: {bid.bid_amount} ETH")
    print(f"Job Status: {job.get_status_display()}")
    print(f"Created: {job.created_at.strftime('%Y-%m-%d %H:%M')}")
    print(f"Completed: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    # Show wallet balances
    requester = UserProfile.objects.get(wallet_address=job.requester)
    operator = UserProfile.objects.get(wallet_address=bid.operator)
    
    print(f"\nWallet Balances:")
    print(f"Requester ({requester.user.username}): {requester.balance} ETH")
    print(f"Operator ({operator.user.username}): {operator.balance} ETH")
    
    print("\n" + "="*50)
    print("✓ Demo workflow completed successfully!")
    print("="*50)

def main():
    """Main function to run the complete demo"""
    print("🚀 Starting AI Marketplace Demo Workflow")
    print("="*50)
    
    try:
        # Step 1: Create a demo job
        job = create_demo_job()
        
        # Step 2: Place a bid
        bid = place_demo_bid(job)
        
        # Step 3: Accept the bid
        job, bid = accept_demo_bid(job, bid)
        
        # Step 4: Complete the job
        job, bid = complete_demo_job(job, bid)
        
        # Step 5: Show final summary
        show_final_summary(job, bid)
        
        print("\n📝 Login Credentials:")
        print("Requester: demo_requester@example.com / demo123")
        print("Operator: demo_operator@example.com / demo123")
        print("\nYou can now log in to the web interface to see the completed job!")
        
    except Exception as e:
        print(f"\n❌ Error during demo: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
