from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def captain(request):
    return HttpResponse('<h1>Ms Dhoni is captain of csk</h1>' \
    '<h2>img</h2>')

def vicecaptain(request):
    return HttpResponse('<h1>Raina is vicecaptain of csk</h1>')