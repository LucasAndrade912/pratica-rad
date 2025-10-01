from django.shortcuts import render
from django.http import JsonResponse, HttpResponse
from datetime import datetime

def home(request):
    return render(request, "blog/home.html")

def about(request):
    return render(request, "blog/about.html")

def contato(request, telefone):
    context = {
        "telefone": telefone
    }

    return render(request, "blog/contato.html", context)

def info(request):
    context = {
        "nome": "Lucas Andrade",
        "numero": 20 * 2,
        "data": datetime.today(),
        "is_logged_in": True,
        "idade": 9,
        "role": "user",
        "produtos": [{"nome": "Monitor", "preco": 4000}, {"nome": "Notebook", "preco": 8000}]
    }

    return render(request, "blog/info.html", context)
