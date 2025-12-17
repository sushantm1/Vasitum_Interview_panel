from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, StudentProfile, InterviewerProfile


class CustomUserCreationForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('email', 'first_name', 'last_name', 'role', 'password1', 'password2')


class StudentRegistrationForm(forms.Form):
    email = forms.EmailField()
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)
    roll_number = forms.CharField(max_length=50)
    department = forms.CharField(max_length=100)
    cgpa = forms.FloatField(initial=0.0)
    skills = forms.CharField(widget=forms.Textarea, required=False)
    resume = forms.FileField()


class InterviewerRegistrationForm(forms.Form):
    email = forms.EmailField()
    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    password = forms.CharField(widget=forms.PasswordInput)
    password_confirm = forms.CharField(widget=forms.PasswordInput)
    company_name = forms.CharField(max_length=200)
    designation = forms.CharField(max_length=100)
    expertise = forms.CharField(widget=forms.Textarea)
    years_of_experience = forms.IntegerField()
    phone = forms.CharField(max_length=15, required=False)
    bio = forms.CharField(widget=forms.Textarea, required=False)


class LoginForm(forms.Form):
    email = forms.EmailField()
    password = forms.CharField(widget=forms.PasswordInput)
