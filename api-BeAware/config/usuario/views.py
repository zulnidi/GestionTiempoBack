from rest_framework.decorators import action
from rest_framework.response import Response

from core.auth import crear_token
from core.viewsets import ServiceViewSet
from usuario.serializers.usuario_serializer import UsuarioSerializer
from usuario.services.usuario_service import UsuarioService


class UsuarioCRUD(ServiceViewSet):
    """Usuarios. Registro y login son públicos; el resto exige token.

    Un usuario solo ve y modifica su propia cuenta; un ADMIN puede ver todas.
    """

    serializer_class = UsuarioSerializer
    lookup_field = 'id_usuario'
    service = UsuarioService
    ops = {
        'create': 'crear_usuario',
        'retrieve': 'obtener_usuario',
        'list': 'listar_usuarios',
        'update': 'actualizar_usuario',
        'destroy': 'eliminar_usuario',
    }
    create_fields = {
        'nombre': ServiceViewSet.REQUIRED,
        'correo': ServiceViewSet.REQUIRED,
        'contrasena': ServiceViewSet.REQUIRED,
        'id_personalidad': None,
        'limite_diario': 60,
    }
    update_fields = ('nombre', 'correo', 'contrasena', 'id_personalidad', 'limite_diario')
    admin_update_fields = ('activo',)
    owner_attr = 'id_usuario'
    public_actions = frozenset({'create', 'login'})
    admin_actions = frozenset({'list'})

    @action(detail=False, methods=['post'])
    def login(self, request):
        usuario = UsuarioService.autenticar_usuario(
            request.data.get('correo'), request.data.get('contrasena')
        )
        return Response({
            'message': 'Autenticación exitosa',
            'token': crear_token(usuario),
            'token_type': 'Bearer',
            'usuario': self.get_serializer(usuario).data,
        })

    @action(detail=False, methods=['get'])
    def me(self, request):
        """Datos del usuario autenticado."""
        return Response(self.get_serializer(request.user).data)
