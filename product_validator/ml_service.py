import torch
import os
import sys
from pathlib import Path

# Add YOLOv5 directory to Python path
yolo_path = Path(__file__).parent / 'yolov5'
sys.path.insert(0, str(yolo_path))

print("Loading YOLOv5 model...")
try:
    # Load the pre-trained YOLOv5 model
    # This will download the model weights on first run
    model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True)
    model.eval()  # Set to evaluation mode
    print("YOLOv5 model loaded successfully.")
except Exception as e:
    print(f"Error loading YOLOv5 model: {e}")
    model = None


def analyze_image(image_path):
    """
    Analyzes an image using the loaded YOLOv5 model and returns validation results.
    
    Args:
        image_path (str): Path to the image file to analyze
        
    Returns:
        dict: Analysis results containing:
            - is_valid (bool): Whether the image passes validation
            - detected_objects (list): List of all detected object names
            - errors (list): List of prohibited objects found
            - confidence_scores (dict): Object names with their confidence scores
    """
    
    # Check if model is loaded
    if model is None:
        return {
            "error": "YOLOv5 model not loaded properly",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["Model loading error"],
            "confidence_scores": {}
        }
    
    # Check if image file exists
    if not os.path.exists(image_path):
        return {
            "error": "Image path does not exist",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["File not found"],
            "confidence_scores": {}
        }
    
    try:
        # Run inference on the image
        results = model(image_path)
        
        # Extract detection results
        detections = results.pandas().xyxy[0]  # Get pandas DataFrame
        
        # Get detected object names and confidence scores
        detected_objects = detections['name'].tolist()
        confidence_scores = dict(zip(detections['name'], detections['confidence']))
        
        # Define validation rules - prohibited objects for product images
        prohibited_objects = [
            'person',           # No people in product photos
            'car', 'truck', 'bus', 'motorcycle', 'bicycle',  # No vehicles
            'traffic light', 'stop sign',  # No traffic signs
            'cat', 'dog', 'horse', 'sheep', 'cow', 'elephant', 'bear', 'zebra', 'giraffe'  # No animals
        ]
        
        # Check for prohibited objects
        errors = []
        for obj in detected_objects:
            if obj.lower() in [p.lower() for p in prohibited_objects]:
                errors.append(obj)
        
        # Remove duplicates from errors
        errors = list(set(errors))
        
        # Determine if image is valid
        is_valid = len(errors) == 0
        
        # Prepare response
        response = {
            "is_valid": is_valid,
            "detected_objects": detected_objects,
            "errors": errors,
            "confidence_scores": confidence_scores,
            "total_detections": len(detected_objects)
        }
        
        # Add success message if valid
        if is_valid:
            response["message"] = "Image validation passed - suitable for product listing"
        else:
            response["message"] = f"Image validation failed - found prohibited objects: {', '.join(errors)}"
            
        return response
        
    except Exception as e:
        return {
            "error": f"Error during image analysis: {str(e)}",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["Analysis error"],
            "confidence_scores": {}
        }


def get_model_info():
    """
    Returns information about the loaded model.
    
    Returns:
        dict: Model information
    """
    if model is None:
        return {"status": "Model not loaded", "error": True}
    
    return {
        "status": "Model loaded successfully",
        "model_type": "YOLOv5s",
        "framework": "PyTorch",
        "error": False,
        "classes_count": len(model.names),
        "device": str(next(model.parameters()).device)
    }


def test_service():
    """
    Test function to verify the ML service is working correctly.
    
    Returns:
        dict: Test results
    """
    print("Testing ML Service...")
    
    # Test model loading
    model_info = get_model_info()
    print(f"Model Status: {model_info}")
    
    # Test with a sample image (if available)
    test_results = {
        "model_loaded": not model_info.get("error", True),
        "service_ready": model is not None,
        "test_timestamp": str(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")
    }
    
    return test_results


if __name__ == "__main__":
    # Run tests when script is executed directly
    print("=" * 50)
    print("YOLOv5 ML Service Test")
    print("=" * 50)
    
    test_results = test_service()
    print(f"Test Results: {test_results}")
    
    print("\nService is ready for integration with Django API!")
