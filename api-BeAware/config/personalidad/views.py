from rest_framework.decorators import action

from core.viewsets import ServiceViewSet
from personalidad.serializers.personalidad_serializer import PersonalidadSerializer
from personalidad.services.personalidad_service import PersonalidadService


class PersonalidadCRUD(ServiceViewSet):
    """Catálogo de personalidades: lectura para cualquier usuario autenticado, escritura solo ADMIN."""

    serializer_class = PersonalidadSerializer
    lookup_field = 'id_personalidad'
    service = PersonalidadService
    ops = {
        'create': 'crear_personalidad',
        'retrieve': 'obtener_personalidad',
        'list': 'listar_personalidades',
        'update': 'actualizar_personalidad',
        'destroy': 'eliminar_personalidad',
    }
    create_fields = {'nombre': ServiceViewSet.REQUIRED, 'descripcion': ServiceViewSet.REQUIRED, 'activo': True}
    update_fields = ('nombre', 'descripcion', 'activo')
    admin_actions = frozenset({'create', 'update', 'partial_update', 'destroy'})

    @action(detail=False, methods=['get'])
    def activas(self, request):
        return self.respond(PersonalidadService.listar_personalidades_activas(), many=True)
