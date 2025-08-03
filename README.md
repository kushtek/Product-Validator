# Product Image Validation System

An end-to-end web application that uses AI to automatically validate product images for e-commerce platforms. This project automates the slow, manual process of checking images for quality and compliance, allowing sellers to get their products online faster.

![GIF of the application in action] ## Key Features

* **AI-Powered Validation:** Uses a pre-trained **YOLOv5** model to detect prohibited objects (like people or animals) in product shots.
* **Asynchronous Processing:** Image analysis is handled in the background by **Celery** and **Redis**, so the user interface remains fast and responsive.
* **REST API Backend:** A robust API built with **Django REST Framework** to handle file uploads and serve validation results as JSON.
* **Interactive Frontend:** A clean user interface built with **React** and **TypeScript** for uploading images and clearly visualizing the results.
* **Containerized for Deployment:** The entire application is containerized with **Docker**, making it easy to deploy and scale.

## Tech Stack

* **Backend:** Python, Django, Django REST Framework, Celery, Redis
* **Machine Learning:** PyTorch, YOLOv5
* **Frontend:** React, TypeScript, Tailwind CSS
* **Infrastructure:** Docker, Docker Compose

## Architecture Overview

The project uses a decoupled, service-oriented architecture. The React frontend communicates with a Django REST API, which offloads the heavy AI processing to a Celery worker queue.

```
[React Frontend] <--- (HTTP API Request) ---> [Django Backend]
                                                  |
                                                  | (Task Queue)
                                                  V
                                             [Celery Worker with YOLOv5]
```

## Local Setup

### Prerequisites
- Python 3.8+
- Node.js 18+
- Docker & Docker Compose (for containerized setup)
- Redis

### Instructions

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/your-username/product-validator.git](https://github.com/your-username/product-validator.git)
    cd product-validator
    ```

2.  **Run the Backend:**
    ```bash
    # Navigate to the backend directory
    cd product_validator
    
    # Create and activate a virtual environment
    python -m venv venv
    source venv/bin/activate # or .\venv\Scripts\activate on Windows
    
    # Install dependencies
    pip install -r requirements.txt
    
    # Run the Django server
    python manage.py runserver
    ```
    *In a separate terminal, you'll need to start the Celery worker:*
    ```bash
    celery -A config worker --loglevel=info
    ```

3.  **Run the Frontend:**
    ```bash
    # Navigate to the frontend directory
    cd frontend
    
    # Install dependencies
    npm install
    
    # Run the development server
    npm run dev
    ```

4.  **Run with Docker (Easiest Method):**
    ```bash
    docker-compose up --build
    ```
    This will build and run the frontend, backend, and Redis services automatically.

## API Endpoint

The primary API endpoint for validation.

#### `POST /api/validate-image/`

Accepts `multipart/form-data` with an `image` file.

**Success Response (`200 OK`):**
```json
{
    "is_valid": true,
    "detected_objects": ["handbag", "shoe"],
    "errors": []
}
```

**Error Response (`200 OK`):**
```json
{
    "is_valid": false,
    "detected_objects": ["handbag", "person"],
    "errors": ["person"]
}
```