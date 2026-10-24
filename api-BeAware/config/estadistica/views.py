from rest_framework.decorators import action

from core.viewsets import ServiceViewSet
from estadistica.serializers.estadistica_serializer import EstadisticaSerializer
from estadistica.services.estadistica_service import EstadisticaService


class EstadisticaCRUD(ServiceViewSet):
    """Uso diario. Cada usuario gestiona solo sus registros; un ADMIN ve todos."""

    serializer_class = EstadisticaSerializer
    lookup_field = 'id_estadistica'
    service = EstadisticaService
    ops = {
        'create': 'crear_estadistica',
        'retrieve': 'obtener_estadistica',
        'list': 'listar_estadisticas',
        'update': 'actualizar_estadistica',
        'destroy': 'eliminar_estadistica',
    }
    create_fields = {
        'id_usuario': None,
        'fecha': ServiceViewSet.REQUIRED,
        'tiempo_uso': ServiceViewSet.REQUIRED,
        'estado': None,  # si no se envía, se calcula con el límite diario del usuario
    }
    update_fields = ('fecha', 'tiempo_uso', 'estado')
    owner_attr = 'id_usuario_id'
    admin_actions = frozenset({'por_estado'})

    @action(detail=False, methods=['get'], url_path=r'usuario/(?P<id_usuario>\d+)')
    def por_usuario(self, request, id_usuario=None):
        self.require_owner_or_admin(id_usuario)
        return self.respond(EstadisticaService.obtener_estadisticas_usuario(int(id_usuario)), many=True)

    @action(detail=False, methods=['get'], url_path=r'por-estado/(?P<estado>[^/.]+)')
    def por_estado(self, request, estado=None):
        return self.respond(EstadisticaService.obtener_estadisticas_por_estado(estado), many=True)
