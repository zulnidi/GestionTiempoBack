from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from configuracion.models import Configuracion
from configuracion.serializers.configuracion_serializer import ConfiguracionSerializer
from configuracion.services.configuracion_service import ConfiguracionService


class ConfiguracionCRUD(viewsets.ModelViewSet):
    """CRUD para Configuración con DRF"""
    queryset = Configuracion.objects.all()
    serializer_class = ConfiguracionSerializer
    lookup_field = 'id_config'

    def create(self, request, *args, **kwargs):
        """Crear una nueva configuración"""
        try:
            configuracion = ConfiguracionService.crear_configuracion(
                id_usuario=request.data.get('id_usuario'),
                modo_oscuro=request.data.get('modo_oscuro', False),
                idioma=request.data.get('idioma', 'es'),
                notificaciones=request.data.get('notificaciones', True)
            )
            serializer = self.get_serializer(configuracion)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """Obtener una configuración específica"""
        try:
            configuracion = ConfiguracionService.obtener_configuracion(kwargs.get('id_config'))
            serializer = self.get_serializer(configuracion)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def list(self, request, *args, **kwargs):
        """Listar todas las configuraciones"""
        configuraciones = ConfiguracionService.listar_configuraciones()
        serializer = self.get_serializer(configuraciones, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Actualizar una configuración"""
        try:
            configuracion = ConfiguracionService.actualizar_configuracion(
                kwargs.get('id_config'),
                **request.data
            )
            serializer = self.get_serializer(configuracion)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar una configuración"""
        try:
            ConfiguracionService.eliminar_configuracion(kwargs.get('id_config'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'], url_path='usuario/(?P<id_usuario>[^/.]+)')
    def por_usuario(self, request, id_usuario=None):
        """Obtener configuración de un usuario"""
        try:
            configuracion = ConfiguracionService.obtener_configuracion_por_usuario(id_usuario)
            serializer = self.get_serializer(configuracion)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)
