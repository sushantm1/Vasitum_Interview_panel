from rest_framework import serializers
from .models import Rating


class RatingSerializer(serializers.ModelSerializer):
    rater_name = serializers.CharField(source='rater.get_full_name', read_only=True)
    rated_user_name = serializers.CharField(source='rated_user.get_full_name', read_only=True)
    
    class Meta:
        model = Rating
        fields = ['id', 'rater', 'rater_name', 'rated_user', 'rated_user_name', 'score', 'comment', 'created_at']
