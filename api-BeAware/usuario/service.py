from usuario.repository import UsuarioRepository
from usuario.serializers import UsuarioSerializer
import re


class UsuarioService:
    
    # Validaciones estaticas
    @staticmethod
    def _validar_nombre(nombre):
        if not nombre or len(nombre.strip()) < 2:
            raise ValueError("El nombre debe tener al menos 2 caracteres")
        return nombre.strip()
    
    @staticmethod
    def _validar_correo(correo):
        if not correo or '@' not in correo:
            raise ValueError("Correo electrónico inválido")
        return correo.lower().strip()
    
    @staticmethod
    def _validar_contrasena(contrasena):
        if not contrasena or len(contrasena) < 6:
            raise ValueError("La contraseña debe tener al menos 6 caracteres")
        if contrasena.isdigit():
            raise ValueError("La contraseña no puede ser solo números")
        return contrasena
    
    @staticmethod
    def _validar_limite_diario(limite):
        if not isinstance(limite, int) or limite <= 0:
            raise ValueError("El límite diario debe ser mayor a 0")
        return limite
    
    # públicos
    @staticmethod
    def crear_usuario(nombre, correo, contrasena, confirmar_contrasena=None, 
                     id_personalidad=None, limite_diario=60):
        """Crear usuario con todas las validaciones"""
        # Validaciones básicas
        nombre = UsuarioService._validar_nombre(nombre)
        correo = UsuarioService._validar_correo(correo)
        UsuarioService._validar_contrasena(contrasena)
        UsuarioService._validar_limite_diario(limite_diario)
        
        # Validar que las contraseñas coincidan
        if confirmar_contrasena and contrasena != confirmar_contrasena:
            raise ValueError("Las contraseñas no coinciden")
        
        # Verificar correo único
        if UsuarioRepository.get_by_email(correo):
            raise ValueError("Este correo ya está registrado")
        
        # Usar serializer para validaciones avanzadas
        data = {
            'nombre': nombre,
            'correo': correo,
            'contrasena': contrasena,
            'confirmar_contrasena': confirmar_contrasena or contrasena,
            'id_personalidad': id_personalidad,
            'limite_diario': limite_diario
        }
        
        serializer = UsuarioSerializer(data=data)
        if not serializer.is_valid():
            # Extraer primer error de cada campo
            errors = {}
            for field, error_list in serializer.errors.items():
                if isinstance(error_list, list):
                    errors[field] = error_list[0]
                else:
                    errors[field] = str(error_list)
            raise ValueError(errors)
        
        # Crear usuario
        return serializer.save()
    
    @staticmethod
    def obtener_usuario(id_usuario):
        """Obtener usuario por id"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise ValueError("Usuario no encontrado")
        return usuario
    
    @staticmethod
    def listar_usuarios():
        """Listar todos los usuarios"""
        return UsuarioRepository.get_all()
    
    @staticmethod
    def actualizar_usuario(id_usuario, **kwargs):
        """Actualizar usuario"""
        usuario = UsuarioRepository.get_by_id(id_usuario)
        if not usuario:
            raise ValueError("Usuario no encontrado")
        
        # Validaciones individuales
        if 'nombre' in kwargs:
            kwargs['nombre'] = UsuarioService._validar_nombre(kwargs['nombre'])
        
        if 'correo' in kwargs:
            kwargs['correo'] = UsuarioService._validar_correo(kwargs['correo'])
            # Verificar unicidad
            existente = UsuarioRepository.get_by_email(kwargs['correo'])
            if existente and existente.id_usuario != id_usuario:
                raise ValueError("Este correo ya está registrado")
        
        if 'contrasena' in kwargs:
            UsuarioService._validar_contrasena(kwargs['contrasena'])
            # Agregar confirmar_contrasena si no viene
            if 'confirmar_contrasena' not in kwargs:
                kwargs['confirmar_contrasena'] = kwargs['contrasena']
        
        if 'limite_diario' in kwargs:
            kwargs['limite_diario'] = UsuarioService._validar_limite_diario(kwargs['limite_diario'])
        
        # Usar serializer para validaciones
        serializer = UsuarioSerializer(usuario, data=kwargs, partial=True)
        if not serializer.is_valid():
            errors = {}
            for field, error_list in serializer.errors.items():
                if isinstance(error_list, list):
                    errors[field] = error_list[0]
                else:
                    errors[field] = str(error_list)
            raise ValueError(errors)
        
        return serializer.save()
    
    @staticmethod
    def eliminar_usuario(id_usuario):
        """Eliminar usuario """
        if not UsuarioRepository.delete(id_usuario):
            raise ValueError("Usuario no encontrado")
        return True
    
    @staticmethod
    def autenticar_usuario(correo, contrasena):
        """Autenticar usuario"""
        if not correo or not contrasena:
            raise ValueError("Correo y contraseña son requeridos")
        
        usuario = UsuarioRepository.authenticate(correo, contrasena)
        if not usuario:
            raise ValueError("Correo o contraseña incorrectos")
        
        return usuario