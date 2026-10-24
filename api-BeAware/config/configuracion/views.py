from rest_framework.decorators import action

from configuracion.serializers.configuracion_serializer import ConfiguracionSerializer
from configuracion.services.configuracion_service import ConfiguracionService
from core.viewsets import ServiceViewSet


class ConfiguracionCRUD(ServiceViewSet):
    """Preferencias del usuario (modo oscuro, idioma, notificaciones)."""

    serializer_class = ConfiguracionSerializer
    lookup_field = 'id_config'
    service = ConfiguracionService
    ops = {
        'create': 'crear_configuracion',
        'retrieve': 'obtener_configuracion',
        'list': 'listar_configuraciones',
        'update': 'actualizar_configuracion',
        'destroy': 'eliminar_configuracion',
    }
    create_fields = {'id_usuario': None, 'modo_oscuro': False, 'idioma': 'es', 'notificaciones': True}
    update_fields = ('modo_oscuro', 'idioma', 'notificaciones')
    owner_attr = 'id_usuario_id'

    @action(detail=False, methods=['get'], url_path=r'usuario/(?P<id_usuario>\d+)')
    def por_usuario(self, request, id_usuario=None):
        config = ConfiguracionService.obtener_configuracion_por_usuario(int(id_usuario))
        self.require_owner_or_admin(config.id_usuario_id)
        return self.respond(config)
