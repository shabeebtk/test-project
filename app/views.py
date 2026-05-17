from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages

# Create your views here.

def home(request):
    return render(request, 'home.html')


def user_login(request):
    if request.method == 'POST':

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request, 
            email=email,
            password=password
        )

        if user:
            login(user)
            return redirect('dashboard')
        
        messages.error(
            request, 
            "invalid credentials"
        )

    
    return render(request, 'login.html')
