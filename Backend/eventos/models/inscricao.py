from django.db import models
from .participantes import Participante
from .atividades import Atividades


class Inscricao(models.Model):
    class Status(models.TextChoices):
        CONFIRMADA = 'CONFIRMADA', 'Confirmada'
        CANCELADA = 'CANCELADA', 'Cancelada'
    Participante = models.ForeignKey(
        Participante,
        on_delete=models.PROTECT,
        related_name='inscricoes'
    )

    Atividades = models.ForeignKey(
        Atividades,
        on_delete=models.PROTECT,
        related_name='inscricoes'
    )

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.CONFIRMADA)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['Participante', 'Atividades'], name='inscricao_unica_por_Atividades')
        ]

    def __str__(self):
        return f"{self.Participante.nome} - {self.Atividades.nome}"
