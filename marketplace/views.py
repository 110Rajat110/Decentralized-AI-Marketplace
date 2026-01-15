from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect
from django.core.paginator import Paginator
from django.db.models import Q, Count, Sum
from .models import Job, Bid, UserProfile
import json
from datetime import datetime, timedelta


def index_view(request):
    """Main landing page"""
    return render(request, 'marketplace/index.html')


def auth_view(request):
    """Authentication page"""
    return render(request, 'marketplace/auth.html')


def requester_dashboard(request):
    """Requester dashboard"""
    if not request.user.is_authenticated:
        return redirect('auth')
    
    try:
        profile = request.user.userprofile
        if profile.user_type != 'requester':
            messages.error(request, 'Access denied. Requester access required.')
            return redirect('auth')
    except UserProfile.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('auth')
    
    # Get requester's jobs
    jobs = Job.objects.filter(requester=request.user.userprofile.wallet_address).order_by('-created_at')
    
    context = {
        'user': request.user,
        'profile': profile,
        'jobs': jobs,
        'stats': {
            'total_jobs': jobs.count(),
            'active_jobs': jobs.filter(status__in=[0, 1, 2, 3]).count(),
            'completed_jobs': jobs.filter(status=4).count(),
            'total_spent': jobs.filter(status=6).aggregate(total=Sum('payout_amount'))['total'] or 0,
        }
    }
    return render(request, 'marketplace/requester.html', context)


def operator_dashboard(request):
    """Operator dashboard"""
    if not request.user.is_authenticated:
        return redirect('auth')
    
    try:
        profile = request.user.userprofile
        if profile.user_type != 'operator':
            messages.error(request, 'Access denied. Operator access required.')
            return redirect('auth')
    except UserProfile.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('auth')
    
    # Get available jobs and operator's bids
    available_jobs = Job.objects.filter(status=0).order_by('-created_at')
    my_bids = Bid.objects.filter(operator=request.user.userprofile.wallet_address).order_by('-created_at')
    
    context = {
        'user': request.user,
        'profile': profile,
        'available_jobs': available_jobs,
        'my_bids': my_bids,
        'stats': {
            'total_bids': my_bids.count(),
            'accepted_bids': my_bids.filter(status=1).count(),
            'total_earned': my_bids.filter(status=1).aggregate(total=Sum('bid_amount'))['total'] or 0,
        }
    }
    return render(request, 'marketplace/operator.html', context)


def admin_dashboard(request):
    """Admin dashboard"""
    if not request.user.is_authenticated:
        return redirect('auth')
    
    try:
        profile = request.user.userprofile
        if profile.user_type != 'admin':
            messages.error(request, 'Access denied. Admin access required.')
            return redirect('auth')
    except UserProfile.DoesNotExist:
        messages.error(request, 'User profile not found.')
        return redirect('auth')
    
    # Get system statistics
    jobs = Job.objects.all()
    bids = Bid.objects.all()
    users = UserProfile.objects.all()
    
    context = {
        'user': request.user,
        'profile': profile,
        'stats': {
            'total_users': users.count(),
            'total_jobs': jobs.count(),
            'total_bids': bids.count(),
            'active_jobs': jobs.filter(status__in=[0, 1, 2, 3]).count(),
            'completed_jobs': jobs.filter(status=4).count(),
        },
        'recent_jobs': jobs[:10],
        'recent_bids': bids[:10],
    }
    return render(request, 'marketplace/admin.html', context)


def blockchain_view(request):
    """Blockchain monitor page"""
    return render(request, 'marketplace/blockchain.html')


@csrf_protect
def login_view(request):
    """Handle login"""
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user_type = request.POST.get('type')
        
        # Try to find user by email first
        try:
            user = User.objects.get(email=email)
            # Then authenticate with username
            user = authenticate(request, username=user.username, password=password)
        except User.DoesNotExist:
            user = None
        
        if user is not None:
            try:
                profile = user.userprofile
                if profile.user_type == user_type:
                    login(request, user)
                    messages.success(request, f'Welcome back, {user.username}!')
                    
                    # Redirect based on user type
                    if user_type == 'requester':
                        return redirect('requester')
                    elif user_type == 'operator':
                        return redirect('operator')
                    else:
                        return redirect('admin')
                else:
                    messages.error(request, 'Invalid account type for this user.')
            except UserProfile.DoesNotExist:
                messages.error(request, 'User profile not found.')
        else:
            messages.error(request, 'Invalid email or password.')
    
    return redirect('auth')


