from rest_framework import serializers

from personalidad.models import Personalidad


class PersonalidadSerializer(serializers.ModelSerializer):
    class Meta:
        model = Personalidad
        fields = ['id_personalidad', 'nombre', 'descripcion', 'activo', 'fecha_creacion']
        read_only_fields = ['id_personalidad', 'fecha_creacion', 'fecha_actualizacion']
