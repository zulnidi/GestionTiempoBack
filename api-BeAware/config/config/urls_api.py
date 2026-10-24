from django.urls import include, path
from rest_framework.routers import DefaultRouter

from configuracion.views import ConfiguracionCRUD
from estadistica.views import EstadisticaCRUD
from perfiles.views import PerfilCRUD
from personalidad.views import PersonalidadCRUD
from usuario.views import UsuarioCRUD

router = DefaultRouter()
router.register(r'usuarios', UsuarioCRUD, basename='usuario')
router.register(r'personalidades', PersonalidadCRUD, basename='personalidad')
router.register(r'perfiles', PerfilCRUD, basename='perfil')
router.register(r'estadisticas', EstadisticaCRUD, basename='estadistica')
router.register(r'configuraciones', ConfiguracionCRUD, basename='configuracion')

urlpatterns = [
    path('', include(router.urls)),
]
