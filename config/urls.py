"""
URL Configuration for Interview Panel project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.users import views as user_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', user_views.home_view, name='home'),
    path('login/', user_views.login_view, name='login'),
    path('logout/', user_views.logout_view, name='logout'),
    path('register/student/', user_views.student_register_view, name='student_register'),
    path('register/interviewer/', user_views.interviewer_register_view, name='interviewer_register'),
    path('dashboard/', user_views.dashboard_view, name='dashboard'),
    path('api/users/', include('apps.users.urls')),
    path('api/interviews/', include('apps.interviews.urls')),
    path('api/questions/', include('apps.questions.urls')),
    path('api/ratings/', include('apps.ratings.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
