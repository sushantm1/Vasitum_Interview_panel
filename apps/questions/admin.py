from django.contrib import admin
from .models import Question, Answer


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['id', 'interview', 'order', 'category', 'difficulty']
    list_filter = ['category', 'difficulty', 'created_at']
    search_fields = ['text', 'interview__title']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Interview', {'fields': ('interview',)}),
        ('Question Details', {'fields': ('text', 'category', 'difficulty', 'order')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ['id', 'question', 'rating']
    list_filter = ['rating', 'created_at']
    search_fields = ['text', 'question__text']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Question', {'fields': ('question',)}),
        ('Answer', {'fields': ('text', 'rating', 'notes')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )
