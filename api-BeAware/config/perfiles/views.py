from rest_framework.decorators import action

from core.viewsets import ServiceViewSet
from perfiles.serializers.perfil_serializer import PerfilSerializer
from perfiles.services.perfil_service import PerfilService


class PerfilCRUD(ServiceViewSet):
    """Roles. Solo un ADMIN los asigna; cada usuario puede consultar el suyo."""

    serializer_class = PerfilSerializer
    lookup_field = 'id_perfil'
    service = PerfilService
    ops = {
        'create': 'crear_perfil',
        'retrieve': 'obtener_perfil',
        'list': 'listar_perfiles',
        'update': 'actualizar_perfil',
        'destroy': 'eliminar_perfil',
    }
    create_fields = {'id_usuario': ServiceViewSet.REQUIRED, 'rol': ServiceViewSet.REQUIRED}
    update_fields = ('rol',)
    owner_attr = 'id_usuario_id'
    admin_actions = frozenset({'create', 'update', 'partial_update', 'destroy', 'por_rol'})

    def authorize_create(self, params):
        """Asignar roles es solo de administradores (ya validado en admin_actions)."""

    @action(detail=False, methods=['get'], url_path=r'por-rol/(?P<rol>[^/.]+)')
    def por_rol(self, request, rol=None):
        return self.respond(PerfilService.listar_perfiles_por_rol(rol), many=True)

    @action(detail=False, methods=['get'], url_path=r'por-usuario/(?P<id_usuario>\d+)')
    def por_usuario(self, request, id_usuario=None):
        perfil = PerfilService.obtener_perfil_por_usuario(int(id_usuario))
        self.require_owner_or_admin(perfil.id_usuario_id)
        return self.respond(perfil)
