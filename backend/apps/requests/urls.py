from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DocumentRequestViewSet

router = DefaultRouter()
router.register(r'', DocumentRequestViewSet, basename='request')

urlpatterns = router.urls