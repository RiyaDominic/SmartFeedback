from django.contrib import admin
from django.urls import path, include

from users.views import HomeView, LoginView, RegisterView, LogoutView, UserDashboardView, AdminDashboardView

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Frontend Template Routes
    path('', HomeView.as_view(), name='home'),
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', UserDashboardView.as_view(), name='user_dashboard'),
    path('admin-dashboard/', AdminDashboardView.as_view(), name='admin_dashboard'),
    
    # API Routes
    path('api/users/', include('users.urls')),
    path('api/feedback/', include('feedback.urls')),
    path('api/summary/', include('analysis.urls')),
]
