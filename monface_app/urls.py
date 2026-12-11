from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profil/', views.profil, name='profil'),
    path('login/', views.login_view, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path('home/', views.welcome_view, name='welcome'),
]