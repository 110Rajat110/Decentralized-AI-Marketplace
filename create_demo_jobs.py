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

def create_demo_jobs():
    print("=== Creating Multiple Demo Jobs ===")
    
    try:
        # Get demo users
        requester = User.objects.get(username='demo_requester')
        operator = User.objects.get(username='demo_operator')
        
        requester_profile = requester.userprofile
        operator_profile = operator.userprofile
        
        print(f"Requester: {requester.username}")
        print(f"Operator: {operator.username}")
        
        # Create multiple jobs with different statuses
        jobs_data = [
            {
                'container_digest': 'sha256:web_app_container',
                'input_cid': 'QmWebAppInputCID123',
                'expected_output_cid': 'QmWebAppOutputCID456',
                'payout_amount': Decimal('1.0'),
                'deadline_days': 7,
                'status': 0,  # Open - ready for bidding
                'description': 'Web Application Development'
            },
            {
                'container_digest': 'sha256:data_processing_job',
                'input_cid': 'QmDataProcessingInputCID789',
                'expected_output_cid': 'QmDataProcessingOutputCID012',
                'payout_amount': Decimal('0.8'),
                'deadline_days': 5,
                'status': 2,  # Assigned - has accepted bid
                'description': 'Data Processing Pipeline'
            },
            {
                'container_digest': 'sha256:ml_training_job',
                'input_cid': 'QmMLTrainingInputCID345',
                'expected_output_cid': 'QmMLTrainingOutputCID678',
                'payout_amount': Decimal('1.5'),
                'deadline_days': 10,
                'status': 3,  # Running - work submitted
                'description': 'Machine Learning Model Training'
            },
            {
                'container_digest': 'sha256:smart_contract_audit',
                'input_cid': 'QmSmartContractInputCID901',
                'expected_output_cid': 'QmSmartContractOutputCID234',
                'payout_amount': Decimal('2.0'),
                'deadline_days': 3,
                'status': 4,  # Completed - finished
                'description': 'Smart Contract Security Audit'
            }
        ]
        
        created_jobs = []
        
        for i, job_data in enumerate(jobs_data, 1):
            # Create job
            job = Job.objects.create(
                container_digest=job_data['container_digest'],
                input_cid=job_data['input_cid'],
                expected_output_cid=job_data['expected_output_cid'],
                payout_amount=job_data['payout_amount'],
                deadline=datetime.now() + timedelta(days=job_data['deadline_days']),
                requester=requester_profile.wallet_address,
                status=job_data['status']
            )
            
            print(f"✅ Created Job #{job.id}: {job_data['description']} ({job.get_status_display()})")
            created_jobs.append(job)
            
            # Create bids for open jobs
            if job_data['status'] == 0:  # Only for open jobs
                bid = Bid.objects.create(
                    job=job,
                    operator=operator_profile.wallet_address,
                    bid_amount=Decimal(str(float(job_data['payout_amount']) * 0.8)),  # 80% of payout
                    estimated_completion_time=datetime.now() + timedelta(days=2),
                    status=0  # Pending
                )
                print(f"   ✅ Created Bid #{bid.id}: {bid.bid_amount} ETH (Pending)")
            
            # Create work submissions for running jobs
            elif job_data['status'] == 3:  # Only for running jobs
                from marketplace.models import WorkSubmission
                import tempfile
                from django.core.files import File
                
                # Create a sample output file
                with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as temp_file:
                    temp_file.write(f"Completed work output for {job_data['description']}\n")
                    temp_file.write(f"Job ID: {job.id}\n")
                    temp_file.write(f"Operator: {operator_profile.wallet_address}\n")
                    temp_file.write(f"Completed at: {datetime.now()}\n")
                    temp_file_path = temp_file.name
                
                # Create work submission
                with open(temp_file_path, 'rb') as f:
                    submission = WorkSubmission.objects.create(
                        job=job,
                        operator=operator_profile.wallet_address,
                        output_file=File(f, f'output_job_{job.id}.txt'),
                        output_cid=f"QmOutputCID{job.id}",
                        notes=f"Completed {job_data['description']} successfully. All requirements met."
                    )
                
                print(f"   ✅ Created Work Submission #{submission.id}")
                
                # Clean up
                os.unlink(temp_file_path)
        
        print(f"\n🎯 Demo Jobs Created Successfully!")
        print(f"Total jobs created: {len(created_jobs)}")
        
        print(f"\n📝 Available Jobs for Testing:")
        print("1. Job with Open status - ready for bidding and acceptance")
        print("2. Job with Assigned status - already has accepted bid")
        print("3. Job with Running status - work submitted, ready for verification")
        print("4. Job with Completed status - finished workflow")
        
        print(f"\n🔗 Test Scenarios:")
        print("• Bidding on open jobs")
        print("• Accepting bids for open jobs")
        print("• Submitting work for assigned jobs")
        print("• Verifying work for running jobs")
        print("• Viewing completed jobs")
        
        print(f"\n👤 Login as demo_requester@example.com to test requester features")
        print(f"👷 Login as demo_operator@example.com to test operator features")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_demo_jobs()
