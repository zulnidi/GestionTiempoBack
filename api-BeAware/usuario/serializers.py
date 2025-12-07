from rest_framework import serializers
from usuario.models import Usuario
from django.contrib.auth.hashers import make_password


class UsuarioSerializer(serializers.ModelSerializer):
    """Serializador para crear y actualizar usuarios"""
    confirmar_contrasena = serializers.CharField(write_only=True, required=True)
    contrasena = serializers.CharField(write_only=True, min_length=6)
    
    class Meta:
        model = Usuario
        fields = [
            'id_usuario', 'nombre', 'correo', 'contrasena', 
            'confirmar_contrasena', 'id_personalidad', 'limite_diario', 'activo'
        ]
        read_only_fields = ['id_usuario', 'fecha_registro', 'fecha_actualizacion']
        extra_kwargs = {
            'nombre': {'min_length': 2},
            'limite_diario': {'min_value': 1}
        }
    
    def validate_nombre(self, value):
        """Validación del nombre"""
        nombre = value.strip()
        if len(nombre) < 2:
            raise serializers.ValidationError("El nombre debe tener al menos 2 caracteres")
        return nombre
    
    def validate_correo(self, value):
        """Normalizar correo"""
        return value.lower().strip()
    
    def validate_contrasena(self, value):
        """Validación de contraseña"""
        if len(value) < 6:
            raise serializers.ValidationError("La contraseña debe tener al menos 6 caracteres")
        if value.isdigit():
            raise serializers.ValidationError("La contraseña no puede ser solo números")
        return value
    
    def validate(self, data):
        # Validar que las contraseñas coincidan
        if data['contrasena'] != data['confirmar_contrasena']:
            raise serializers.ValidationError({
                'confirmar_contrasena': 'Las contraseñas no coinciden'
            })
        
        # Validar límite diario
        if 'limite_diario' in data and data['limite_diario'] <= 0:
            raise serializers.ValidationError({
                'limite_diario': 'El límite diario debe ser mayor a 0'
            })
        
        return data
    
    def create(self, validated_data):
        """Crear usuario con contraseña hasheada"""
        # Remover confirmar_contrasena
        validated_data.pop('confirmar_contrasena')
        
        # Hashear contraseña
        contrasena = validated_data.pop('contrasena')
        validated_data['contrasena'] = make_password(contrasena)
        
        # Crear usuario
        return Usuario.objects.create(**validated_data)
    
    def update(self, instance, validated_data):
        """Actualizar usuario"""
        if 'contrasena' in validated_data:
            contrasena = validated_data.pop('contrasena')
            instance.set_password(contrasena)
        
        # Remover confirmar_contrasena
        validated_data.pop('confirmar_contrasena', None)
        
        # Actualizar otros campos
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        return instance


class UsuarioReadSerializer(serializers.ModelSerializer):
    """Serializador solo para lectura"""
    class Meta:
        model = Usuario
        fields = ['id_usuario', 'nombre', 'correo', 'id_personalidad', 
                 'limite_diario', 'fecha_registro', 'activo']
        read_only_fields = fields