from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from personalidad.models import Personalidad
from personalidad.serializers.personalidad_serializer import PersonalidadSerializer
from personalidad.services.personalidad_service import PersonalidadService


class PersonalidadCRUD(viewsets.ModelViewSet):
    """CRUD para Personalidad con DRF"""
    queryset = Personalidad.objects.all()
    serializer_class = PersonalidadSerializer
    lookup_field = 'id_personalidad'

    def create(self, request, *args, **kwargs):
        """Crear una nueva personalidad"""
        try:
            personalidad = PersonalidadService.crear_personalidad(
                nombre=request.data.get('nombre'),
                descripcion=request.data.get('descripcion'),
                activo=request.data.get('activo', True)
            )
            serializer = self.get_serializer(personalidad)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """Obtener una personalidad específica"""
        try:
            personalidad = PersonalidadService.obtener_personalidad(kwargs.get('id_personalidad'))
            serializer = self.get_serializer(personalidad)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    def list(self, request, *args, **kwargs):
        """Listar todas las personalidades"""
        personalidades = PersonalidadService.listar_personalidades()
        serializer = self.get_serializer(personalidades, many=True)
        return Response(serializer.data)

    def update(self, request, *args, **kwargs):
        """Actualizar una personalidad"""
        try:
            personalidad = PersonalidadService.actualizar_personalidad(
                kwargs.get('id_personalidad'),
                **request.data
            )
            serializer = self.get_serializer(personalidad)
            return Response(serializer.data)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def destroy(self, request, *args, **kwargs):
        """Eliminar una personalidad"""
        try:
            PersonalidadService.eliminar_personalidad(kwargs.get('id_personalidad'))
            return Response(status=status.HTTP_204_NO_CONTENT)
        except ValueError as e:
            return Response({'error': str(e)}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def activas(self, request):
        """Obtener solo personalidades activas"""
        personalidades = PersonalidadService.listar_personalidades_activas()
        serializer = self.get_serializer(personalidades, many=True)
        return Response(serializer.data)
