from rest_framework import status, viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from core.roles import es_admin


class ServiceViewSet(viewsets.GenericViewSet):
    """CRUD que delega en una capa de servicio (views -> services -> repositories).

    Cada módulo solo declara su configuración; la lógica HTTP y de autorización
    vive aquí una sola vez (antes estaba copiada en cinco vistas).

    Atributos a definir en las subclases:
      service        clase de servicio con métodos estáticos
      ops            nombres de los métodos del servicio por acción
      create_fields  {campo: valor por defecto o REQUIRED} que se leen del cuerpo
      update_fields  campos permitidos al actualizar
      admin_update_fields  campos extra que solo un administrador puede cambiar
      owner_attr     atributo del objeto con el id del dueño (None = sin dueño)
      public_actions acciones sin autenticación
      admin_actions  acciones solo para administradores
    """

    REQUIRED = object()

    service = None
    ops = {}
    create_fields = {}
    update_fields = ()
    admin_update_fields = ()
    owner_attr = None
    public_actions = frozenset()
    admin_actions = frozenset()
    lookup_value_regex = r'\d+'

    # ---- permisos ---------------------------------------------------------
    def get_permissions(self):
        if self.action in self.public_actions:
            return [AllowAny()]
        return [IsAuthenticated()]

    def is_admin(self):
        return es_admin(self.request.user)

    def require_admin(self):
        if not self.is_admin():
            raise PermissionDenied('Se requieren permisos de administrador')

    def require_owner_or_admin(self, owner_id):
        """Permite la acción si el dueño es quien hace la petición o si es admin."""
        if str(owner_id) != str(self.request.user.id_usuario) and not self.is_admin():
            raise PermissionDenied('No tienes permiso para acceder a este recurso')

    def initial(self, request, *args, **kwargs):
        super().initial(request, *args, **kwargs)
        if self.action in self.admin_actions:
            self.require_admin()

    # ---- utilidades -------------------------------------------------------
    def call(self, op, *args, **kwargs):
        return getattr(self.service, self.ops[op])(*args, **kwargs)

    def owner_of(self, obj):
        return getattr(obj, self.owner_attr)

    def respond(self, obj, many=False, code=status.HTTP_200_OK):
        return Response(self.get_serializer(obj, many=many).data, status=code)

    def body_fields(self, names):
        return {name: self.request.data[name] for name in names if name in self.request.data}

    # ---- acciones CRUD ----------------------------------------------------
    def create(self, request, *args, **kwargs):
        params = {}
        for field, default in self.create_fields.items():
            if field in request.data:
                params[field] = request.data[field]
            elif default is self.REQUIRED:
                params[field] = None  # el servicio valida y responde 400
            else:
                params[field] = default
        self.authorize_create(params)
        return self.respond(self.call('create', **params), code=status.HTTP_201_CREATED)

    def authorize_create(self, params):
        """Por defecto, quien crea debe ser el dueño del recurso (o admin)."""
        if self.owner_attr and 'id_usuario' in params:
            if params['id_usuario'] is None:
                params['id_usuario'] = self.request.user.id_usuario
            self.require_owner_or_admin(params['id_usuario'])

    def retrieve(self, request, *args, **kwargs):
        obj = self.call('retrieve', int(kwargs[self.lookup_field]))
        if self.owner_attr:
            self.require_owner_or_admin(self.owner_of(obj))
        return self.respond(obj)

    def list(self, request, *args, **kwargs):
        items = self.call('list')
        if self.owner_attr and not self.is_admin():
            items = [o for o in items if str(self.owner_of(o)) == str(request.user.id_usuario)]
        return self.respond(items, many=True)

    def update(self, request, *args, **kwargs):
        pk = int(kwargs[self.lookup_field])
        if self.owner_attr:
            self.require_owner_or_admin(self.owner_of(self.call('retrieve', pk)))
        allowed = tuple(self.update_fields)
        if self.admin_update_fields and self.is_admin():
            allowed += tuple(self.admin_update_fields)
        data = self.body_fields(allowed)
        if not data:
            raise ValueError('No se enviaron campos actualizables')
        return self.respond(self.call('update', pk, **data))

    partial_update = update

    def destroy(self, request, *args, **kwargs):
        pk = int(kwargs[self.lookup_field])
        if self.owner_attr:
            self.require_owner_or_admin(self.owner_of(self.call('retrieve', pk)))
        self.call('destroy', pk)
        return Response(status=status.HTTP_204_NO_CONTENT)
