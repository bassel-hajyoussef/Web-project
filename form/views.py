from django.shortcuts import render

from form.forms import StudentForm


# Create your views here.

def home(request):
    return render(request, 'form/home.html')

def apply(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            pass
    return render(request, 'form/apply.html')