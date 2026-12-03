from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse('Привет, Мир!')

def home(request):
    return render(request, 'static_handler.html')