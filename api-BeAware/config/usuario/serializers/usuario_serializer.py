from rest_framework import serializers

from usuario.models import Usuario


class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = ['id_usuario', 'nombre', 'correo', 'id_personalidad', 'limite_diario', 'fecha_registro', 'activo']
        read_only_fields = ['id_usuario', 'fecha_registro', 'fecha_actualizacion']