@csrf_protect
def signup_view(request):
    """Handle signup"""
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')
        user_type = request.POST.get('type')
        wallet = request.POST.get('wallet')
        
        # Validation
        if password != confirm:
            messages.error(request, 'Passwords do not match.')
            return redirect('auth')
        
        # Check if user already exists
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email already registered.')
            return redirect('auth')
        
        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=name
        )
        
        # Create user profile
        try:
            UserProfile.objects.create(
                user=user,
                user_type=user_type,
                wallet_address=wallet,
                balance=10 if user_type == 'requester' else 0
            )
        except Exception as e:
            # If profile creation fails, delete user and show error
            user.delete()
            messages.error(request, f'Error creating profile: {str(e)}')
            return redirect('auth')
        
        messages.success(request, f'Account created successfully! Welcome, {name}!')
        
        # Auto login
        login(request, user)
        
        # Redirect based on user type
        if user_type == 'requester':
            return redirect('requester')
        elif user_type == 'operator':
            return redirect('operator')
        else:
            return redirect('admin')
    
    return redirect('auth')


def logout_view(request):
    """Handle logout"""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('auth')


# API Endpoints
def api_jobs(request):
    """Get all jobs"""
    jobs = Job.objects.all().order_by('-created_at')
    jobs_data = []
    
    for job in jobs:
        jobs_data.append({
            'id': job.id,
            'container_digest': job.container_digest,
            'input_cid': job.input_cid,
            'expected_output_cid': job.expected_output_cid,
            'payout_amount': str(job.payout_amount),
            'deadline': job.deadline.isoformat(),
            'status': job.status,
            'created_at': job.created_at.isoformat(),
        })
    
    return JsonResponse({'jobs': jobs_data})


def api_job_bids(request, job_id):
    """Get bids for a specific job"""
    try:
        job = Job.objects.get(id=job_id)
        bids = job.bids.all().order_by('-created_at')
        bids_data = []
        
        for bid in bids:
            bids_data.append({
                'id': bid.id,
                'job_id': bid.job.id,
                'operator': bid.operator,
                'bid_amount': str(bid.bid_amount),
                'estimated_completion_time': bid.estimated_completion_time.isoformat(),
                'status': bid.status,
                'created_at': bid.created_at.isoformat(),
            })
        
        return JsonResponse({'bids': bids_data})
    except Job.DoesNotExist:
        return JsonResponse({'error': 'Job not found'}, status=404)


