from rest_framework import serializers
from ..models import Evento

class EventoSerializer(serializers.ModelSerializer): #A classe ModelSerializer permite gerar automaticamente os campos do serializer a partir de um modelo Django.
    class Meta: #A classe interna Meta fornece informações de configuração ao framework. Nesse caso, informa qual modelo será utilizado.
        model = Evento
        fields = [
            'id',
            'nome',
            'descricao',
            'local',
            'vagas',
            'data_inicio',
            'data_fim',
            'horario_inicio',
            'horario_fim',
            'ativo',
            'criado_em',
            'atualizado_em',
        ]

        read_only_fields = [ # podem ser consultados pela API, mas não podem ser alterados. Isso é útil para campos que são gerenciados automaticamente pelo Django, como campos de data de criação e atualização.
            'id',
            'criado_em',
            'atualizado_em',
        ]

    def validate(self, dados):
        data_inicio = dados.get(
            'data_inicio',getattr(self.instance, 'data_inicio', None)
        )
        data_fim = dados.get(
            'data_fim', getattr(self.instance, 'data_fim', None)
        )
        if data_inicio and data_fim:
            if data_fim < data_inicio:
                raise serializers.ValidationError({
                    'data_fim':'A data final não pode ser anterior à inicial.'
                })
        return dados

   
    def validate_nome(self, dados):
        if len(dados) < 5 and dados.strip() != '':
            raise serializers.ValidationError({
                'nome': 'O nome do evento deve ter pelo menos 5 caracteres.'
            })
        return dados