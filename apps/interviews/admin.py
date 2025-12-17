from django.contrib import admin
from .models import Interview, InterviewFeedback


@admin.register(Interview)
class InterviewAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_student', 'get_interviewer', 'title', 'scheduled_at', 'status']
    list_filter = ['status', 'scheduled_at', 'created_at']
    search_fields = ['title', 'student__user__email', 'interviewer__user__email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Interview Details', {'fields': ('student', 'interviewer', 'title', 'description')}),
        ('Schedule', {'fields': ('scheduled_at', 'duration_minutes', 'location', 'meeting_link')}),
        ('Status', {'fields': ('status', 'notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
    
    def get_student(self, obj):
        return obj.student.user.get_full_name()
    get_student.short_description = 'Student'
    
    def get_interviewer(self, obj):
        return obj.interviewer.user.get_full_name()
    get_interviewer.short_description = 'Interviewer'


@admin.register(InterviewFeedback)
class InterviewFeedbackAdmin(admin.ModelAdmin):
    list_display = ['interview', 'overall_rating', 'would_hire', 'created_at']
    list_filter = ['overall_rating', 'would_hire', 'created_at']
    search_fields = ['interview__title', 'interview__student__user__email']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Interview', {'fields': ('interview',)}),
        ('Ratings', {
            'fields': (
                'communication_skills', 'technical_knowledge', 'problem_solving',
                'enthusiasm', 'overall_rating'
            )
        }),
        ('Feedback', {'fields': ('strengths', 'areas_for_improvement', 'comments', 'would_hire')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
