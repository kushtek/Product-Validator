# 🪟 Windows PowerShell Testing Guide

## 🎯 **Testing Your Model on Windows**

Since you're using Windows PowerShell, here are the correct commands:

### **Method 1: PowerShell Commands**

**Test Health Endpoint:**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/health/" -Method GET
```

**Test Image Validation (PowerShell way):**
```powershell
# First, let's test if the endpoint responds
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/validate-image/" -Method GET
```

### **Method 2: Using Browser (Easiest)**

1. **Health Check**: Open browser and go to:
   ```
   http://127.0.0.1:8000/api/health/
   ```

2. **API Documentation**: Go to:
   ```
   http://127.0.0.1:8000/api/validate-image/
   ```

3. **Admin Panel**: Go to:
   ```
   http://127.0.0.1:8000/admin/
   ```

### **Method 3: PowerShell File Upload**

```powershell
# Create a simple test
$uri = "http://127.0.0.1:8000/api/validate-image/"
$filePath = "yolov5\data\images\bus.jpg"

# Check if file exists first
if (Test-Path $filePath) {
    Write-Host "File found: $filePath"
    # For file upload, we'll use browser method instead
} else {
    Write-Host "File not found: $filePath"
}
```

## 🚀 **Easiest Way to Test Your Model**

### **Step 1: Test Health Endpoint**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/health/"
```

**Expected Output:**
```json
{
  "status": "healthy",
  "service": "Product Image Validation API",
  "version": "1.0.0",
  "endpoints": {
    "validation": "/api/validate-image/",
    "health": "/api/health/"
  }
}
```

### **Step 2: Check API Documentation**
```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/api/validate-image/"
```

### **Step 3: Use Browser for File Upload Testing**

Since PowerShell file uploads are complex, use your browser:

1. Go to: `http://127.0.0.1:8000/api/validate-image/`
2. You'll see the API documentation
3. The endpoint is ready to receive POST requests with image files

## 🎯 **See Your Model Working in Admin Panel**

### **Step 1: Access Admin**
1. Go to: `http://127.0.0.1:8000/admin/`
2. Login with your superuser credentials
3. You'll see the **Product Validation System Admin**

### **Step 2: Explore the Models**
Click on each section:
- **Image validation requests** - See all API calls
- **Validation rules** - Configure prohibited objects  
- **System metrics** - Performance data

### **Step 3: Add Some Test Data**
1. Click "Validation rules" → "Add validation rule"
2. Create a rule:
   - Name: "No People"
   - Object name: "person"
   - Is prohibited: ✓ (checked)
   - Confidence threshold: 0.5

## 🧪 **Alternative Testing Methods**

### **Method A: Python Script Test**
Create a simple test file:

```python
# test_api.py
import requests

# Test health endpoint
response = requests.get('http://127.0.0.1:8000/api/health/')
print("Health Check:", response.json())

# Test API documentation
response = requests.get('http://127.0.0.1:8000/api/validate-image/')
print("API Docs:", response.json())
```

Run with:
```powershell
python test_api.py
```

### **Method B: Browser Developer Tools**
1. Open browser → F12 (Developer Tools)
2. Go to Console tab
3. Run JavaScript:
```javascript
fetch('http://127.0.0.1:8000/api/health/')
  .then(response => response.json())
  .then(data => console.log(data));
```

## 🎉 **What You Should See**

### **1. Health Endpoint Response:**
```json
{
  "status": "healthy",
  "service": "Product Image Validation API",
  "version": "1.0.0"
}
```

### **2. API Documentation Response:**
```json
{
  "endpoint": "/api/validate-image/",
  "method": "POST",
  "description": "Upload and validate product images using YOLOv5 object detection"
}
```

### **3. Admin Panel:**
- Professional dashboard
- Three model sections (Image requests, Rules, Metrics)
- Ability to add/edit validation rules

## 🔧 **Troubleshooting**

### **If PowerShell Commands Don't Work:**
```powershell
# Check if server is running
Test-NetConnection -ComputerName 127.0.0.1 -Port 8000
```

### **If Browser Shows Errors:**
1. Make sure Django server is running: `python manage.py runserver`
2. Check the terminal for any error messages
3. Try: `python manage.py check` to verify configuration

## 🎯 **Next Steps**

1. **Test Health**: Use PowerShell command above
2. **Check Admin**: Go to `/admin/` in browser
3. **Add Rules**: Create validation rules in admin
4. **Monitor**: Watch for any API calls in admin panel

**Your system is working - just use the Windows-compatible commands! 🚀**
