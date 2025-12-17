from django.contrib import admin
from .models import Rating


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ['rater', 'rated_user', 'score', 'created_at']
    list_filter = ['score', 'created_at']
    search_fields = ['rater__email', 'rated_user__email']
    readonly_fields = ['created_at', 'updated_at']
