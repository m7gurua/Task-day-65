from django.shortcuts import render

def about_view(request):
    return render(request, 'about.html')
def contact_view(request):
    return render(request, 'contact.html')
def base_view(request):
    return render(request, 'base.html')
def home_view(request):
    return render(request, 'home.html')

