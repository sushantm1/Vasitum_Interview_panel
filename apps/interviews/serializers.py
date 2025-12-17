from rest_framework import serializers
from .models import Interview, InterviewFeedback


class InterviewFeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterviewFeedback
        fields = '__all__'


class InterviewSerializer(serializers.ModelSerializer):
    feedback = InterviewFeedbackSerializer(read_only=True)
    student_name = serializers.CharField(source='student.user.get_full_name', read_only=True)
    interviewer_name = serializers.CharField(source='interviewer.user.get_full_name', read_only=True)
    
    class Meta:
        model = Interview
        fields = [
            'id', 'student', 'student_name', 'interviewer', 'interviewer_name', 'title',
            'description', 'scheduled_at', 'duration_minutes', 'status', 'location',
            'meeting_link', 'notes', 'feedback', 'created_at', 'updated_at'
        ]
