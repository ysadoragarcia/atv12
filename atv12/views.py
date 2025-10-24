from django.shortcuts import render
from django.http import HttpResponse

def produto(request, nome):
    return HttpResponse(f"Você escolheu o produto: {nome}.")

# Create your views here.