def api_place_bid(request, job_id):
    """Place a bid on a job"""
    if request.method == 'POST':
        try:
            job = Job.objects.get(id=job_id)
            
            # Create bid
            bid = Bid.objects.create(
                job=job,
                operator=request.user.userprofile.wallet_address,
                bid_amount=float(request.POST.get('bid_amount')),
                estimated_completion_time=datetime.now() + timedelta(hours=int(request.POST.get('estimated_time', 24)))
            )
            
            return JsonResponse({
                'success': True,
                'message': f'Bid placed successfully on Job #{job_id}!',
                'bid_id': bid.id
            })
        except Job.DoesNotExist:
            return JsonResponse({'error': 'Job not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def api_create_job(request):
    """Create a new job"""
    if request.method == 'POST':
        try:
            # Handle file uploads
            container_file = request.FILES.get('container_file')
            input_file = request.FILES.get('input_file')
            
            # Generate container digest if file is uploaded
            if container_file:
                import hashlib
                container_digest = hashlib.sha256(container_file.read()).hexdigest()
                container_file.seek(0)  # Reset file pointer
            else:
                container_digest = request.POST.get('container_digest')
            
            # Generate input CID if file is uploaded
            if input_file:
                # Simulate IPFS CID generation (in real app, this would upload to IPFS)
                input_cid = f"Qm{hashlib.sha256(input_file.read()).hexdigest()[:32]}"
                input_file.seek(0)  # Reset file pointer
            else:
                input_cid = request.POST.get('input_cid')
            
            job = Job.objects.create(
                requester=request.user.userprofile.wallet_address,
                container_digest=container_digest,
                container_file=container_file,
                input_cid=input_cid,
                input_file=input_file,
                expected_output_cid=request.POST.get('expected_output_cid'),
                payout_amount=float(request.POST.get('payout_amount')),
                deadline=datetime.now() + timedelta(days=int(request.POST.get('deadline_days', 7)))
            )
            
            return JsonResponse({
                'success': True,
                'message': f'Job #{job.id} created successfully!',
                'job_id': job.id,
                'container_digest': job.container_digest,
                'input_cid': job.input_cid
            })
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def api_job_detail(request, job_id):
    """Get details of a specific job"""
    try:
        job = Job.objects.get(id=job_id)
        
        # Check if user has permission to view this job
        if request.user.is_authenticated:
            user_wallet = request.user.userprofile.wallet_address
            if job.requester != user_wallet and not Bid.objects.filter(job=job, operator=user_wallet).exists():
                return JsonResponse({'error': 'Permission denied'}, status=403)
        
        bids = job.bids.all().order_by('bid_amount')
        bids_data = [{
            'id': bid.id,
            'operator': bid.operator,
            'bid_amount': str(bid.bid_amount),
            'estimated_completion_time': bid.estimated_completion_time.isoformat(),
            'status': bid.status,
            'created_at': bid.created_at.isoformat(),
        } for bid in bids]
        
        # Add file information
        job_data = {
            'id': job.id,
            'container_digest': job.container_digest,
            'container_file': job.container_file.url if job.container_file else None,
            'input_cid': job.input_cid,
            'input_file': job.input_file.url if job.input_file else None,
            'expected_output_cid': job.expected_output_cid,
            'payout_amount': str(job.payout_amount),
            'deadline': job.deadline.isoformat(),
            'status': job.status,
            'requester': job.requester,
            'created_at': job.created_at.isoformat(),
            'bids': bids_data
        }
        
        return JsonResponse(job_data)
    except Job.DoesNotExist:
        return JsonResponse({'error': 'Job not found'}, status=404)


def api_accept_bid(request, bid_id):
    """Accept a bid for a job"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    try:
        print(f"\n=== API Accept Bid Called ===")
        print(f"Bid ID: {bid_id}")
        print(f"User: {request.user.username}")
        print(f"User ID: {request.user.id}")
        print(f"Is Authenticated: {request.user.is_authenticated}")
        
        bid = Bid.objects.select_related('job').get(id=bid_id)
        job = bid.job
        
        print(f"Job ID: {job.id}")
        print(f"Job Requester: {job.requester}")
        print(f"Job Status: {job.status}")
        print(f"Job Created At: {job.created_at}")
        
        # Debug logging
        print(f"User has profile: {hasattr(request.user, 'userprofile')}")
        
        # Get user profile with error handling
        try:
            user_profile = request.user.userprofile
            user_wallet = str(user_profile.wallet_address).strip().lower() if user_profile.wallet_address else ""
            print(f"User Profile Wallet: {user_profile.wallet_address}")
            print(f"User Wallet (normalized): {user_wallet}")
        except UserProfile.DoesNotExist:
            print("UserProfile.DoesNotExist error")
            return JsonResponse({'error': 'User profile not found. Please complete your profile.'}, status=400)
        
        # Get wallet addresses and normalize them
        job_requester = str(job.requester).strip().lower() if job.requester else ""
        print(f"Job Requester (normalized): {job_requester}")
        
        # Check if the current user is the job requester
        if job_requester != user_wallet:
            print("WALLET ADDRESS MISMATCH!")
            print(f"Job requester: {job.requester}")
            print(f"User wallet: {user_wallet}")
            return JsonResponse({
                'error': f'Only the job requester can accept bids. Job requester: {job.requester}, Your wallet: {user_wallet}'
            }, status=403)
        
        # Check if the job is still open for bidding
        if job.status != 0:
            print(f"Job not open for bidding. Status: {job.status}")
            return JsonResponse({'error': 'This job is no longer accepting bids'}, status=400)
        
        print("All checks passed, accepting bid...")
        
        # Update job status to assigned
        job.status = 2  # Assigned
        job.assigned_operator = bid.operator
        job.save()
        
        # Update bid status to accepted
        bid.status = 1  # Accepted
        bid.save()
        
        # Reject all other bids for this job
        Bid.objects.filter(job=job).exclude(id=bid_id).update(status=2)  # 2 = Rejected
        
        print(f"Successfully accepted bid #{bid_id}")
        
        return JsonResponse({
            'success': True,
            'message': f'Bid #{bid_id} accepted successfully!',
            'job_id': job.id,
            'assigned_operator': bid.operator
        })
        
    except Bid.DoesNotExist:
        print(f"Bid.DoesNotExist: {bid_id}")
        return JsonResponse({'error': 'Bid not found'}, status=404)
    except Exception as e:
        print(f"Error in api_accept_bid: {str(e)}")
        import traceback
        traceback.print_exc()
        return JsonResponse({'error': str(e)}, status=400)


def api_submit_work(request, job_id):
    """Submit work for a job"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    if request.method == 'POST':
        try:
            job = Job.objects.get(id=job_id)
            
            # Check if user is the assigned operator
            if job.assigned_operator != request.user.userprofile.wallet_address:
                return JsonResponse({'error': 'Only the assigned operator can submit work'}, status=403)
            
            # Check if job is in assigned status
            if job.status != 2:
                return JsonResponse({'error': 'This job is not in a state that accepts submissions'}, status=400)
            
            # Handle file upload
            output_file = request.FILES.get('output_file')
            output_cid = request.POST.get('output_cid')
            notes = request.POST.get('notes', '')
            
            if not output_file:
                return JsonResponse({'error': 'Output file is required'}, status=400)
            
            # Generate output CID if not provided
            if not output_cid:
                import hashlib
                output_cid = f"Qm{hashlib.sha256(output_file.read()).hexdigest()[:32]}"
                output_file.seek(0)  # Reset file pointer
            
            # Create work submission
            from marketplace.models import WorkSubmission
            submission = WorkSubmission.objects.create(
                job=job,
                operator=request.user.userprofile.wallet_address,
                output_file=output_file,
                output_cid=output_cid,
                notes=notes
            )
            
            # Update job status to running (waiting for verification)
            job.status = 3  # Running
            job.save()
            
            return JsonResponse({
                'success': True,
                'message': f'Work submitted successfully for Job #{job_id}!',
                'job_id': job.id,
                'submission_id': submission.id,
                'output_cid': output_cid
            })
            
        except Job.DoesNotExist:
            return JsonResponse({'error': 'Job not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def api_verify_work(request, submission_id):
    """Verify submitted work"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'Authentication required'}, status=401)
    
    if request.method == 'POST':
        try:
            from marketplace.models import WorkSubmission
            submission = WorkSubmission.objects.get(id=submission_id)
            job = submission.job
            
            # Check if user is the job requester
            if job.requester != request.user.userprofile.wallet_address:
                return JsonResponse({'error': 'Only the job requester can verify work'}, status=403)
            
            # Get verification decision
            action = request.POST.get('action')  # 'approve' or 'reject'
            notes = request.POST.get('notes', '')
            
            if action == 'approve':
                submission.status = 1  # Verified
                job.status = 4  # Completed
                job.save()
                
                return JsonResponse({
                    'success': True,
                    'message': f'Work verified and job #{job.id} completed!',
                    'job_id': job.id
                })
            elif action == 'reject':
                submission.status = 2  # Rejected
                job.status = 2  # Back to assigned (operator can resubmit)
                job.save()
                
                return JsonResponse({
                    'success': True,
                    'message': f'Work rejected. Job #{job.id} is back to assigned status.',
                    'job_id': job.id
                })
            else:
                return JsonResponse({'error': 'Invalid action'}, status=400)
                
        except WorkSubmission.DoesNotExist:
            return JsonResponse({'error': 'Submission not found'}, status=404)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


def api_admin_stats(request):
    """Get admin statistics"""
    jobs = Job.objects.all()
    bids = Bid.objects.all()
    users = UserProfile.objects.all()
    
    stats = {
        'total_users': users.count(),
        'total_jobs': jobs.count(),
        'total_bids': bids.count(),
        'active_jobs': jobs.filter(status__in=[0, 1, 2, 3]).count(),
        'completed_jobs': jobs.filter(status=4).count(),
        'total_volume': jobs.filter(status=6).aggregate(total=Sum('payout_amount'))['total'] or 0,
    }
    
    return JsonResponse(stats)
