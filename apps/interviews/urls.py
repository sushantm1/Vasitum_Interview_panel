from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'', views.InterviewViewSet, basename='interview')
router.register(r'feedback', views.InterviewFeedbackViewSet, basename='feedback')

urlpatterns = [
    path('', include(router.urls)),
]
