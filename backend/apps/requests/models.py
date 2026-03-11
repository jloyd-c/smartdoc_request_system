from django.db import models
from django.conf import settings
from django.utils import timezone


class DocumentRequest(models.Model):
    """
    Model for document requests submitted by students.
    """
    
    # Document type choices
    DOCUMENT_TYPE_CHOICES = [
        ('transcript', 'Official Transcript'),
        ('certificate', 'Certificate of Completion'),
        ('enrollment', 'Enrollment Verification'),
        ('diploma', 'Diploma Copy'),
        ('recommendation', 'Recommendation Letter'),
        ('other', 'Other Document'),
    ]
    
    # Status choices
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('under_review', 'Under Review'),
        ('processing', 'Processing'),
        ('ready', 'Ready for Pickup'),
        ('completed', 'Completed'),
        ('rejected', 'Rejected'),
        ('cancelled', 'Cancelled'),
    ]
    
    # Purpose choices
    PURPOSE_CHOICES = [
        ('employment', 'Employment'),
        ('further_study', 'Further Education'),
        ('scholarship', 'Scholarship Application'),
        ('personal', 'Personal Record'),
        ('transfer', 'School Transfer'),
        ('other', 'Other'),
    ]
    
    # Delivery method choices
    DELIVERY_CHOICES = [
        ('pickup', 'Pickup at Registrar Office'),
        ('email', 'Email (Digital Copy)'),
        ('mail', 'Mail to Address'),
    ]
    
    # Request Information
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='document_requests',
        help_text='Student who made the request'
    )
    
    request_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False,
        help_text='Unique request identifier (e.g., REQ-2024-001)'
    )
    
    document_type = models.CharField(
        max_length=20,
        choices=DOCUMENT_TYPE_CHOICES,
        help_text='Type of document requested'
    )
    
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        help_text='Current status of the request'
    )
    
    # Request Details
    copies = models.PositiveIntegerField(
        default=1,
        help_text='Number of copies requested'
    )
    
    purpose = models.CharField(
        max_length=20,
        choices=PURPOSE_CHOICES,
        help_text='Purpose of the request'
    )
    
    delivery_method = models.CharField(
        max_length=20,
        choices=DELIVERY_CHOICES,
        default='pickup',
        help_text='Preferred delivery method'
    )
    
    notes = models.TextField(
        blank=True,
        null=True,
        help_text='Additional notes or special instructions'
    )
    
    # Processing Information
    processed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='processed_requests',
        help_text='Staff member who processed the request'
    )
    
    rejection_reason = models.TextField(
        blank=True,
        null=True,
        help_text='Reason for rejection (if applicable)'
    )
    
    # Timestamps
    created_at = models.DateTimeField(
        auto_now_add=True,
        help_text='When the request was submitted'
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        help_text='Last update timestamp'
    )
    
    estimated_completion = models.DateField(
        null=True,
        blank=True,
        help_text='Estimated completion date'
    )
    
    completed_at = models.DateTimeField(
        null=True,
        blank=True,
        help_text='When the request was completed'
    )
    
    class Meta:
        db_table = 'document_requests'
        verbose_name = 'Document Request'
        verbose_name_plural = 'Document Requests'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'status']),
            models.Index(fields=['status', 'created_at']),
            models.Index(fields=['request_id']),
        ]
    
    def __str__(self):
        return f"{self.request_id} - {self.get_document_type_display()} ({self.status})"
    
    def save(self, *args, **kwargs):
        # Auto-generate request_id if not exists
        if not self.request_id:
            from datetime import datetime
            year = datetime.now().year
            # Get the count of requests this year
            count = DocumentRequest.objects.filter(
                created_at__year=year
            ).count() + 1
            self.request_id = f"REQ-{year}-{count:04d}"
        
        # Auto-set completed_at when status changes to completed
        if self.status == 'completed' and not self.completed_at:
            self.completed_at = timezone.now()
        
        super().save(*args, **kwargs)
    
    @property
    def processing_time(self):
        """Calculate processing time in days"""
        if self.completed_at:
            delta = self.completed_at - self.created_at
            return delta.days
        return None
    
    @property
    def is_overdue(self):
        """Check if request is overdue based on estimated completion"""
        if self.estimated_completion and self.status not in ['completed', 'rejected', 'cancelled']:
            from datetime import date
            return date.today() > self.estimated_completion
        return False


class RequestStatusHistory(models.Model):
    """
    Track status changes for audit trail
    """
    request = models.ForeignKey(
        DocumentRequest,
        on_delete=models.CASCADE,
        related_name='status_history'
    )
    
    old_status = models.CharField(
        max_length=20,
        choices=DocumentRequest.STATUS_CHOICES
    )
    
    new_status = models.CharField(
        max_length=20,
        choices=DocumentRequest.STATUS_CHOICES
    )
    
    changed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True
    )
    
    notes = models.TextField(blank=True, null=True)
    
    changed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'request_status_history'
        verbose_name = 'Status History'
        verbose_name_plural = 'Status Histories'
        ordering = ['-changed_at']
    
    def __str__(self):
        return f"{self.request.request_id}: {self.old_status} → {self.new_status}"