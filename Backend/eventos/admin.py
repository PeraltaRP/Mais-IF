from django.contrib import admin
from .models import Evento, Atividades


class AtividadesInline(admin.TabularInline):
    model = Atividades
    extra = 0
    fields = ['nome','tipo','local','vagas','data_inicio','data_fim','ativo']

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):

    list_display = [
        'id',
        'nome',
        'local',
        'data_inicio',
        'data_fim',
        'ativo',

    ]
    search_fields = ('nome', 'descricao', 'local')
    list_filter = ('ativo', 'data_inicio')
    list_per_page = 5
    list_editable = ('ativo',)
    readonly_fields = ('criado_em', 'atualizado_em')
    ordering = ('-criado_em',)
    inlines = [AtividadesInline]



@admin.register(Atividades)
class AtividadesAdmin(admin.ModelAdmin):
    
    list_display = [
        'id',
        'nome',
        'tipo',
        'local',
        'data_inicio',
        'data_fim',
        'horario_inicio',
        'horario_fim',
        'ativo',
    ]
    search_fields = ['nome', 'evento__nome'] #Isso permitirá pesquisar Atividadess tanto pelo próprio nome quanto pelo nome do evento ao qual pertencem.
    list_filter = ['tipo', 'ativo', 'data_inicio']
    readonly_fields = ['criado_em', 'atualizado_em']
    list_select_related = ['evento']


















    

admin.site.site_header = "Mais IF"
admin.site.site_title = "Mais IF - Administração"
admin.site.index_title = "Painel de Administrativo"