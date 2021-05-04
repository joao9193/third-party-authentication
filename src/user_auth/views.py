from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm

def signup(request):
    if request.user.is_authenticated:
        return redirect('/u')
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            email = form.cleaned_data.get('email')
            raw_password = form.cleaned_data.get('password1')
            user = authenticate(email=email, password=raw_password)
            login(request, user)
            return redirect('/admin')
        else:
            return render(request, 'login.html', {'form': form})
    else:
        form    = RegistrationForm()
        return render(request, 'login.html', {'form': form})


def auth_login(request):
    if request.user.is_authenticated:
        return redirect('/u')
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email=email, password=password)
        print(user)
        if user is not None:
            login(request, user)
            return redirect('/u')
        else:
            return redirect('/') #render(request, 'login.html')


def profile(request):
    if request.method == 'GET':
        if not request.user.is_authenticated:
            return redirect('/')
        else:
            return render(request,'profile.html')
            

def logout_view(request):
    logout(request)
    return redirect('/')