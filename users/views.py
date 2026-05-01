from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.views import View
from django.http import JsonResponse
import json
from .models import User

# --- TEMPLATE VIEWS ---

class HomeView(View):
    def get(self, request):
        return render(request, 'home.html')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')

class UserDashboardView(View):
    def get(self, request):
        # Even guests could hit this url, so redirect if not user/admin
        if not request.user.is_authenticated:
            return redirect('login')
        return render(request, 'user_dashboard.html')

class AdminDashboardView(View):
    def get(self, request):
        if not request.user.is_authenticated or request.user.role != 'admin':
            return redirect('home')
        return render(request, 'admin_dashboard.html')

class LogoutView(View):
    def get(self, request):
        logout(request)
        return redirect('home')

# --- API VIEWS ---

def api_register(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            name = data.get('name')
            email = data.get('email')
            password = data.get('password')
            
            if User.objects.filter(email=email).exists():
                return JsonResponse({'error': 'Email already exists'}, status=400)
            
            user = User.objects.create_user(
                username=email, # use email as username
                email=email,
                name=name,
                password=password,
                role='user' # Default
            )
            return JsonResponse({'message': 'Registration successful'}, status=201)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)

def api_login(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')
            
            user = authenticate(request, username=email, password=password)
            if user is not None:
                login(request, user)
                return JsonResponse({
                    'message': 'Login successful',
                    'role': user.role
                })
            else:
                return JsonResponse({'error': 'Invalid credentials'}, status=401)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'error': 'Method not allowed'}, status=405)
