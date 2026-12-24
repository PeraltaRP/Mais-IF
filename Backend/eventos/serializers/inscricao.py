from rest_framework import serializers
from ..models import Inscricao

class InscricaoSerializer(
    serializers.ModelSerializer
):

    participante_nome = serializers.CharField(
        source='participante.nome',
        read_only=True
    )

    Atividades_nome = serializers.CharField(
        source='Atividades.nome',
        read_only=True
    )

    class Meta:

        model = Inscricao

        fields = [
            'id',
            'participante',
            'participante_nome',
            'Atividades',
            'Atividades_nome',
            'status',
            'criado_em',
            'atualizado_em'
        ]

        read_only_fields = [
            'status',
            'criado_em',
            'atualizado_em'
        ]

        validators = [] #O validators = [] desabilita os validadores automáticos de nível de objeto gerados pelo ModelSerializer. Neste caso, precisamos permitir que uma inscrição cancelada chegue ao serviço para ser reativada.