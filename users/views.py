from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages
from .forms import RegistrationForm, EmailLoginForm

def userRegister(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}!')
            login(request, form.save())
            return redirect("../../posts/")
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

# def register (request):
#     if request.method == "POST":
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             login(request, form.save())
#             return redirect("../posts/")
#     else:
#         form = UserCreationForm()
#     return render(request, 'register.html', {"form":form})

def userLogin(request):
    if request.method == 'POST':
        form = EmailLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect("../../../posts/")
    else:
        form = EmailLoginForm()
    return render(request, 'login.html', {'form': form})

# def userLogin (request):
#     if request.method == "POST":
#         form = AuthenticationForm(data=request.POST)
#         if form.is_valid():
#             login(request, form.get_user())
#             if 'next' in request.POST:
#                 return redirect(request.POST.get('next'))
#             else:
#                 return redirect("../../posts/")
#     else:
#         form = AuthenticationForm()
#     return render(request, 'login.html', {"form":form})

def userLogout (request):
    if request.method == "POST":
        logout(request)
        return redirect("../../posts/")
