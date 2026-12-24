from django.db import models
class Evento(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    local = models.CharField(max_length=200)
    vagas = models.PositiveIntegerField(default=100)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    horario_inicio = models.TimeField(null=True, blank=True)   
    horario_fim = models.TimeField(null=True, blank=True)

    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nome