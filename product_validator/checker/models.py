from django.db import models
from django.utils import timezone
import uuid


class ImageValidationRequest(models.Model):
    """
    Model to store image validation requests and results.
    """
    # Unique identifier for each validation request
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    # Image file information
    original_filename = models.CharField(max_length=255)
    file_size = models.PositiveIntegerField(help_text="File size in bytes")
    file_format = models.CharField(max_length=10, help_text="Image format (JPEG, PNG, etc.)")
    
    # Validation results
    is_valid = models.BooleanField(default=False, help_text="Whether image passes validation")
    detected_objects = models.JSONField(default=list, help_text="List of detected objects")
    prohibited_objects = models.JSONField(default=list, help_text="List of prohibited objects found")
    confidence_scores = models.JSONField(default=dict, help_text="Confidence scores for detections")
    
    # Processing information
    processing_time = models.FloatField(null=True, blank=True, help_text="Processing time in seconds")
    model_version = models.CharField(max_length=50, default="YOLOv5s", help_text="ML model version used")
    
    # Status tracking
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    error_message = models.TextField(blank=True, null=True, help_text="Error message if processing failed")
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Optional user tracking (for future authentication)
    user_ip = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Image Validation Request"
        verbose_name_plural = "Image Validation Requests"
        indexes = [
            models.Index(fields=['created_at']),
            models.Index(fields=['status']),
            models.Index(fields=['is_valid']),
        ]
    
    def __str__(self):
        return f"{self.original_filename} - {'Valid' if self.is_valid else 'Invalid'} ({self.status})"
    
    @property
    def total_detections(self):
        """Return total number of objects detected."""
        return len(self.detected_objects) if self.detected_objects else 0
    
    @property
    def validation_summary(self):
        """Return a human-readable validation summary."""
        if self.status == 'failed':
            return f"Processing failed: {self.error_message}"
        elif self.status == 'processing':
            return "Image is being processed..."
        elif self.status == 'pending':
            return "Image is queued for processing..."
        elif self.is_valid:
            return f"Image validation passed - {self.total_detections} objects detected"
        else:
            return f"Image validation failed - prohibited objects: {', '.join(self.prohibited_objects)}"


class ValidationRule(models.Model):
    """
    Model to store configurable validation rules.
    """
    name = models.CharField(max_length=100, unique=True, help_text="Rule name")
    object_name = models.CharField(max_length=100, help_text="Object name to detect")
    is_prohibited = models.BooleanField(default=True, help_text="Whether this object is prohibited")
    confidence_threshold = models.FloatField(default=0.5, help_text="Minimum confidence to trigger rule")
    
    # Rule metadata
    description = models.TextField(blank=True, help_text="Description of the validation rule")
    is_active = models.BooleanField(default=True, help_text="Whether this rule is currently active")
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['object_name']
        verbose_name = "Validation Rule"
        verbose_name_plural = "Validation Rules"
    
    def __str__(self):
        status = "Prohibited" if self.is_prohibited else "Allowed"
        return f"{self.object_name} - {status} (confidence >= {self.confidence_threshold})"


class SystemMetrics(models.Model):
    """
    Model to store system performance metrics.
    """
    date = models.DateField(default=timezone.now)
    
    # Processing metrics
    total_requests = models.PositiveIntegerField(default=0)
    successful_validations = models.PositiveIntegerField(default=0)
    failed_validations = models.PositiveIntegerField(default=0)
    
    # Performance metrics
    average_processing_time = models.FloatField(null=True, blank=True)
    max_processing_time = models.FloatField(null=True, blank=True)
    min_processing_time = models.FloatField(null=True, blank=True)
    
    # Validation results
    valid_images = models.PositiveIntegerField(default=0)
    invalid_images = models.PositiveIntegerField(default=0)
    
    # Most common detected objects (JSON field)
    common_objects = models.JSONField(default=dict, help_text="Most frequently detected objects")
    common_violations = models.JSONField(default=dict, help_text="Most common validation violations")
    
    class Meta:
        unique_together = ['date']
        ordering = ['-date']
        verbose_name = "System Metrics"
        verbose_name_plural = "System Metrics"
    
    def __str__(self):
        return f"Metrics for {self.date} - {self.total_requests} requests"
    
    @property
    def success_rate(self):
        """Calculate success rate percentage."""
        if self.total_requests == 0:
            return 0
        return (self.successful_validations / self.total_requests) * 100
    
    @property
    def validation_rate(self):
        """Calculate percentage of images that passed validation."""
        total_processed = self.valid_images + self.invalid_images
        if total_processed == 0:
            return 0
        return (self.valid_images / total_processed) * 100
