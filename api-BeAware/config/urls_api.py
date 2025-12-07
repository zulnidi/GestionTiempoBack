from django.urls import path, include
from rest_framework.routers import DefaultRouter

from usuario.views import UsuarioCRUD
from personalidad.views import PersonalidadCRUD
from perfiles.views import PerfilCRUD
from estadistica.views import EstadisticaCRUD
from configuracion.views import ConfiguracionCRUD

router = DefaultRouter()
router.register(r'usuarios', UsuarioCRUD, basename='usuario')
router.register(r'personalidades', PersonalidadCRUD, basename='personalidad')
router.register(r'perfiles', PerfilCRUD, basename='perfil')
router.register(r'estadisticas', EstadisticaCRUD, basename='estadistica')
router.register(r'configuraciones', ConfiguracionCRUD, basename='configuracion')

urlpatterns = [
    path('', include(router.urls)),
]
