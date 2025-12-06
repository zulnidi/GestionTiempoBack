from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from usuario.models import Usuario
from usuario.serializers.usuario_serializer import UsuarioSerializer
from usuario.services.usuario_service import UsuarioService


class UsuarioCRUD(viewsets.ModelViewSet):
    """CRUD para Usuario con DRF"""
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer
    lookup_field = 'id_usuario'

    def create(self, request, *args, **kwargs):
        """Crear un nuevo usuario"""
        try:
            usuario = UsuarioService.crear_usuario(
                nombre=request.data.get('nombre'),
                correo=request.data.get('correo'),
                contrasena=request.data.get('contrasena'),
                id_personalidad=request.data.get('id_personalidad'),
                limite_diario=request.data.get('limite_diario', 60)
            )
            serializer = self.get_serializer(usuario)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """Obtener un usuario específico"""
        try:
            usuario = UsuarioService.obtener_usuario(kwargs.get('id_usuario'))
            serializer = self.get_serializer(usuario)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def list(self, request, *args, **kwargs):
        """Listar todos los usuarios"""
        usuarios = UsuarioService.listar_usuarios()
        serializer = self.get_serializer(usuarios, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Actualizar un usuario"""
        try:
            usuario = UsuarioService.actualizar_usuario(
                kwargs.get('id_usuario'),
                **request.data
            )
            serializer = self.get_serializer(usuario)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar un usuario"""
        try:
            UsuarioService.eliminar_usuario(kwargs.get('id_usuario'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['post'])
    def login(self, request):
        """Autenticar usuario"""
        try:
            usuario = UsuarioService.autenticar_usuario(
                request.data.get('correo'),
                request.data.get('contrasena')
            )
            serializer = self.get_serializer(usuario)
            return Response({
                'message': 'Autenticación exitosa',
                'usuario': serializer.data
            })
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_401_UNAUTHORIZED)
