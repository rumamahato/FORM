from django.shortcuts import render, redirect
from .models import User

def home(request):
    if request.method == 'POST':

        name = request.POST.get('uname')
        contact = request.POST.get('ucontact')
        email = request.POST.get('uemail')
        subject = request.POST.get('usubject')
        message = request.POST.get('umessage')

        User.objects.create(name=name,email=email,contact=contact,subject=subject,message=message)
        return redirect('home')
    return render(request, 'home.html')


