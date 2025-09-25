from django.db import models
from django.contrib.auth.models import User

class Pessoa(models.Model):
    nome = models.CharField(max_length=100)
    idade = models.IntegerField()
    clube = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    genero_choices = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro'),
    ]
    genero = models.CharField(max_length=1, choices=genero_choices)
    pontos = models.IntegerField(default=0)

    def __str__(self):
        return self.nome

class Perfil(models.Model):
    TIPOS = (
        ('desbravador', 'Desbravador'),
        ('diretor', 'Diretor'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    tipo = models.CharField(max_length=20, choices=TIPOS)

    def __str__(self):
        return f"{self.user.username} - {self.tipo}"
    
    
    
