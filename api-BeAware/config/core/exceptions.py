from rest_framework.response import Response
from rest_framework.views import exception_handler

from core.errors import RecursoNoEncontrado


def api_exception_handler(exc, context):
    """Traduce los errores de dominio a HTTP en un solo lugar.

    - RecursoNoEncontrado -> 404
    - PermissionError (credenciales inválidas) -> 401
    - ValueError (regla de negocio incumplida) -> 400
    - El resto lo resuelve DRF (401, 403, 404...). Siempre con la forma {'error': ...}.
    """
    if isinstance(exc, RecursoNoEncontrado):
        return Response({'error': str(exc)}, status=404)
    if isinstance(exc, PermissionError):
        return Response({'error': str(exc)}, status=401)
    if isinstance(exc, ValueError):
        return Response({'error': str(exc)}, status=400)

    response = exception_handler(exc, context)
    if response is not None and 'detail' in response.data:
        response.data = {'error': str(response.data['detail'])}
    return response
