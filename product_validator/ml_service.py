import torch
import os
import sys
from pathlib import Path

yolo_path = Path(__file__).parent / 'yolov5'
sys.path.insert(0, str(yolo_path))

print("Loading YOLOv5 model...")
try:
    model = torch.hub.load('ultralytics/yolov5', 'yolov5s', pretrained=True, force_reload=False)
    model.eval()
    
    import numpy as np
    dummy_img = np.zeros((640, 640, 3), dtype=np.uint8)
    _ = model(dummy_img)
    
    print("YOLOv5 model loaded and warmed up successfully.")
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
    
    if not os.path.exists(image_path):
        return {
            "error": "Image path does not exist",
            "is_valid": False,
            "detected_objects": [],
            "errors": ["File not found"],
            "confidence_scores": {}
        }
    
    try:
        results = model(image_path)
        detections = results.pandas().xyxy[0]
        detected_objects = detections['name'].tolist()
        confidence_scores = dict(zip(detections['name'], detections['confidence']))
        
        prohibited_objects = [
            'person',
            'car', 'truck', 'bus', 'motorcycle', 'bicycle',
            'traffic light', 'stop sign',
            'cat', 'dog', 'horse', 'sheep', 'cow', 'elephant', 'bear', 'zebra', 'giraffe'
        ]
        
        errors = []
        for obj in detected_objects:
            if obj.lower() in [p.lower() for p in prohibited_objects]:
                errors.append(obj)
        
        errors = list(set(errors))
        is_valid = len(errors) == 0
        
        response = {
            "is_valid": is_valid,
            "detected_objects": detected_objects,
            "errors": errors,
            "confidence_scores": confidence_scores,
            "total_detections": len(detected_objects)
        }
        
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
    
    model_info = get_model_info()
    print(f"Model Status: {model_info}")
    
    test_results = {
        "model_loaded": not model_info.get("error", True),
        "service_ready": model is not None,
        "test_timestamp": str(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU")
    }
    
    return test_results


if __name__ == "__main__":
    print("=" * 50)
    print("YOLOv5 ML Service Test")
    print("=" * 50)
    
    test_results = test_service()
    print(f"Test Results: {test_results}")
    
    print("\nService is ready for integration with Django API!")
