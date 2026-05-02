from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
def index(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        else:
            return render(request, 'index.html', {'error': 'Invalid Credentials'})

    return render(request, 'index.html')
def register(request):
    if request.method == "POST":
        a=request.POST.get("username")
        b=request.POST.get("password")
        User.objects.create_user(username=a,password=b)
        return redirect('index')
    return render(request, 'register.html' )
@login_required
def dashboard(request):
    return render(request, 'dashboard.html')