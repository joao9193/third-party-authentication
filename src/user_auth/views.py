from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from .forms import RegistrationForm
from PIL import Image
import os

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
            return redirect('/u')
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
            print(request.user.display)
            return render(request,'profile.html')
            

def profilePic(request):
    if request.method == 'POST':
        image = request.FILES['display']
        request.user.display = image
        request.user.save()
        def crop_center(pil_img):
            img_width, img_height = pil_img.size
            crop_height = crop_width = min([img_height, img_height])
            return pil_img.crop(((img_width - crop_width) // 2,
                                (img_height - crop_height) // 2,
                                (img_width + crop_width) // 2,
                                (img_height + crop_height) // 2))
        with Image.open(request.user.display.path) as im:
            size = 300,300
            im.resize(size)
            im = crop_center(im)
            im.save(request.user.display.path)
        request.user.display = image
        return redirect('/u')
    else:
        return redirect('/u')

def delDp(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            os.remove(request.user.display.path)
            request.user.display = None
            request.user.save()
            return redirect('/u')
        else:
            return redirect('/')


def logout_view(request):
    logout(request)
    return redirect('/')