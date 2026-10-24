from rest_framework import serializers

from perfiles.models import Perfil


class PerfilSerializer(serializers.ModelSerializer):
    class Meta:
        model = Perfil
        fields = ['id_perfil', 'id_usuario', 'rol', 'fecha_creacion', 'fecha_actualizacion']
        read_only_fields = ['id_perfil', 'fecha_creacion', 'fecha_actualizacion']
