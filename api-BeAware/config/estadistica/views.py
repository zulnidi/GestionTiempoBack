from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from estadistica.models import Estadistica
from estadistica.serializers.estadistica_serializer import EstadisticaSerializer
from estadistica.services.estadistica_service import EstadisticaService


class EstadisticaCRUD(viewsets.ModelViewSet):
    """CRUD para Estadística con DRF"""
    queryset = Estadistica.objects.all()
    serializer_class = EstadisticaSerializer
    lookup_field = 'id_estadistica'

    def create(self, request, *args, **kwargs):
        """Crear una nueva estadística"""
        try:
            estadistica = EstadisticaService.crear_estadistica(
                id_usuario=request.data.get('id_usuario'),
                fecha=request.data.get('fecha'),
                tiempo_uso=request.data.get('tiempo_uso'),
                estado=request.data.get('estado')
            )
            serializer = self.get_serializer(estadistica)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """Obtener una estadística específica"""
        try:
            estadistica = EstadisticaService.obtener_estadistica(kwargs.get('id_estadistica'))
            serializer = self.get_serializer(estadistica)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def list(self, request, *args, **kwargs):
        """Listar todas las estadísticas"""
        estadisticas = EstadisticaService.listar_estadisticas()
        serializer = self.get_serializer(estadisticas, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Actualizar una estadística"""
        try:
            estadistica = EstadisticaService.actualizar_estadistica(
                kwargs.get('id_estadistica'),
                **request.data
            )
            serializer = self.get_serializer(estadistica)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar una estadística"""
        try:
            EstadisticaService.eliminar_estadistica(kwargs.get('id_estadistica'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'], url_path='usuario/(?P<id_usuario>[^/.]+)')
    def por_usuario(self, request, id_usuario=None):
        """Obtener estadísticas de un usuario"""
        estadisticas = EstadisticaService.obtener_estadisticas_usuario(id_usuario)
        serializer = self.get_serializer(estadisticas, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'], url_path='por-estado/(?P<estado>[^/.]+)')
    def por_estado(self, request, estado=None):
        """Obtener estadísticas por estado"""
        try:
            estadisticas = EstadisticaService.obtener_estadisticas_por_estado(estado)
            serializer = self.get_serializer(estadisticas, many=True)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
