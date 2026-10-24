from rest_framework import serializers

from estadistica.models import Estadistica


class EstadisticaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Estadistica
        fields = ['id_estadistica', 'id_usuario', 'fecha', 'tiempo_uso', 'estado', 'fecha_creacion']
        read_only_fields = ['id_estadistica', 'fecha_creacion', 'fecha_actualizacion']
