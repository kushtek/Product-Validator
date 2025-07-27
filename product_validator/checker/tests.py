from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from rest_framework.test import APITestCase
from rest_framework import status
import json
import os
from PIL import Image
import io


class ProductValidationAPITestCase(APITestCase):
    """Test cases for the Product Validation API endpoints"""
    
    def setUp(self):
        """Set up test client and test data"""
        self.client = Client()
        self.validate_url = reverse('validate-image')
        self.health_url = reverse('health-check')
        
    def create_test_image(self, format='JPEG', size=(100, 100)):
        """Create a test image file for testing"""
        image = Image.new('RGB', size, color='red')
        image_io = io.BytesIO()
        image.save(image_io, format=format)
        image_io.seek(0)
        return SimpleUploadedFile(
            name='test_image.jpg',
            content=image_io.getvalue(),
            content_type='image/jpeg'
        )
    
    def test_health_check_endpoint(self):
        """Test the health check endpoint"""
        response = self.client.get(self.health_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        data = response.json()
        self.assertIn('status', data)
        self.assertEqual(data['status'], 'healthy')
        self.assertIn('timestamp', data)
        self.assertIn('service', data)
        self.assertEqual(data['service'], 'Product Validation API')
    
    def test_validate_image_endpoint_exists(self):
        """Test that the validate image endpoint exists"""
        # Test with no file (should return 400)
        response = self.client.post(self.validate_url)
        self.assertIn(response.status_code, [400, 405])  # Either bad request or method not allowed
    
    def test_validate_image_with_valid_file(self):
        """Test image validation with a valid image file"""
        test_image = self.create_test_image()
        
        response = self.client.post(
            self.validate_url,
            {'image': test_image},
            format='multipart'
        )
        
        # Should return 200 or 202 (accepted for async processing)
        self.assertIn(response.status_code, [200, 202])
        
        if response.status_code == 200:
            data = response.json()
            # Check response structure
            self.assertIn('is_valid', data)
            self.assertIn('detected_objects', data)
            self.assertIsInstance(data['is_valid'], bool)
            self.assertIsInstance(data['detected_objects'], list)
    
    def test_validate_image_without_file(self):
        """Test image validation without providing a file"""
        response = self.client.post(self.validate_url)
        self.assertEqual(response.status_code, 400)
    
    def test_validate_image_with_invalid_file_type(self):
        """Test image validation with invalid file type"""
        invalid_file = SimpleUploadedFile(
            name='test.txt',
            content=b'This is not an image',
            content_type='text/plain'
        )
        
        response = self.client.post(
            self.validate_url,
            {'image': invalid_file},
            format='multipart'
        )
        
        self.assertEqual(response.status_code, 400)


class MLServiceTestCase(TestCase):
    """Test cases for ML service functionality"""
    
    def test_ml_service_import(self):
        """Test that ML service can be imported"""
        try:
            from ml_service import analyze_image
            self.assertTrue(callable(analyze_image))
        except ImportError:
            self.fail("ML service could not be imported")
    
    def test_ml_service_mock_functionality(self):
        """Test ML service mock functionality"""
        from ml_service import analyze_image
        
        # Test with mock data
        result = analyze_image("test_image.jpg")
        
        # Check return structure
        self.assertIsInstance(result, dict)
        self.assertIn('is_valid', result)
        self.assertIn('detected_objects', result)
        self.assertIn('errors', result)
        
        # Check data types
        self.assertIsInstance(result['is_valid'], bool)
        self.assertIsInstance(result['detected_objects'], list)
        self.assertIsInstance(result['errors'], list)


class SerializerTestCase(TestCase):
    """Test cases for serializers"""
    
    def test_image_validation_serializer_import(self):
        """Test that serializers can be imported"""
        try:
            from checker.serializers import ImageValidationSerializer
            self.assertTrue(ImageValidationSerializer)
        except ImportError:
            self.fail("ImageValidationSerializer could not be imported")


class ViewTestCase(TestCase):
    """Test cases for views"""
    
    def test_views_import(self):
        """Test that views can be imported"""
        try:
            from checker.views import HealthCheckView, ImageValidationView
            self.assertTrue(HealthCheckView)
            self.assertTrue(ImageValidationView)
        except ImportError:
            self.fail("Views could not be imported")


class URLConfigTestCase(TestCase):
    """Test cases for URL configuration"""
    
    def test_url_patterns_exist(self):
        """Test that URL patterns are properly configured"""
        try:
            health_url = reverse('health-check')
            validate_url = reverse('validate-image')
            self.assertTrue(health_url)
            self.assertTrue(validate_url)
        except Exception as e:
            self.fail(f"URL patterns not properly configured: {e}")


class CeleryTaskTestCase(TestCase):
    """Test cases for Celery tasks"""
    
    def test_celery_tasks_import(self):
        """Test that Celery tasks can be imported"""
        try:
            from checker.tasks import process_image_validation
            self.assertTrue(callable(process_image_validation))
        except ImportError:
            self.fail("Celery tasks could not be imported")


class IntegrationTestCase(TestCase):
    """Integration test cases"""
    
    def test_django_system_check(self):
        """Test Django system check passes"""
        from django.core.management import call_command
        from django.core.management.base import SystemCheckError
        
        try:
            call_command('check')
        except SystemCheckError as e:
            self.fail(f"Django system check failed: {e}")
    
    def test_project_structure(self):
        """Test that all required files exist"""
        import os
        
        required_files = [
            'manage.py',
            'ml_service.py',
            'requirements.txt',
            'config/settings.py',
            'config/urls.py',
            'checker/models.py',
            'checker/views.py',
            'checker/urls.py',
            'checker/serializers.py',
            'checker/tasks.py',
        ]
        
        for file_path in required_files:
            self.assertTrue(
                os.path.exists(file_path),
                f"Required file {file_path} does not exist"
            )
