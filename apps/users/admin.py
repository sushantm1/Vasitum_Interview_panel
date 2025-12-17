from django.contrib import admin
from .models import CustomUser, StudentProfile, InterviewerProfile


@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ['username', 'email', 'first_name', 'last_name', 'role', 'created_at']
    list_filter = ['role', 'created_at']
    search_fields = ['username', 'email', 'first_name', 'last_name']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'roll_number', 'department', 'cgpa']
    list_filter = ['department', 'created_at']
    search_fields = ['user__email', 'roll_number', 'department']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(InterviewerProfile)
class InterviewerProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'company_name', 'designation', 'is_verified', 'years_of_experience']
    list_filter = ['company_name', 'is_verified', 'created_at']
    search_fields = ['user__email', 'company_name', 'designation']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('User Info', {'fields': ('user',)}),
        ('Company Info', {'fields': ('company_name', 'designation', 'expertise', 'years_of_experience')}),
        ('Status', {'fields': ('is_verified',)}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
