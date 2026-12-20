from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path(
        'login/',
        auth_views.LoginView.as_view(template_name='core/login.html', redirect_authenticated_user=True),
        name='login',
    ),
    path(
        'logout/',
        auth_views.LogoutView.as_view(next_page='core:home'),
        name='logout',
    ),
    path('upload-photo/', views.upload_photo, name='upload_photo'),
    path('vote/', views.vote, name='vote'),
]
