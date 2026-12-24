from rest_framework.viewsets import ModelViewSet
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import filters
from ..models import Participante
from ..serializers import ParticipanteSerializer


class ParticipanteViewSet(ModelViewSet):

    queryset = Participante.objects.all()

    serializer_class = ParticipanteSerializer

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        'nome',
        'email',
        'matricula'
    ]

    ordering_fields = ['nome']

    ordering = ['nome']