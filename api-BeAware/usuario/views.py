from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken

from usuario.models import Usuario
from usuario.serializers import UsuarioSerializer, UsuarioReadSerializer
from .service import UsuarioService


class UsuarioCRUD(viewsets.ModelViewSet):
    """controller con jsw"""
    queryset = Usuario.objects.filter(activo=True)
    serializer_class = UsuarioReadSerializer
    lookup_field = 'id_usuario'
    
    def get_serializer_class(self):
        """Usar serializer para crear o actualizar"""
        if self.action in ['create', 'update', 'partial_update']:
            return UsuarioSerializer
        return UsuarioReadSerializer
    
    # Crear
    def create(self, request, *args, **kwargs):
        """Crear usuario"""
        try:
            usuario = UsuarioService.crear_usuario(
                nombre=request.data.get('nombre'),
                correo=request.data.get('correo'),
                contrasena=request.data.get('contrasena'),
                confirmar_contrasena=request.data.get('confirmar_contrasena'),
                id_personalidad=request.data.get('id_personalidad'),
                limite_diario=request.data.get('limite_diario', 60)
            )
            serializer = self.get_serializer(usuario)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    
    def retrieve(self, request, *args, **kwargs):
        """Obtener usuario por id"""
        try:
            usuario = UsuarioService.obtener_usuario(kwargs.get('id_usuario'))
            serializer = self.get_serializer(usuario)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
    
    # Listarlos
    def list(self, request, *args, **kwargs):
        """Listar todos los usuarios"""
        usuarios = UsuarioService.listar_usuarios()
        serializer = self.get_serializer(usuarios, many=True)
        return Response(serializer.data)
    
    # Actualizarlos
    def update(self, request, *args, **kwargs):
        """Actualizar usuario"""
        try:
            usuario = UsuarioService.actualizar_usuario(
                kwargs.get('id_usuario'),
                **request.data
            )
            serializer = self.get_serializer(usuario)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
    
    # Eliminar
    def destroy(self, request, *args, **kwargs):
        """Eliminar usuario"""
        try:
            UsuarioService.eliminar_usuario(kwargs.get('id_usuario'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
    
    # Autenticar
    @action(detail=False, methods=['post'])
    def login(self, request):
        """Autenticar usuario y generar tokens con jwt"""
        try:
            usuario = UsuarioService.autenticar_usuario(
                request.data.get('correo'),
                request.data.get('contrasena')
            )
            
            # Generar token
            refresh = RefreshToken.for_user(usuario)
            
            # Serializar usuario para respuesta
            serializer = self.get_serializer(usuario)
            
            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'usuario': serializer.data
            })
            
        except ValueError as e:
            return Response(
                {'error': str(e)},
                status=status.HTTP_401_UNAUTHORIZED
            )