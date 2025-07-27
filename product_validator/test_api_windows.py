#!/usr/bin/env python3
"""
Windows-compatible API testing script for Product Validation System
"""

import requests
import os
import json

def test_health_endpoint():
    """Test the health check endpoint"""
    print("🔍 Testing Health Endpoint...")
    try:
        response = requests.get('http://127.0.0.1:8000/api/health/')
        print(f"✅ Status Code: {response.status_code}")
        print(f"✅ Response: {json.dumps(response.json(), indent=2)}")
        return True
    except Exception as e:
        print(f"❌ Health check failed: {e}")
        return False

def test_api_documentation():
    """Test the API documentation endpoint"""
    print("\n🔍 Testing API Documentation...")
    try:
        response = requests.get('http://127.0.0.1:8000/api/validate-image/')
        print(f"✅ Status Code: {response.status_code}")
        print(f"✅ Response: {json.dumps(response.json(), indent=2)}")
        return True
    except Exception as e:
        print(f"❌ API documentation test failed: {e}")
        return False

def test_image_validation():
    """Test image validation with sample image"""
    print("\n🔍 Testing Image Validation...")
    
    # Check if sample image exists
    image_path = "yolov5/data/images/bus.jpg"
    if not os.path.exists(image_path):
        print(f"❌ Sample image not found: {image_path}")
        print("💡 You can test with any image file on your computer")
        return False
    
    try:
        # Open and send the image file
        with open(image_path, 'rb') as image_file:
            files = {'image': image_file}
            response = requests.post('http://127.0.0.1:8000/api/validate-image/', files=files)
        
        print(f"✅ Status Code: {response.status_code}")
        
        if response.status_code == 200:
            result = response.json()
            print(f"✅ Validation Result: {json.dumps(result, indent=2)}")
            
            # Analyze the result
            if result.get('is_valid'):
                print("🎉 Image PASSED validation!")
            else:
                print("⚠️ Image FAILED validation")
                print(f"   Prohibited objects found: {result.get('errors', [])}")
            
            print(f"   Detected objects: {result.get('detected_objects', [])}")
            print(f"   Processing time: {result.get('processing_time', 'N/A')} seconds")
            
        else:
            print(f"❌ Error response: {response.text}")
        
        return response.status_code == 200
        
    except Exception as e:
        print(f"❌ Image validation test failed: {e}")
        return False

def test_with_custom_image():
    """Test with a custom image file"""
    print("\n🔍 Testing with Custom Image...")
    print("💡 You can test with any image file on your computer")
    
    # Example paths you might have
    possible_paths = [
        "yolov5/data/images/zidane.jpg",
        "C:/Users/Public/Pictures/Sample Pictures/",
        "Desktop/",
    ]
    
    for path in possible_paths:
        if os.path.exists(path):
            print(f"✅ Found path: {path}")
            if os.path.isdir(path):
                files = [f for f in os.listdir(path) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
                if files:
                    print(f"   Image files found: {files[:3]}...")  # Show first 3
    
    print("\n💡 To test with your own image:")
    print("   1. Put an image file in the product_validator folder")
    print("   2. Modify this script to use your image path")
    print("   3. Run the script again")

def main():
    """Main testing function"""
    print("🚀 Product Validation System - Windows API Test")
    print("=" * 50)
    
    # Test 1: Health Check
    health_ok = test_health_endpoint()
    
    # Test 2: API Documentation
    docs_ok = test_api_documentation()
    
    # Test 3: Image Validation
    validation_ok = test_image_validation()
    
    # Test 4: Custom Image Info
    test_with_custom_image()
    
    # Summary
    print("\n" + "=" * 50)
    print("📊 TEST SUMMARY:")
    print(f"   Health Check: {'✅ PASS' if health_ok else '❌ FAIL'}")
    print(f"   API Documentation: {'✅ PASS' if docs_ok else '❌ FAIL'}")
    print(f"   Image Validation: {'✅ PASS' if validation_ok else '❌ FAIL'}")
    
    if health_ok and docs_ok:
        print("\n🎉 Your API is working perfectly!")
        print("🔗 Access your admin panel: http://127.0.0.1:8000/admin/")
        print("🔗 API Health: http://127.0.0.1:8000/api/health/")
        print("🔗 API Docs: http://127.0.0.1:8000/api/validate-image/")
    else:
        print("\n⚠️ Some tests failed. Check if Django server is running:")
        print("   python manage.py runserver")

if __name__ == "__main__":
    main()
