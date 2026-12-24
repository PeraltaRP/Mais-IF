from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import filters
from ..models import Atividades
from ..serializers import AtividadesSerializer


class AtividadesViewSet(ModelViewSet):
    queryset = Atividades.objects.select_related('evento').all()
    serializer_class = AtividadesSerializer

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
        Atividadess_ativas = self.queryset.filter(ativo=True)
        serializer = self.get_serializer(Atividadess_ativas, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['get'])
    def Atividadess(self, request, pk=None):
        evento = self.get_object()
        Atividadess = evento.Atividadess.select_related(
            'evento'
        ).all()

        serializer = AtividadesSerializer(
            Atividadess,
            many=True
        )
        return Response(serializer.data)
                