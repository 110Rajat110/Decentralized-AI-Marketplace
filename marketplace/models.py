from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    USER_TYPES = [
        ('requester', 'Requester'),
        ('operator', 'Operator'),
        ('admin', 'Admin'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    user_type = models.CharField(max_length=20, choices=USER_TYPES)
    wallet_address = models.CharField(max_length=42, null=True, blank=True)
    balance = models.DecimalField(max_digits=20, decimal_places=10, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.get_user_type_display()}"


class Job(models.Model):
    STATUS_CHOICES = [
        (0, 'Open'),
        (1, 'Bidding'),
        (2, 'Assigned'),
        (3, 'Running'),
        (4, 'Completed'),
        (5, 'Verified'),
        (6, 'Paid'),
        (7, 'Failed'),
        (8, 'Cancelled'),
    ]

    id = models.AutoField(primary_key=True)
    blockchain_id = models.BigIntegerField(unique=True, null=True, blank=True)
    requester = models.CharField(max_length=42)
    container_digest = models.TextField()
    container_file = models.FileField(upload_to='containers/', null=True, blank=True)
    input_cid = models.CharField(max_length=100)
    input_file = models.FileField(upload_to='inputs/', null=True, blank=True)
    expected_output_cid = models.CharField(max_length=100)
    payout_amount = models.DecimalField(max_digits=20, decimal_places=10)
    deadline = models.DateTimeField()
    status = models.IntegerField(choices=STATUS_CHOICES, default=0)
    assigned_operator = models.CharField(max_length=42, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Job #{self.id} - {self.get_status_display()}"


class WorkSubmission(models.Model):
    """Model for tracking work submissions"""
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='work_submissions')
    operator = models.CharField(max_length=42)
    output_file = models.FileField(upload_to='outputs/')
    output_cid = models.CharField(max_length=100, null=True, blank=True)
    notes = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)
    status = models.IntegerField(choices=[
        (0, 'Submitted'),
        (1, 'Verified'),
        (2, 'Rejected'),
    ], default=0)
    
    class Meta:
        ordering = ['-submitted_at']
    
    def __str__(self):
        return f"Work Submission for Job #{self.job.id}"


class Bid(models.Model):
    STATUS_CHOICES = [
        (0, 'Pending'),
        (1, 'Accepted'),
        (2, 'Rejected'),
    ]

    id = models.AutoField(primary_key=True)
    blockchain_id = models.BigIntegerField(unique=True, null=True, blank=True)
    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='bids')
    operator = models.CharField(max_length=42)
    bid_amount = models.DecimalField(max_digits=20, decimal_places=10, default=0)
    estimated_completion_time = models.DateTimeField()
    status = models.IntegerField(choices=STATUS_CHOICES, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Bid #{self.id} - {self.get_status_display()}"


