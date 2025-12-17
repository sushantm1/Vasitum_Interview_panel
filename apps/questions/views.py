from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from .models import Question, Answer
from .serializers import QuestionSerializer, AnswerSerializer


class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        interview_id = self.request.query_params.get('interview', None)
        if interview_id:
            return Question.objects.filter(interview_id=interview_id)
        return Question.objects.all()
    
    def create(self, request, *args, **kwargs):
        # Only interviewers can add questions
        if request.user.role != 'interviewer':
            return Response(
                {'detail': 'Only interviewers can create questions'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)


class AnswerViewSet(viewsets.ModelViewSet):
    queryset = Answer.objects.all()
    serializer_class = AnswerSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        question_id = self.request.query_params.get('question', None)
        if question_id:
            return Answer.objects.filter(question_id=question_id)
        return Answer.objects.all()
    
    def create(self, request, *args, **kwargs):
        # Only students can provide answers
        if request.user.role != 'student':
            return Response(
                {'detail': 'Only students can provide answers'},
                status=status.HTTP_403_FORBIDDEN
            )
        return super().create(request, *args, **kwargs)
