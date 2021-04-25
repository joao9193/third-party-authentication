from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegistrationForm

def signup(request):
    if request.user.is_authenticated:
        return redirect('/admin')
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
            return render(request, 'login.html', {'form': form, 'lform': AuthenticationForm()})
    else:
        form    = RegistrationForm()
        lform   = AuthenticationForm()
        return render(request, 'login.html', {'form': form, 'lform': lform})


def auth_login(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        # form = AuthenticationForm(request.POST)
        email = request.POST['email']
        password = request.POST['password']
        user = authenticate(request, email=email, password=password)
        print(user)
        if user is not None:
            login(request, user)
            return redirect('/admin')
        else:
            return redirect('/') #render(request, 'login.html')