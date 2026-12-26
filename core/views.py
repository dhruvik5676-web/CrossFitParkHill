
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ContactMessage


def home(request):
    return render(request, 'home.html')


def about(request):
    return render(request, 'about.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not all([name, email, subject, message]):
            messages.error(request, 'Please fill in all fields.')
            return render(request, 'contact.html')

        if len(name) > 100 or len(subject) > 200:
            messages.error(request, 'Name or subject is too long.')
            return render(request, 'contact.html')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        messages.success(
            request,
            'Your message has been sent successfully!'
        )
        return redirect('contact')

    return render(request, 'contact.html')
