from rest_framework import serializers
from .models import CustomUser, StudentProfile, InterviewerProfile


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'phone', 'bio', 'profile_picture', 'created_at']


class StudentProfileSerializer(serializers.ModelSerializer):
    user = CustomUserSerializer(read_only=True)
    
    class Meta:
        model = StudentProfile
        fields = '__all__'


class InterviewerProfileSerializer(serializers.ModelSerializer):
    user = CustomUserSerializer(read_only=True)
    
    class Meta:
        model = InterviewerProfile
        fields = '__all__'


class UserDetailSerializer(serializers.ModelSerializer):
    student_profile = StudentProfileSerializer(read_only=True)
    interviewer_profile = InterviewerProfileSerializer(read_only=True)
    
    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role', 'phone', 'bio', 'profile_picture', 'student_profile', 'interviewer_profile']
