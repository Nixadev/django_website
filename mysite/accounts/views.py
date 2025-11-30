from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
import os

def signup_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect("login")

    return render(request, "accounts/signup.html")

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            return redirect("dashboard")
        else:
            return render(request, "accounts/login.html", {"error": "Invalid credentials"})

    return render(request, "accounts/login.html")

def logout_view(request):
    logout(request)
    return redirect("login")

def dashboard(request):
    if not request.user.is_authenticated:
        return redirect("login")

    filepath = f"user_data/{request.user.username}.txt"

    # Read the file if it exists
    user_text = ""
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            user_text = f.read()

    if request.method == "POST":
        new_text = request.POST["content"]
        with open(filepath, "w") as f:
            f.write(new_text)
        user_text = new_text

    return render(request, "accounts/dashboard.html", {"content": user_text})
