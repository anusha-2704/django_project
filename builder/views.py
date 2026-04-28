from django.shortcuts import render, redirect, get_object_or_404

# Create your views here

from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Resume
from .forms import ResumeForm


def home(request):
    return render(request, 'home.html')


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        user = User.objects.create_user(username=username, password=password)
        user.save()

        return redirect('login')

    return render(request, 'signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        # First try login
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        # If user exists but wrong password
        if User.objects.filter(username=username).exists():
            return render(request, 'login.html', {'error': 'Wrong password'})

        # If user not exists → create new user
        user = User.objects.create_user(username=username, password=password)
        login(request, user)
        return redirect('dashboard')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')


def dashboard(request):
    resumes = Resume.objects.filter(user=request.user)
    return render(request, 'dashboard.html', {'resumes': resumes})


def create_resume(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            return redirect('dashboard')
    else:
        form = ResumeForm()
    return render(request, 'create_resume.html', {'form': form})


def view_resume(request, pk):
    resume = get_object_or_404(Resume, pk=pk)
    return render(request, 'view_resume.html', {'resume': resume})


# ✅ EDIT VIEW
def edit_resume(request, pk):
    resume = get_object_or_404(Resume, pk=pk)

    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ResumeForm(instance=resume)

    return render(request, 'create_resume.html', {'form': form})


def delete_resume(request, pk):
    resume = get_object_or_404(Resume, pk=pk)
    resume.delete()
    return redirect('dashboard')
