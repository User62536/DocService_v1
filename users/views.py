from django.shortcuts import render

# Create your views here.

def auth(request):
    return render(request, 'users/auth.html')

def profile(request):
    return render(request, 'users/profile.html')

def organization(request):
    return render(request, 'users/organization.html')