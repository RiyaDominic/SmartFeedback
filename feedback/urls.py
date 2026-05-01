from django.urls import path
from .views import feedback_list, user_feedback_list, feedback_detail

urlpatterns = [
    path('', feedback_list, name='feedback_list'),
    path('user/', user_feedback_list, name='user_feedback_list'),
    path('<int:pk>/', feedback_detail, name='feedback_detail'),
]
