from django.shortcuts import render

def home(request):
    return render(request, 'marketing_home.html')

def contact(request):
    return render(request, 'marketing_contact.html')
