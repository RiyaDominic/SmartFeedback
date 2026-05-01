from django.urls import path
from .views import api_login, api_register

urlpatterns = [
    path('register/', api_register, name='api_register'),
    path('login/', api_login, name='api_login'),
]
