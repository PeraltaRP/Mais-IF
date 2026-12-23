from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import filters
from .models import Evento, Atividade
from .serializers import (EventoSerializer, AtividadeSerializer)

class EventoViewSet(ModelViewSet):
    queryset = Evento.objects.all()
    serializer_class = EventoSerializer

    filter_backends = [
    filters.SearchFilter,
    filters.OrderingFilter
    ]

    search_fields = [
        'nome',
        'descricao',
        'local'
    ]

    ordering_fields = [
        'nome',
        'data_inicio',
        'criado_em'
    ]

    ordering = ['-data_inicio']

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        eventos_ativos = self.queryset.filter(ativo=True)
        serializer = self.get_serializer(eventos_ativos, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['patch'])
    def desativar(self, request, pk=None):
        evento = self.get_object()
        evento.ativo = False
        evento.save()
        serializer = self.get_serializer(evento)
        return Response(serializer.data)

class AtividadeViewSet(ModelViewSet):
    queryset = Atividade.objects.select_related('evento').all()
    serializer_class = AtividadeSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    search_fields = [
        'nome',
        'descricao',
        'local',
        'evento__nome'
    ]

    ordering_fields = [
        'nome',
        'data_inicio',
        'criado_em'
    ]

    ordering = ['data_inicio']

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        atividades_ativas = self.queryset.filter(ativo=True)
        serializer = self.get_serializer(atividades_ativas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def atividades(self, request, pk=None):
        evento = self.get_object()
        atividades = evento.atividades.select_related(
            'evento'
        ).all()

        serializer = AtividadeSerializer(
            atividades,
            many=True
        )
        return Response(serializer.data)
                