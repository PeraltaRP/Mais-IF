from django.db import models
from .evento import Evento


class Atividades(models.Model):
    evento = models.ForeignKey(
        Evento, #Modelo referenciado.
        on_delete=models.CASCADE, #Comportamento quando o objeto referenciado é excluído pelo ORM.
        related_name='Atividadess' #Nome utilizado para acessar o relacionamento reverso.
    )
    class Tipo(models.TextChoices):
        PALESTRA = 'PALESTRA', 'Palestra'
        OFICINA = 'OFICINA', 'Oficina'
        MINICURSO = 'MINICURSO', 'Minicurso'
        MESA_REDONDA = 'MESA_REDONDA', 'Mesa Redonda'
        APRESENTACAO = 'APRESENTACAO', 'Apresentação'
        OUTRO = 'OUTRO', 'Outro'

    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    tipo = models.CharField(max_length=30, choices=Tipo.choices, default=Tipo.OFICINA)
    local = models.CharField(max_length=200)
    vagas = models.PositiveIntegerField(default=0)
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    horario_inicio = models.TimeField(null=True, blank=True)
    horario_fim = models.TimeField(null=True, blank=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    participante = models.ManyToManyField(
        'Participante',
        through='Inscricao',
        related_name='Atividadess'
    )

