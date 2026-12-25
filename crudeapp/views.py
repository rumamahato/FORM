from django.shortcuts import render, redirect
from .models import User

def home(request):
    if request.method == 'POST':
        name = request.POST.get('uname')
        contact = request.POST.get('ucontact')
        subject = request.POST.get('usubject')
        message = request.POST.get('umessage')

        User.objects.create(name=name, contact=contact, subject=subject, message=message)
        return redirect('home')

    all_questions = User.objects.all().order_by('-created_at')
    return render(request, 'home.html', {'all_questions': all_questions})
