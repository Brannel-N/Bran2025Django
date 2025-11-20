from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'aboutus.html')

def contact(request):
    return render(request,'contacts.html')

def ourservices(request):
    return render(request, 'ourservices.html')

def gallery(request):
    return render(request, 'gallery.html')
