from rest_framework import serializers

from configuracion.models import Configuracion


class ConfiguracionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Configuracion
        fields = ['id_config', 'id_usuario', 'modo_oscuro', 'idioma', 'notificaciones', 'fecha_creacion']
        read_only_fields = ['id_config', 'fecha_creacion', 'fecha_actualizacion']
