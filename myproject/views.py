from django.shortcuts import render
from .forms import ContactForm
from blog.models import Type

def error_404 (request, exception):
    return render(request, '404.html')

def about (request):
    types = Type.objects.all()
    data = {'types':types}
    return render(request, 'about.html', data)

def contact (request):
    types = Type.objects.all()
    success_message = ''
    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            cleaned_data = form.cleaned_data

            reason = cleaned_data['contactReason']
            name = cleaned_data['contactName']
            email = cleaned_data['contactEmail']
            msg = cleaned_data['contactMessage']

            print(f'Received: {reason}, {name}, {email}, {msg}')

            form = ContactForm()
            success_message = 'Yours message was sent successfully.'

        else:
            print(f'form data is invalid')
    else:
        form = ContactForm()
    
    data = {'form': form, 'success_message': success_message, 'types':types}
    return render(request, 'contact.html', data)