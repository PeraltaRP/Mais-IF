from django.db import transaction

from .models import (
    Atividade,
    Participante,
    Inscricao
)


class InscricaoError(Exception):
    pass


@transaction.atomic
def realizar_inscricao(
    participante_id,
    atividade_id
):

    atividade = (
        Atividade.objects
        .select_for_update()
        .get(pk=atividade_id)
    )

    participante = Participante.objects.get(
        pk=participante_id
    )

    if not participante.ativo:

        raise InscricaoError(
            'Participante inativo.'
        )

    if not atividade.ativo:

        raise InscricaoError(
            'Atividade inativa.'
        )

    if not atividade.evento.ativo:

        raise InscricaoError(
            'Evento inativo.'
        )

    inscricao = Inscricao.objects.filter(
        participante=participante,
        atividade=atividade
    ).first()

    if inscricao is not None:

        if inscricao.status == Inscricao.Status.CONFIRMADA:

            raise InscricaoError(
                'Participante já inscrito.'
            )

    if atividade.vagas_disponiveis <= 0:

        raise InscricaoError(
            'Não existem vagas disponíveis.'
        )

    if inscricao is not None:

        inscricao.status = Inscricao.Status.CONFIRMADA

        inscricao.save()

        return inscricao

    return Inscricao.objects.create(
        participante=participante,
        atividade=atividade
    )