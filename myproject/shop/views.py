from django.shortcuts import render
from django.http import HttpResponse


def suy(request):
    return HttpResponse('<body style="background-color: hsl(345, 77%, 69%); background-image: linear-gradient(rgba(0,0,0,0.5), rgba(0,0,0,0.5)), url(\'/static/img/coa.png\'); background-repeat: no-repeat; background-size: cover; background-position: center;"><h2 style="font-family: Cursive; text-align: center; margin-top: 250px; font-size: 61px; color: white;">shop</h2>')

