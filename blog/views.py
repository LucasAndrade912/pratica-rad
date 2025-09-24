from django.shortcuts import render
from django.http import JsonResponse, HttpResponse

# Create your views here.
def index(request):
    return HttpResponse("Bem-vindo ao meu blog!")

def eco(request, texto):
    return HttpResponse(f"Você digitou: {texto}")

def info(request):
    return JsonResponse({
        "disciplina": "RAD",
        "framework": "Django",
        "semestre": "2025.2"
    })
