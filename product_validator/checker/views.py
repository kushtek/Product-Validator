import os
import uuid
from django.core.files.storage import default_storage
from django.conf import settings
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.parsers import MultiPartParser, FormParser
from .serializers import ImageUploadSerializer, ValidationResultSerializer, ErrorResponseSerializer
from .tasks import analyze_image_task


class ImageValidationAPIView(APIView):
    """
    API endpoint for product image validation using YOLOv5.
    
    POST /api/validate-image/
    - Accepts multipart/form-data with an 'image' field
    - Returns JSON with validation results
    """
    parser_classes = [MultiPartParser, FormParser]
    
    def post(self, request, *args, **kwargs):
        """
        Handle image upload and validation request.
        """
        # Validate the uploaded image
        serializer = ImageUploadSerializer(data=request.data)
        if not serializer.is_valid():
            error_response = {
                "error": "Invalid image upload",
                "is_valid": False,
                "detected_objects": [],
                "errors": list(serializer.errors.values())[0] if serializer.errors else ["Unknown validation error"],
                "confidence_scores": {}
            }
            return Response(error_response, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Get the uploaded image
            image_file = serializer.validated_data['image']
            
            # Generate unique filename
            file_extension = os.path.splitext(image_file.name)[1]
            unique_filename = f"{uuid.uuid4()}{file_extension}"
            
            # Create uploads directory if it doesn't exist
            uploads_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
            os.makedirs(uploads_dir, exist_ok=True)
            
            # Save the uploaded file
            file_path = os.path.join('uploads', unique_filename)
            saved_path = default_storage.save(file_path, image_file)
            full_path = os.path.join(settings.MEDIA_ROOT, saved_path)
            
            # Try to run analysis with Celery, fallback to direct execution
            try:
                # Try Celery first
                task = analyze_image_task.delay(full_path)
                result = task.get(timeout=120)  # Increased to 2 minutes
            except Exception as celery_error:
                # Fallback to direct ML service call if Celery/Redis not available
                print(f"Celery not available, using direct ML service: {celery_error}")
                try:
                    import sys
                    from pathlib import Path
                    
                    # Add the project root to Python path
                    project_root = Path(settings.BASE_DIR)
                    if str(project_root) not in sys.path:
                        sys.path.insert(0, str(project_root))
                    
                    # Import and use the ML service directly
                    from ml_service import analyze_image
                    import time
                    
                    start_time = time.time()
                    result = analyze_image(full_path)
                    processing_time = time.time() - start_time
                    result['processing_time'] = round(processing_time, 3)
                    
                except Exception as ml_error:
                    result = {
                        "error": f"ML service error: {str(ml_error)}",
                        "is_valid": False,
                        "detected_objects": [],
                        "errors": ["ML service unavailable"],
                        "confidence_scores": {}
                    }
            
            # Process the result
            try:
                
                # Clean up the uploaded file after analysis
                try:
                    if os.path.exists(full_path):
                        os.remove(full_path)
                except Exception as cleanup_error:
                    print(f"Warning: Could not clean up file {full_path}: {cleanup_error}")
                
                # Return the analysis results
                if 'error' in result:
                    return Response(result, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                else:
                    return Response(result, status=status.HTTP_200_OK)
                    
            except Exception as task_error:
                # Clean up file on task error
                try:
                    if os.path.exists(full_path):
                        os.remove(full_path)
                except:
                    pass
                
                error_response = {
                    "error": f"Analysis task failed: {str(task_error)}",
                    "is_valid": False,
                    "detected_objects": [],
                    "errors": ["Task execution timeout or failure"],
                    "confidence_scores": {}
                }
                return Response(error_response, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
                
        except Exception as e:
            error_response = {
                "error": f"Server error during image processing: {str(e)}",
                "is_valid": False,
                "detected_objects": [],
                "errors": ["Server processing error"],
                "confidence_scores": {}
            }
            return Response(error_response, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    def get(self, request, *args, **kwargs):
        """
        Handle GET requests - return API documentation.
        """
        api_info = {
            "endpoint": "/api/validate-image/",
            "method": "POST",
            "description": "Upload and validate product images using YOLOv5 object detection",
            "parameters": {
                "image": {
                    "type": "file",
                    "required": True,
                    "description": "Product image file (JPEG, PNG, WEBP)",
                    "max_size": "10MB"
                }
            },
            "response_format": {
                "is_valid": "boolean - Whether image passes validation",
                "detected_objects": "array - List of detected objects",
                "errors": "array - List of prohibited objects found",
                "confidence_scores": "object - Confidence scores for detections",
                "total_detections": "integer - Total number of objects detected",
                "message": "string - Human-readable validation message",
                "processing_time": "float - Time taken to process (seconds)"
            },
            "validation_rules": {
                "prohibited_objects": [
                    "person", "car", "truck", "bus", "motorcycle", "bicycle",
                    "traffic light", "stop sign", "cat", "dog", "horse", 
                    "sheep", "cow", "elephant", "bear", "zebra", "giraffe"
                ],
                "allowed_formats": ["JPEG", "JPG", "PNG", "WEBP"],
                "max_file_size": "10MB"
            },
            "example_response": {
                "is_valid": True,
                "detected_objects": ["handbag", "shoe"],
                "errors": [],
                "confidence_scores": {"handbag": 0.85, "shoe": 0.92},
                "total_detections": 2,
                "message": "Image validation passed - suitable for product listing",
                "processing_time": 1.234
            }
        }
        return Response(api_info, status=status.HTTP_200_OK)


class HealthCheckAPIView(APIView):
    """
    Simple health check endpoint to verify API is running.
    """
    
    def get(self, request, *args, **kwargs):
        """
        Return health status of the API.
        """
        health_info = {
            "status": "healthy",
            "service": "Product Image Validation API",
            "version": "1.0.0",
            "endpoints": {
                "validation": "/api/validate-image/",
                "health": "/api/health/"
            }
        }
        return Response(health_info, status=status.HTTP_200_OK)
