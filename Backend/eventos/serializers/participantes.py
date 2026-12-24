from rest_framework import serializers
from ..models import Participante

class ParticipanteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Participante
        fields = [
            'id',
            'nome',
            'email',
            'matricula',
            'cpf',
            'instituição',
            'ativo',
            'criado_em',
            'atualizado_em'
        ]
        read_only_fields = [
            'id',
            'criado_em',
            'atualizado_em'
        ]

