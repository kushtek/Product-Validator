import os
import time
from celery import shared_task
from django.conf import settings


@shared_task
def analyze_image_task(image_path):
    """
    Celery task to analyze an image using the ML service.
    
    Args:
        image_path (str): Path to the image file to analyze
        
    Returns:
        dict: Analysis results from the ML service
    """
    try:
        # Import ML service here to avoid import issues
        import sys
        from pathlib import Path
        
        # Add the project root to Python path
        project_root = Path(settings.BASE_DIR)
        if str(project_root) not in sys.path:
            sys.path.insert(0, str(project_root))
        
        # Import and use the ML service
        from ml_service import analyze_image
        
        # Record start time for performance tracking
        start_time = time.time()
        
        # Perform the analysis
        result = analyze_image(image_path)
        
        # Add processing time to result
        processing_time = time.time() - start_time
        result['processing_time'] = round(processing_time, 3)
        
        return result
        
    except ImportError as e:
        return {
            "error": f"ML service import error: {str(e)}",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["ML service unavailable"],
            "confidence_scores": {}
        }
    except Exception as e:
        return {
            "error": f"Analysis task error: {str(e)}",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["Task execution error"],
            "confidence_scores": {}
        }


@shared_task
def cleanup_old_images():
    """
    Celery task to clean up old uploaded images.
    This task can be scheduled to run periodically.
    """
    try:
        import os
        import time
        from pathlib import Path
        
        media_root = Path(settings.MEDIA_ROOT)
        uploads_dir = media_root / 'uploads'
        
        if not uploads_dir.exists():
            return {"message": "Uploads directory does not exist"}
        
        # Delete files older than 24 hours
        cutoff_time = time.time() - (24 * 60 * 60)  # 24 hours ago
        deleted_count = 0
        
        for file_path in uploads_dir.iterdir():
            if file_path.is_file():
                file_age = os.path.getmtime(file_path)
                if file_age < cutoff_time:
                    try:
                        file_path.unlink()
                        deleted_count += 1
                    except Exception as e:
                        print(f"Error deleting {file_path}: {e}")
        
        return {
            "message": f"Cleanup completed. Deleted {deleted_count} old files.",
            "deleted_count": deleted_count
        }
        
    except Exception as e:
        return {
            "error": f"Cleanup task error: {str(e)}",
            "deleted_count": 0
        }


@shared_task
def health_check():
    """
    Simple health check task for monitoring Celery worker status.
    """
    return {
        "status": "healthy",
        "timestamp": time.time(),
        "message": "Celery worker is running properly"
    }
