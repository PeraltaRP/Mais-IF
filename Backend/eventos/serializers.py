from rest_framework import serializers
from .models import Evento, Atividade, Participante, Inscricao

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

class AtividadeSerializer(serializers.ModelSerializer): 


    evento_nome = serializers.CharField(source='evento.nome', read_only=True)
    class Meta:
        model = Atividade
        fields = [
            'id',
            'evento_nome',
            'evento',
            'nome',
            'descricao',
            'tipo',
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
        read_only_fields = [
            'id',
            'criado_em',
            'atualizado_em',
        ]
    vagas_ocupadas = serializers.integerField(read_only=True)
    vagas_disponiveis = serializers.integerField(read_only=True)

    
    def validate_horario(self, dados):
        horario_inicio_evento = getattr(self.instance.evento, 'horario_inicio', None) if self.instance else None
        horario_fim_evento = getattr(self.instance.evento, 'horario_fim', None) if self.instance else None

        horario_inicio = dados.get('horario_inicio', getattr(self.instance, 'horario_inicio'))
        horario_fim = dados.get('horario_fim', getattr(self.instance, 'horario_fim'))
       
        if horario_inicio and horario_fim:
            if horario_fim < horario_inicio:
                raise serializers.ValidationError({
                    'horario_fim': 'O horário final não pode ser anterior ao inicial.'
                })
            if horario_inicio and not horario_fim:
                raise serializers.ValidationError({
                    'horario_fim': 'O horário final deve ser informado se o horário inicial for informado.'
                })
            if horario_inicio and not horario_fim:
                raise serializers.ValidationError({
                    'horario_inicio': 'O horário inicial deve ser informado se o horário final for informado.'
                })
            if horario_inicio and horario_inicio_evento and horario_inicio < horario_fim_evento:
                raise serializers.ValidationError({
                    'horario_inicio': 'O horário inicial da atividade não pode ser anterior ao horário de início do evento.'
                })
        return dados
    def validate_inicio_evento(self, dados):
        data_inicio_evento = getattr(self.instance.evento, 'data_inicio', None) if self.instance else None
        data_fim_evento = getattr(self.instance.evento, 'data_fim', None) if self.instance else None

        data_inicio = dados.get('data_inicio', getattr(self.instance, 'data_inicio'))
        data_fim = dados.get('data_fim', getattr(self.instance, 'data_fim'))

        if data_inicio and data_fim:
            if data_fim < data_inicio:
                raise serializers.ValidationError({
                    'data_fim': 'A data final não pode ser anterior à inicial.'
                })
            if data_inicio and not data_fim:
                raise serializers.ValidationError({
                    'data_fim': 'A data final deve ser informada se a data inicial for informada.'
                })
            if data_inicio and not data_fim:
                raise serializers.ValidationError({
                    'data_inicio': 'A data inicial deve ser informada se a data final for informada.'
                })
            if data_inicio and data_inicio_evento and data_inicio < data_inicio_evento:
                raise serializers.ValidationError({
                    'data_inicio': 'A data inicial da atividade não pode ser anterior à do evento.'
                })
            if data_fim and data_fim_evento and data_fim > data_fim_evento:
                raise serializers.ValidationError({
                    'data_fim': 'A data final da atividade não pode ser posterior à do evento.'
                })
        return dados

    def validate_nome(self, dados):
        if len(dados) < 5 and dados.strip() != '':
            raise serializers.ValidationError({
                'nome': 'O nome da atividade deve ter pelo menos 5 caracteres.'
            })
        return dados
    
    def validate_vagas(self, dados):
        if dados < 0:
            raise serializers.ValidationError({
                'vagas': 'O número de vagas não pode ser negativo.'
            })
        return dados

    @property#É um decorator do Python que permite acessar um método como se fosse um atributo.
    def vagas_ocupadas(self):
        if self.instance:
            return self.instance.inscricoes.filter(status='CONFIRMADA').count()
        return 0 
    
    @property
    def vagas_disponiveis(self):
        return self.vagas - self.vagas_ocupadas

class participanteSerializer(serializers.ModelSerializer):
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

class InscricaoSerializer(
    serializers.ModelSerializer
):

    participante_nome = serializers.CharField(
        source='participante.nome',
        read_only=True
    )

    atividade_nome = serializers.CharField(
        source='atividade.nome',
        read_only=True
    )

    class Meta:

        model = Inscricao

        fields = [
            'id',
            'participante',
            'participante_nome',
            'atividade',
            'atividade_nome',
            'status',
            'criado_em',
            'atualizado_em'
        ]

        read_only_fields = [
            'status',
            'criado_em',
            'atualizado_em'
        ]

        validators = []