from django.core.management.base import BaseCommand, CommandError

from perfiles.models import Perfil
from usuario.services.usuario_service import UsuarioService


class Command(BaseCommand):
    help = 'Crea un usuario con perfil ADMIN (o promueve a uno existente).'

    def add_arguments(self, parser):
        parser.add_argument('--correo', required=True)
        parser.add_argument('--nombre', default='Administrador')
        parser.add_argument('--contrasena', required=True)

    def handle(self, *args, correo, nombre, contrasena, **options):
        try:
            usuario = UsuarioService.crear_usuario(nombre, correo, contrasena)
        except ValueError as exc:
            raise CommandError(str(exc))
        Perfil.objects.update_or_create(id_usuario=usuario, defaults={'rol': 'ADMIN'})
        self.stdout.write(self.style.SUCCESS(f'Administrador creado: {usuario.correo}'))
