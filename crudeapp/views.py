from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User

def home(request):
    if request.method == 'POST':  

        name = request.POST.get('name')   
        dob = request.POST.get('dob')
        address = request.POST.get('address')
        gender = request.POST.get('gender')
        contact = request.POST.get('contact')
        email = request.POST.get('email')

       
        User.objects.create(name=name, dob=dob, address=address, gender=gender, contact=contact, email=email)
        
    return render(request, 'home.html')


def index(request):   
    data=User.objects.all()
    return render(request, 'index.html',{'data': data})