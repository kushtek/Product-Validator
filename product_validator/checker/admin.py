from django.contrib import admin
from .models import ImageValidationRequest, ValidationRule, SystemMetrics


@admin.register(ImageValidationRequest)
class ImageValidationRequestAdmin(admin.ModelAdmin):
    """
    Admin interface for Image Validation Requests.
    """
    list_display = [
        'original_filename', 
        'is_valid', 
        'status', 
        'total_detections', 
        'processing_time',
        'created_at'
    ]
    list_filter = [
        'is_valid', 
        'status', 
        'file_format', 
        'model_version',
        'created_at'
    ]
    search_fields = [
        'original_filename', 
        'detected_objects',
        'prohibited_objects'
    ]
    readonly_fields = [
        'id', 
        'created_at', 
        'updated_at',
        'total_detections',
        'validation_summary'
    ]
    
    fieldsets = (
        ('File Information', {
            'fields': ('id', 'original_filename', 'file_size', 'file_format')
        }),
        ('Validation Results', {
            'fields': ('is_valid', 'detected_objects', 'prohibited_objects', 'confidence_scores')
        }),
        ('Processing Information', {
            'fields': ('status', 'processing_time', 'model_version', 'error_message')
        }),
        ('Tracking Information', {
            'fields': ('user_ip', 'user_agent', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
        ('Summary', {
            'fields': ('total_detections', 'validation_summary'),
            'classes': ('collapse',)
        })
    )
    
    def total_detections(self, obj):
        """Display total number of detections."""
        return obj.total_detections
    total_detections.short_description = 'Total Detections'
    
    def get_queryset(self, request):
        """Optimize queryset for admin list view."""
        return super().get_queryset(request).select_related()


@admin.register(ValidationRule)
class ValidationRuleAdmin(admin.ModelAdmin):
    """
    Admin interface for Validation Rules.
    """
    list_display = [
        'name',
        'object_name', 
        'is_prohibited', 
        'confidence_threshold',
        'is_active',
        'created_at'
    ]
    list_filter = [
        'is_prohibited', 
        'is_active',
        'confidence_threshold',
        'created_at'
    ]
    search_fields = [
        'name',
        'object_name', 
        'description'
    ]
    readonly_fields = [
        'created_at', 
        'updated_at'
    ]
    
    fieldsets = (
        ('Rule Configuration', {
            'fields': ('name', 'object_name', 'is_prohibited', 'confidence_threshold')
        }),
        ('Rule Status', {
            'fields': ('is_active', 'description')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )
    
    def get_form(self, request, obj=None, **kwargs):
        """Customize form for better UX."""
        form = super().get_form(request, obj, **kwargs)
        form.base_fields['confidence_threshold'].help_text = "Value between 0.0 and 1.0"
        return form


@admin.register(SystemMetrics)
class SystemMetricsAdmin(admin.ModelAdmin):
    """
    Admin interface for System Metrics.
    """
    list_display = [
        'date',
        'total_requests',
        'success_rate_display',
        'validation_rate_display',
        'average_processing_time'
    ]
    list_filter = [
        'date',
        'total_requests'
    ]
    readonly_fields = [
        'success_rate_display',
        'validation_rate_display'
    ]
    
    fieldsets = (
        ('Date', {
            'fields': ('date',)
        }),
        ('Request Metrics', {
            'fields': ('total_requests', 'successful_validations', 'failed_validations')
        }),
        ('Performance Metrics', {
            'fields': ('average_processing_time', 'max_processing_time', 'min_processing_time')
        }),
        ('Validation Results', {
            'fields': ('valid_images', 'invalid_images')
        }),
        ('Analysis Data', {
            'fields': ('common_objects', 'common_violations'),
            'classes': ('collapse',)
        }),
        ('Calculated Metrics', {
            'fields': ('success_rate_display', 'validation_rate_display'),
            'classes': ('collapse',)
        })
    )
    
    def success_rate_display(self, obj):
        """Display success rate as percentage."""
        return f"{obj.success_rate:.1f}%"
    success_rate_display.short_description = 'Success Rate'
    
    def validation_rate_display(self, obj):
        """Display validation rate as percentage."""
        return f"{obj.validation_rate:.1f}%"
    validation_rate_display.short_description = 'Validation Pass Rate'
    
    def has_add_permission(self, request):
        """Prevent manual creation of metrics (should be auto-generated)."""
        return False


# Customize admin site headers
admin.site.site_header = "Product Validation System Admin"
admin.site.site_title = "Product Validator Admin"
admin.site.index_title = "Welcome to Product Validation System Administration"
