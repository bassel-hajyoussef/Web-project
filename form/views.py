from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'form/home.html')

def apply(request):
    return render(request, 'form/apply.html')