from django.urls import path
from .views import ImageValidationAPIView, HealthCheckAPIView

app_name = 'checker'

urlpatterns = [
    path('validate-image/', ImageValidationAPIView.as_view(), name='validate_image'),
    path('health/', HealthCheckAPIView.as_view(), name='health_check'),
]
