from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>Hitman Rohit is captain of mi</h1>')

def vicecaptain(request):
    return HttpResponse('<h1>sky Surya is vicecaptain of mi</h1>')