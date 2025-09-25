from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = 'contas'

urlpatterns = [
    # Login
    path('login/', auth_views.LoginView.as_view(), name='login'),
    
    # Logout  
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Registro
    path('registro/', views.registro, name='registro'),
]