"""Tokens JWT firmados (HS256) para el modelo Usuario propio del proyecto."""
from datetime import datetime, timedelta, timezone

import jwt
from django.conf import settings
from rest_framework import authentication, exceptions

from usuario.models import Usuario

ALGORITHM = 'HS256'


def crear_token(usuario, ahora=None):
    """Genera un token de acceso con vigencia JWT_ACCESS_MINUTES."""
    ahora = ahora or datetime.now(timezone.utc)
    payload = {
        'sub': str(usuario.id_usuario),
        'iat': ahora,
        'exp': ahora + timedelta(minutes=settings.JWT_ACCESS_MINUTES),
    }
    return jwt.encode(payload, settings.SECRET_KEY, algorithm=ALGORITHM)


class UsuarioJWTAuthentication(authentication.BaseAuthentication):
    """Lee `Authorization: Bearer <token>` y devuelve el Usuario activo."""

    keyword = 'Bearer'

    def authenticate(self, request):
        header = authentication.get_authorization_header(request).split()
        if not header or header[0].decode().lower() != self.keyword.lower():
            return None
        if len(header) != 2:
            raise exceptions.AuthenticationFailed('Cabecera Authorization inválida')
        try:
            payload = jwt.decode(header[1], settings.SECRET_KEY, algorithms=[ALGORITHM])
            usuario = Usuario.objects.get(id_usuario=int(payload['sub']), activo=True)
        except jwt.ExpiredSignatureError:
            raise exceptions.AuthenticationFailed('El token expiró')
        except (jwt.InvalidTokenError, KeyError, ValueError, Usuario.DoesNotExist):
            raise exceptions.AuthenticationFailed('Token inválido')
        return (usuario, header[1])

    def authenticate_header(self, request):
        return self.keyword
