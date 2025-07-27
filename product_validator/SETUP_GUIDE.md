# 🚀 Product Validation System - Complete Setup & Running Guide

## 📋 **Quick Start - How to Run the Program**

### **Option 1: Simple Django Development (Recommended for Testing)**

```bash
# 1. Navigate to project directory
cd product_validator

# 2. Install Python dependencies
pip install django djangorestframework pillow

# 3. Run database migrations
python manage.py migrate

# 4. Start the Django development server
python manage.py runserver

# 5. Open your browser and go to:
# http://127.0.0.1:8000/api/health/
```

### **Option 2: Full Production Setup (Complete System)**

```bash
# 1. Install all dependencies
pip install -r requirements.txt

# 2. Install Redis (Windows)
# Download from: https://github.com/microsoftarchive/redis/releases
# Or use WSL/Docker

# 3. Start Redis server (separate terminal)
redis-server

# 4. Start Celery worker (separate terminal)
celery -A config worker --loglevel=info

# 5. Start Django server (separate terminal)
python manage.py runserver

# 6. Test the API endpoints
```

### **Option 3: Docker Deployment (Production Ready)**

```bash
# 1. Install Docker Desktop
# Download from: https://www.docker.com/products/docker-desktop

# 2. Build and run with Docker Compose
docker-compose up --build

# 3. Access the API at http://localhost:8000
```

---

## 🔧 **Detailed Setup Instructions**

### **Prerequisites**
- Python 3.11+ installed
- Git installed
- VSCode with GitHub integration (✅ You have this)

### **Step 1: Basic Setup**
```bash
# Clone or navigate to your project
cd product_validator

# Verify all files are present
dir  # Windows
ls   # Mac/Linux
```

### **Step 2: Install Dependencies**
```bash
# Install core dependencies
pip install django djangorestframework pillow

# For full ML functionality (optional)
pip install torch torchvision pandas celery redis
```

### **Step 3: Database Setup**
```bash
# Run migrations (creates SQLite database)
python manage.py migrate

# You should see output like:
# Operations to perform:
#   Apply all migrations: admin, auth, contenttypes, sessions
# Running migrations:
#   Applying contenttypes.0001_initial... OK
#   ...
```

### **Step 4: Start the Server**
```bash
# Start Django development server
python manage.py runserver

# You should see:
# Starting development server at http://127.0.0.1:8000/
```

---

## 🧪 **Testing Your Setup**

### **1. Test Health Endpoint**
Open browser and go to: `http://127.0.0.1:8000/api/health/`

**Expected Response:**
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

### **2. Test API Documentation**
Go to: `http://127.0.0.1:8000/api/validate-image/`

**Expected Response:**
```json
{
  "endpoint": "/api/validate-image/",
  "method": "POST",
  "description": "Upload and validate product images using YOLOv5 object detection",
  "parameters": {
    "image": {
      "type": "file",
      "required": true,
      "description": "Product image file (JPEG, PNG, WEBP)",
      "max_size": "10MB"
    }
  }
}
```

### **3. Test Image Upload (Using curl)**
```bash
# Test with a sample image
curl -X POST \
  http://127.0.0.1:8000/api/validate-image/ \
  -H 'Content-Type: multipart/form-data' \
  -F 'image=@path/to/your/image.jpg'
```

---

## 🐳 **Docker Setup (Advanced)**

### **Install Docker Desktop**
1. Download from: https://www.docker.com/products/docker-desktop
2. Install and start Docker Desktop
3. Verify installation: `docker --version`

### **Run with Docker**
```bash
# Build and start all services
docker-compose up --build

# This starts:
# - Django web server (port 8000)
# - Redis server (port 6379)
# - Celery worker
```

### **Docker Commands**
```bash
# Start services
docker-compose up

# Start in background
docker-compose up -d

# Stop services
docker-compose down

# View logs
docker-compose logs

# Rebuild after changes
docker-compose up --build
```

---

## 🔍 **Troubleshooting**

### **Common Issues & Solutions**

#### **1. "Module not found" errors**
```bash
# Solution: Install missing dependencies
pip install django djangorestframework pillow
```

#### **2. "Port already in use"**
```bash
# Solution: Use different port
python manage.py runserver 8001
```

#### **3. "Database errors"**
```bash
# Solution: Run migrations
python manage.py migrate
```

#### **4. "Redis connection failed"**
```bash
# Solution: Install and start Redis
# Windows: Download from GitHub releases
# Mac: brew install redis
# Linux: sudo apt-get install redis-server
```

#### **5. "Docker not found"**
```bash
# Solution: Install Docker Desktop
# Download from docker.com
```

---

## 📊 **What Each Component Does**

### **Django Server (Port 8000)**
- Handles HTTP requests
- Serves API endpoints
- Manages file uploads
- Returns JSON responses

### **Redis Server (Port 6379)**
- Message broker for Celery
- Caches task results
- Handles async communication

### **Celery Worker**
- Processes image analysis tasks
- Runs YOLOv5 model inference
- Handles background jobs

### **YOLOv5 Service**
- Object detection model
- Identifies prohibited objects
- Returns validation results

---

## 🎯 **API Usage Examples**

### **Health Check**
```bash
curl http://127.0.0.1:8000/api/health/
```

### **Image Validation**
```bash
curl -X POST \
  http://127.0.0.1:8000/api/validate-image/ \
  -F 'image=@product_image.jpg'
```

### **Expected Validation Response**
```json
{
  "is_valid": true,
  "detected_objects": ["handbag", "shoe"],
  "errors": [],
  "confidence_scores": {
    "handbag": 0.85,
    "shoe": 0.92
  },
  "total_detections": 2,
  "message": "Image validation passed - suitable for product listing",
  "processing_time": 1.234
}
```

---

## 🚀 **Deployment Options**

### **Local Development**
- Use `python manage.py runserver`
- Perfect for testing and development

### **Production Deployment**
- Use Docker Compose
- Deploy to cloud platforms:
  - AWS ECS/Fargate
  - Google Cloud Run
  - Azure Container Instances
  - Heroku

### **GitHub Integration**
- Push to GitHub repository
- CI/CD pipeline will automatically test
- Deploy using GitHub Actions

---

## 📝 **Next Steps**

1. **Start Simple**: Use Option 1 (Django only) first
2. **Test API**: Verify health endpoint works
3. **Add Images**: Test with sample product images
4. **Scale Up**: Add Redis and Celery for full functionality
5. **Deploy**: Use Docker for production deployment
6. **Portfolio**: Add to your GitHub portfolio

---

## 🎉 **You're Ready!**

Your Product Validation System is now ready to run. Start with the simple Django setup and gradually add more components as needed.

**Quick Start Command:**
```bash
cd product_validator && python manage.py runserver
```

Then open: http://127.0.0.1:8000/api/health/
