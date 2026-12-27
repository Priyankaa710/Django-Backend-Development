from django.shortcuts import render

def home(request):
    return render(request, 'tasks/home.html')
def dashboard(request):
    return render(request, 'tasks/dashboard.html')