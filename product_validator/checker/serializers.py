from rest_framework import serializers


class ImageUploadSerializer(serializers.Serializer):
    """
    Serializer for image upload and validation requests.
    """
    image = serializers.ImageField(
        required=True,
        help_text="Product image file to validate"
    )
    
    def validate_image(self, value):
        """
        Validate the uploaded image file.
        """
        # Check file size (max 10MB)
        max_size = 10 * 1024 * 1024  # 10MB
        if value.size > max_size:
            raise serializers.ValidationError(
                f"Image file too large. Maximum size is {max_size / (1024*1024):.1f}MB"
            )
        
        # Check file format
        allowed_formats = ['JPEG', 'JPG', 'PNG', 'WEBP']
        if hasattr(value, 'image'):
            format_name = value.image.format
            if format_name not in allowed_formats:
                raise serializers.ValidationError(
                    f"Unsupported image format. Allowed formats: {', '.join(allowed_formats)}"
                )
        
        return value


class ValidationResultSerializer(serializers.Serializer):
    """
    Serializer for image validation results.
    """
    is_valid = serializers.BooleanField(
        help_text="Whether the image passes validation rules"
    )
    detected_objects = serializers.ListField(
        child=serializers.CharField(),
        help_text="List of objects detected in the image"
    )
    errors = serializers.ListField(
        child=serializers.CharField(),
        help_text="List of validation errors (prohibited objects found)"
    )
    confidence_scores = serializers.DictField(
        child=serializers.FloatField(),
        help_text="Confidence scores for detected objects",
        required=False
    )
    total_detections = serializers.IntegerField(
        help_text="Total number of objects detected",
        required=False
    )
    message = serializers.CharField(
        help_text="Human-readable validation message",
        required=False
    )
    processing_time = serializers.FloatField(
        help_text="Time taken to process the image (seconds)",
        required=False
    )


class ErrorResponseSerializer(serializers.Serializer):
    """
    Serializer for error responses.
    """
    error = serializers.CharField(
        help_text="Error message describing what went wrong"
    )
    is_valid = serializers.BooleanField(
        default=False,
        help_text="Always false for error responses"
    )
    detected_objects = serializers.ListField(
        child=serializers.CharField(),
        default=list,
        help_text="Empty list for error responses"
    )
    errors = serializers.ListField(
        child=serializers.CharField(),
        help_text="List of error descriptions"
    )
