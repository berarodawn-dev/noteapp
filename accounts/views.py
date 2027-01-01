from django.shortcuts import render, redirect
from django.http import HttpResponseNotAllowed, HttpRequest, HttpResponse, HttpResponseForbidden
from django.contrib.auth import authenticate, login, logout
from .forms import LoginForm, RegisterUserForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Note


# Create your views here.

def login_user(request : HttpRequest) -> HttpResponse:
    
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            password = form.cleaned_data['password']
            email = form.cleaned_data['email']

            user = authenticate(request, password=password, username=email)

            if user is not None:
                login(request, user)
                messages.success(request, "Welcome back")
                return redirect('home')
            
            messages.error(request, "Incorrect Credentials, check nick name of password again...")
            return redirect('login_user')

    form = LoginForm()
    return render(request, 'accounts/login_user.html', {'form' : form })

@login_required
def home(request : HttpRequest) -> HttpResponse:

    if request.method == 'GET':
        notes : list = Note.objects.filter(user=request.user) 
        context = {
            'notes' : notes
        }
        return render(request, 'accounts/home.html', context)
    
    else:
        return HttpResponseNotAllowed(['GET'])

def register_user(request : HttpRequest) -> HttpResponse:

    if request.method == 'POST':
        form = RegisterUserForm(request.POST)

        if form.is_valid():
            user = form.save()   
            if user is not None :     
                login(request, user)
                return redirect('login_user')
        
        messages.error(request, 'invalid credentials, try again')
        return render(request, 'accounts/register_user.html', {'form' : form})
        
        

    form = RegisterUserForm()
    return render(request, 'accounts/register_user.html', {'form' : form})

@login_required
def logout_user(request : HttpRequest) -> HttpResponse:
    if request.method == 'GET':
        logout(request)
        return redirect('login_user')

    else:
        return HttpResponseNotAllowed(['GET'])

@login_required
def delete_note(request : HttpRequest, note_pk) -> HttpResponse:
    if request.method == "POST":
        note = Note.objects.filter(user=request.user, pk=note_pk)
        if note is not None:
            note.delete()
    else:
        return HttpResponseNotAllowed(['POST'])