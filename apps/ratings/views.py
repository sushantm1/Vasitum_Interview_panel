from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action

from .models import Rating
from .serializers import RatingSerializer


class RatingViewSet(viewsets.ModelViewSet):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        user = self.request.user
        return Rating.objects.filter(models.Q(rater=user) | models.Q(rated_user=user))
    
    def create(self, request, *args, **kwargs):
        request.data['rater'] = request.user.id
        return super().create(request, *args, **kwargs)
    
    @action(detail=False, methods=['get'])
    def my_ratings(self, request):
        ratings = Rating.objects.filter(rated_user=request.user)
        serializer = self.get_serializer(ratings, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def my_average_rating(self, request):
        ratings = Rating.objects.filter(rated_user=request.user)
        if ratings.exists():
            avg = sum(r.score for r in ratings) / len(ratings)
            return Response({
                'average_rating': round(avg, 2),
                'total_ratings': len(ratings)
            })
        return Response({
            'average_rating': 0,
            'total_ratings': 0
        })
