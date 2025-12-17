from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'users', views.CustomUserViewSet, basename='user')
router.register(r'student-profiles', views.StudentProfileViewSet, basename='student-profile')
router.register(r'interviewer-profiles', views.InterviewerProfileViewSet, basename='interviewer-profile')

urlpatterns = [
    path('', include(router.urls)),
]
