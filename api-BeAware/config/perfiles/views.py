from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from perfiles.models import Perfil
from perfiles.serializers.perfil_serializer import PerfilSerializer
from perfiles.services.perfil_service import PerfilService


class PerfilCRUD(viewsets.ModelViewSet):
    """CRUD para Perfil con DRF"""
    queryset = Perfil.objects.all()
    serializer_class = PerfilSerializer
    lookup_field = 'id_perfil'

    def create(self, request, *args, **kwargs):
        """Crear un nuevo perfil"""
        try:
            perfil = PerfilService.crear_perfil(
                id_usuario=request.data.get('id_usuario'),
                rol=request.data.get('rol')
            )
            serializer = self.get_serializer(perfil)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """Obtener un perfil específico"""
        try:
            perfil = PerfilService.obtener_perfil(kwargs.get('id_perfil'))
            serializer = self.get_serializer(perfil)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def list(self, request, *args, **kwargs):
        """Listar todos los perfiles"""
        perfiles = PerfilService.listar_perfiles()
        serializer = self.get_serializer(perfiles, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Actualizar un perfil"""
        try:
            perfil = PerfilService.actualizar_perfil(
                kwargs.get('id_perfil'),
                **request.data
            )
            serializer = self.get_serializer(perfil)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar un perfil"""
        try:
            PerfilService.eliminar_perfil(kwargs.get('id_perfil'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'], url_path='por-rol/(?P<rol>[^/.]+)')
    def por_rol(self, request, rol=None):
        """Obtener perfiles por rol"""
        try:
            perfiles = PerfilService.listar_perfiles_por_rol(rol)
            serializer = self.get_serializer(perfiles, many=True)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'], url_path='por-usuario/(?P<id_usuario>[^/.]+)')
    def por_usuario(self, request, id_usuario=None):
        """Obtener perfil de un usuario"""
        try:
            perfil = PerfilService.obtener_perfil_por_usuario(id_usuario)
            serializer = self.get_serializer(perfil)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
