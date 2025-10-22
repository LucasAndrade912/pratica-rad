from django import forms
from .models import Autor, Editora, Livro, Publica


class AutorForm(forms.ModelForm):
    class Meta:
        model = Autor
        fields = ['nome']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome do autor'})
        }
        labels = {
            'nome': 'Nome do Autor'
        }


class EditoraForm(forms.ModelForm):
    class Meta:
        model = Editora
        fields = ['nome']
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nome da editora'})
        }
        labels = {
            'nome': 'Nome da Editora'
        }


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = ['isbn', 'titulo', 'publicacao', 'preco', 'estoque', 'editora']
        widgets = {
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN (13 dígitos)', 'maxlength': '13'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título do livro'}),
            'publicacao': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'preco': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': 'Preço'}),
            'estoque': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Quantidade em estoque'}),
            'editora': forms.Select(attrs={'class': 'form-control'})
        }
        labels = {
            'isbn': 'ISBN',
            'titulo': 'Título',
            'publicacao': 'Data de Publicação',
            'preco': 'Preço',
            'estoque': 'Estoque',
            'editora': 'Editora'
        }
    
    def clean_isbn(self):
        isbn = self.cleaned_data.get('isbn')
        
        if isbn:
            # Remove espaços e hífens que o usuário pode ter digitado
            isbn_limpo = isbn.replace(' ', '').replace('-', '')
            
            # Verifica se contém apenas dígitos
            if not isbn_limpo.isdigit():
                raise forms.ValidationError('O ISBN deve conter apenas números.')
            
            # Verifica se tem exatamente 13 dígitos
            if len(isbn_limpo) != 13:
                raise forms.ValidationError('O ISBN deve ter exatamente 13 dígitos.')
            
            return isbn_limpo
        
        return isbn


class PublicaForm(forms.ModelForm):
    class Meta:
        model = Publica
        fields = ['livro', 'autor']
        widgets = {
            'livro': forms.Select(attrs={'class': 'form-control'}),
            'autor': forms.Select(attrs={'class': 'form-control'})
        }
        labels = {
            'livro': 'Livro',
            'autor': 'Autor'
        }
