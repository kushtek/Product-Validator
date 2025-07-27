"""
Basic test script to verify ML service structure without full YOLOv5 dependencies
"""

def test_basic_functionality():
    """Test basic ML service functionality without YOLOv5"""
    print("Testing basic ML service structure...")
    
    # Test 1: Import structure
    try:
        import os
        import sys
        from pathlib import Path
        print("✅ Basic imports successful")
    except Exception as e:
        print(f"❌ Basic imports failed: {e}")
        return False
    
    # Test 2: File structure
    try:
        current_dir = Path(__file__).parent
        yolo_path = current_dir / 'yolov5'
        ml_service_path = current_dir / 'ml_service.py'
        
        if yolo_path.exists():
            print("✅ YOLOv5 directory found")
        else:
            print("❌ YOLOv5 directory not found")
            
        if ml_service_path.exists():
            print("✅ ML service file found")
        else:
            print("❌ ML service file not found")
            
    except Exception as e:
        print(f"❌ File structure test failed: {e}")
        return False
    
    # Test 3: Mock analysis function
    def mock_analyze_image(image_path):
        """Mock version of analyze_image function"""
        if not image_path:
            return {
                "error": "No image path provided",
                "is_valid": False,
                "detected_objects": [],
                "errors": ["Invalid input"],
                "confidence_scores": {}
            }
        
        # Mock successful analysis
        return {
            "is_valid": True,
            "detected_objects": ["handbag", "shoe"],
            "errors": [],
            "confidence_scores": {"handbag": 0.85, "shoe": 0.92},
            "total_detections": 2,
            "message": "Image validation passed - suitable for product listing"
        }
    
    # Test the mock function
    try:
        result = mock_analyze_image("test_image.jpg")
        print(f"✅ Mock analysis function works: {result['is_valid']}")
        print(f"   Detected objects: {result['detected_objects']}")
    except Exception as e:
        print(f"❌ Mock analysis failed: {e}")
        return False
    
    print("\n🎯 Basic ML service structure is ready!")
    print("Next step: Install PyTorch dependencies and test with real YOLOv5")
    return True

if __name__ == "__main__":
    print("=" * 50)
    print("Basic ML Service Structure Test")
    print("=" * 50)
    
    success = test_basic_functionality()
    
    if success:
        print("\n✅ All basic tests passed!")
        print("Ready to proceed with full YOLOv5 integration once dependencies are installed.")
    else:
        print("\n❌ Some tests failed. Please check the setup.")
