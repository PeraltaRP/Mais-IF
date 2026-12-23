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

class Atividade(models.Model):
    evento = models.ForeignKey(
        Evento, #Modelo referenciado.
        on_delete=models.CASCADE, #Comportamento quando o objeto referenciado é excluído pelo ORM.
        related_name='atividades' #Nome utilizado para acessar o relacionamento reverso.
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

    participantes = models.ManyToManyField(
        'Participantes',
        through='Inscricao',
        related_name='atividades'
    )


class Participantes(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    matricula = models.CharField(max_length=20, unique=True, blank=True, null=True)
    cpf = models.CharField(max_length=14, unique=True)
    instituição = models.CharField(max_length=100, blank=True, null=True)
    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

class Inscricao(models.Model):
    class Status(models.TextChoices):
        CONFIRMADA = 'CONFIRMADA', 'Confirmada'
        CANCELADA = 'CANCELADA', 'Cancelada'
    Participante = models.ForeignKey(
        Participantes,
        on_delete=models.PROTECT,
        related_name='inscricoes'
    )

    Atividade = models.ForeignKey(
        Atividade,
        on_delete=models.PROTECT,
        related_name='inscricoes'
    )

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.CONFIRMADA)
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['Participante', 'Atividade'], name='inscricao_unica_por_atividade')
        ]

    def __str__(self):
        return f"{self.Participante.nome} - {self.Atividade.nome}"
    
    def __str__(self):
        return self.nome