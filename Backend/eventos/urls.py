from rest_framework.routers import DefaultRouter
from .views import EventoViewSet, AtividadeViewSet
router = DefaultRouter()
router.register('evento', EventoViewSet, basename='evento') #Ele gera automaticamente as rotas correspondentes às ações disponibilizadas pelo ViewSet.
router.register('atividade', AtividadeViewSet, basename='atividade') #Ele gera automaticamente as rotas correspondentes às ações disponibilizadas pelo ViewSet.
urlpatterns = router.urls