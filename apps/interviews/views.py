from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404

from .models import Interview, InterviewFeedback
from .serializers import InterviewSerializer, InterviewFeedbackSerializer


class InterviewViewSet(viewsets.ModelViewSet):
    queryset = Interview.objects.all()
    serializer_class = InterviewSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'student':
            return Interview.objects.filter(student__user=user)
        elif user.role == 'interviewer':
            return Interview.objects.filter(interviewer__user=user)
        return Interview.objects.none()
    
    def create(self, request, *args, **kwargs):
        # Only students can create interviews
        if request.user.role != 'student':
            return Response(
                {'detail': 'Only students can schedule interviews'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)
    
    @action(detail=True, methods=['post'])
    def add_feedback(self, request, pk=None):
        interview = self.get_object()
        
        # Only interviewer can add feedback
        if request.user.role != 'interviewer' or interview.interviewer.user != request.user:
            return Response(
                {'detail': 'Only the assigned interviewer can add feedback'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Check if feedback already exists
        if hasattr(interview, 'feedback'):
            return Response(
                {'detail': 'Feedback already exists for this interview'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        serializer = InterviewFeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(interview=interview)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['patch'])
    def update_status(self, request, pk=None):
        interview = self.get_object()
        new_status = request.data.get('status')
        
        if new_status not in dict(Interview.STATUS_CHOICES):
            return Response(
                {'detail': f'Invalid status. Must be one of: {list(dict(Interview.STATUS_CHOICES).keys())}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        interview.status = new_status
        interview.save()
        serializer = self.get_serializer(interview)
        return Response(serializer.data)


class InterviewFeedbackViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InterviewFeedback.objects.all()
    serializer_class = InterviewFeedbackSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        if user.role == 'student':
            return InterviewFeedback.objects.filter(interview__student__user=user)
        elif user.role == 'interviewer':
            return InterviewFeedback.objects.filter(interview__interviewer__user=user)
        return InterviewFeedback.objects.none()
