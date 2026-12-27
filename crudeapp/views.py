from django.shortcuts import render, redirect
from .models import User

def home(request):

    if request.method == 'POST':

        name = request.POST.get('uname')
        contact = request.POST.get('ucontact')
        email = request.POST.get('uemail')
        subject = request.POST.get('usubject')
        message = request.POST.get('umessage')
        question = request.POST.get('uquestion')

        User.objects.create(
            name=name,
            contact=contact,
            email=email,
            subject=subject,
            message=message,
            question=question
        )

        return redirect('home')

    answers = User.objects.filter(
        is_published=True
    ).exclude(
        answer__isnull=True
    ).exclude(
        answer__exact=''
    ).order_by('-id')

    return render(request, 'home.html', {
        'answers': answers
    })