from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponse
from django.contrib import messages
from datetime import datetime
from .models import Autor, Editora, Livro, Publica
from .forms import AutorForm, EditoraForm, LivroForm, PublicaForm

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


# ===== AUTOR VIEWS =====
def autor_list(request):
    autores = Autor.objects.all()
    return render(request, 'blog/autor_list.html', {'autores': autores})


def autor_create(request):
    if request.method == 'POST':
        form = AutorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Autor criado com sucesso!')
            return redirect('autor_list')
    else:
        form = AutorForm()
    return render(request, 'blog/autor_form.html', {'form': form, 'action': 'Criar'})


def autor_update(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        form = AutorForm(request.POST, instance=autor)
        if form.is_valid():
            form.save()
            messages.success(request, 'Autor atualizado com sucesso!')
            return redirect('autor_list')
    else:
        form = AutorForm(instance=autor)
    return render(request, 'blog/autor_form.html', {'form': form, 'action': 'Editar'})


def autor_delete(request, pk):
    autor = get_object_or_404(Autor, pk=pk)
    if request.method == 'POST':
        autor.delete()
        messages.success(request, 'Autor excluído com sucesso!')
        return redirect('autor_list')
    return render(request, 'blog/autor_confirm_delete.html', {'autor': autor})


# ===== EDITORA VIEWS =====
def editora_list(request):
    editoras = Editora.objects.all()
    return render(request, 'blog/editora_list.html', {'editoras': editoras})


def editora_create(request):
    if request.method == 'POST':
        form = EditoraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Editora criada com sucesso!')
            return redirect('editora_list')
    else:
        form = EditoraForm()
    return render(request, 'blog/editora_form.html', {'form': form, 'action': 'Criar'})


def editora_update(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        form = EditoraForm(request.POST, instance=editora)
        if form.is_valid():
            form.save()
            messages.success(request, 'Editora atualizada com sucesso!')
            return redirect('editora_list')
    else:
        form = EditoraForm(instance=editora)
    return render(request, 'blog/editora_form.html', {'form': form, 'action': 'Editar'})


def editora_delete(request, pk):
    editora = get_object_or_404(Editora, pk=pk)
    if request.method == 'POST':
        editora.delete()
        messages.success(request, 'Editora excluída com sucesso!')
        return redirect('editora_list')
    return render(request, 'blog/editora_confirm_delete.html', {'editora': editora})


# ===== LIVRO VIEWS =====
def livro_list(request):
    livros = Livro.objects.all().select_related('editora')
    return render(request, 'blog/livro_list.html', {'livros': livros})


def livro_create(request):
    if request.method == 'POST':
        form = LivroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livro criado com sucesso!')
            return redirect('livro_list')
    else:
        form = LivroForm()
    return render(request, 'blog/livro_form.html', {'form': form, 'action': 'Criar'})


def livro_update(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        form = LivroForm(request.POST, instance=livro)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livro atualizado com sucesso!')
            return redirect('livro_list')
    else:
        form = LivroForm(instance=livro)
    return render(request, 'blog/livro_form.html', {'form': form, 'action': 'Editar'})


def livro_delete(request, pk):
    livro = get_object_or_404(Livro, pk=pk)
    if request.method == 'POST':
        livro.delete()
        messages.success(request, 'Livro excluído com sucesso!')
        return redirect('livro_list')
    return render(request, 'blog/livro_confirm_delete.html', {'livro': livro})


# ===== PUBLICA VIEWS =====
def publica_list(request):
    publicacoes = Publica.objects.all().select_related('livro', 'autor')
    return render(request, 'blog/publica_list.html', {'publicacoes': publicacoes})


def publica_create(request):
    if request.method == 'POST':
        form = PublicaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Publicação criada com sucesso!')
            return redirect('publica_list')
    else:
        form = PublicaForm()
    return render(request, 'blog/publica_form.html', {'form': form, 'action': 'Criar'})


def publica_update(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        form = PublicaForm(request.POST, instance=publica)
        if form.is_valid():
            form.save()
            messages.success(request, 'Publicação atualizada com sucesso!')
            return redirect('publica_list')
    else:
        form = PublicaForm(instance=publica)
    return render(request, 'blog/publica_form.html', {'form': form, 'action': 'Editar'})


def publica_delete(request, pk):
    publica = get_object_or_404(Publica, pk=pk)
    if request.method == 'POST':
        publica.delete()
        messages.success(request, 'Publicação excluída com sucesso!')
        return redirect('publica_list')
    return render(request, 'blog/publica_confirm_delete.html', {'publica': publica})
