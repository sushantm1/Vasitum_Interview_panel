from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.urls import reverse_lazy
from django.views import View
from django.http import JsonResponse
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated

from .models import CustomUser, StudentProfile, InterviewerProfile
from .forms import StudentRegistrationForm, InterviewerRegistrationForm, LoginForm
from .serializers import CustomUserSerializer, StudentProfileSerializer, InterviewerProfileSerializer, UserDetailSerializer


# API Views
class CustomUserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserDetailSerializer
    permission_classes = [IsAuthenticated]
    
    @action(detail=False, methods=['get'], permission_classes=[IsAuthenticated])
    def me(self, request):
        serializer = self.get_serializer(request.user)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def interviewers(self, request):
        interviewers = CustomUser.objects.filter(role='interviewer', interviewer_profile__is_verified=True)
        serializer = self.get_serializer(interviewers, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def students(self, request):
        students = CustomUser.objects.filter(role='student')
        serializer = self.get_serializer(students, many=True)
        return Response(serializer.data)


class StudentProfileViewSet(viewsets.ModelViewSet):
    queryset = StudentProfile.objects.all()
    serializer_class = StudentProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return StudentProfile.objects.filter(user=self.request.user)


class InterviewerProfileViewSet(viewsets.ModelViewSet):
    queryset = InterviewerProfile.objects.all()
    serializer_class = InterviewerProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return InterviewerProfile.objects.filter(user=self.request.user)


# Template Views
def home_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


def student_register_view(request):
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST, request.FILES)
        if form.is_valid():
            if form.cleaned_data['password'] != form.cleaned_data['password_confirm']:
                form.add_error(None, 'Passwords do not match')
            else:
                try:
                    user = CustomUser.objects.create_user(
                        username=form.cleaned_data['email'],
                        email=form.cleaned_data['email'],
                        first_name=form.cleaned_data['first_name'],
                        last_name=form.cleaned_data['last_name'],
                        password=form.cleaned_data['password'],
                        role='student'
                    )
                    StudentProfile.objects.create(
                        user=user,
                        roll_number=form.cleaned_data['roll_number'],
                        department=form.cleaned_data['department'],
                        cgpa=form.cleaned_data['cgpa'],
                        skills=form.cleaned_data['skills'],
                        resume=form.cleaned_data['resume']
                    )
                    login(request, user)
                    return redirect('dashboard')
                except Exception as e:
                    form.add_error(None, str(e))
    else:
        form = StudentRegistrationForm()
    return render(request, 'auth/student_register.html', {'form': form})


def interviewer_register_view(request):
    if request.method == 'POST':
        form = InterviewerRegistrationForm(request.POST)
        if form.is_valid():
            if form.cleaned_data['password'] != form.cleaned_data['password_confirm']:
                form.add_error(None, 'Passwords do not match')
            else:
                try:
                    user = CustomUser.objects.create_user(
                        username=form.cleaned_data['email'],
                        email=form.cleaned_data['email'],
                        first_name=form.cleaned_data['first_name'],
                        last_name=form.cleaned_data['last_name'],
                        password=form.cleaned_data['password'],
                        role='interviewer',
                        phone=form.cleaned_data.get('phone', ''),
                        bio=form.cleaned_data.get('bio', '')
                    )
                    InterviewerProfile.objects.create(
                        user=user,
                        company_name=form.cleaned_data['company_name'],
                        designation=form.cleaned_data['designation'],
                        expertise=form.cleaned_data['expertise'],
                        years_of_experience=form.cleaned_data['years_of_experience']
                    )
                    login(request, user)
                    return redirect('dashboard')
                except Exception as e:
                    form.add_error(None, str(e))
    else:
        form = InterviewerRegistrationForm()
    return render(request, 'auth/interviewer_register.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                form.add_error(None, 'Invalid email or password')
    else:
        form = LoginForm()
    return render(request, 'auth/login.html', {'form': form})


@login_required(login_url='login')
def dashboard_view(request):
    context = {}
    if request.user.role == 'student':
        context['profile'] = StudentProfile.objects.get(user=request.user)
    elif request.user.role == 'interviewer':
        context['profile'] = InterviewerProfile.objects.get(user=request.user)
    return render(request, 'dashboard.html', context)


def logout_view(request):
    logout(request)
    return redirect('home')
