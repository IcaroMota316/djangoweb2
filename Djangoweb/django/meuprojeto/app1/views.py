from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Pessoa
from .forms import PessoaForm
from django.shortcuts import get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import CadastroDesbravadorForm, CadastroDiretorForm
from .models import Perfil
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponseForbidden
from django.contrib.auth.decorators import login_required
from .models import Perfil

@login_required
def lista_pessoas(request):
    perfil = Perfil.objects.get(user=request.user)
    if perfil.tipo != 'diretor':
        return HttpResponseForbidden("Você não tem permissão para acessar essa página.")
    # Código para listar pessoas aqui
    pessoas = Pessoa.objects.all()
    return render(request, 'meuapp/listapessoas.html', {'pessoas': pessoas})

@login_required
def perfil(request):
    perfil = Perfil.objects.get(user=request.user)
    if perfil.tipo != 'desbravador':
        return HttpResponseForbidden("Você não tem permissão para acessar essa página.")
    # Mostrar dados do perfil do usuário
    return render(request, 'meuapp/perfil.html', {'user': request.user})

# Exibir a lista de pessoas cadastradas
def lista_pessoas(request):
    pessoas = Pessoa.objects.all()
    return render(request, 'meuapp/lista_pessoas.html', {'pessoas': pessoas})  # Corrigido

# Adicionar nova pessoa
def adicionar_pessoa(request):
    if request.method == 'POST':
        form = PessoaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_pessoas')  # Corrigido
    else:
        form = PessoaForm()
    return render(request, 'meuapp/adicionar_pessoa.html', {'form': form})  # Corrigido

# Excluir pessoa
def excluir_pessoa(request, pessoa_id):
    pessoa = Pessoa.objects.get(id=pessoa_id)
    pessoa.delete()
    return redirect('lista_pessoas')  # Corrigido

# editar pontos
def editar_pontos(request, pessoa_id):
    pessoa = get_object_or_404(Pessoa, id=pessoa_id)

    if request.method == 'POST':
        pontos = request.POST.get('pontos')
        if pontos is not None:
            pessoa.pontos = int(pontos)
            pessoa.save()
            return redirect('lista_pessoas')
    return render(request, 'meuapp/editar_pontos.html', {'pessoa': pessoa})

#editar dados das pessoas
def editar_pessoa(request, pessoa_id):
    pessoa = get_object_or_404(Pessoa, id=pessoa_id)

    if request.method == 'POST':
        form = PessoaForm(request.POST, instance=pessoa)
        if form.is_valid():
            form.save()
            return redirect('lista_pessoas')
    else:
        form = PessoaForm(instance=pessoa)

    return render(request, 'meuapp/editar_pessoa.html', {'form': form, 'pessoa': pessoa})

#Cadastro
def cadastro_desbravador(request):
    if request.method == 'POST':
        form = CadastroDesbravadorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CadastroDesbravadorForm()
    return render(request, 'meuapp/cadastro_desbravador.html', {'form': form})

def cadastro_diretor(request):
    if request.method == 'POST':
        form = CadastroDiretorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = CadastroDiretorForm()
    return render(request, 'meuapp/cadastro_diretor.html', {'form': form})

#login e logout
def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            perfil = Perfil.objects.get(user=user)
            if perfil.tipo == 'diretor':
                return redirect('lista_pessoas')  # Tela de diretores
            else:
                return redirect('perfil')  # Tela do desbravador
    else:
        form = AuthenticationForm()
    return render(request, 'meuapp/login.html', {'form': form})

@login_required
def user_logout(request):
    logout(request)
    return redirect('login')

