"""Permission classes personalizadas para control de acceso por rol.

Este proyecto NO usa DRF authentication classes (DEFAULT_AUTHENTICATION_CLASSES=[]),
por lo que la identidad del usuario solicitante viaja en el body o en el header
`X-User-Id`. Cada permission class extrae ese id, valida que exista y que su
``id_rol`` coincida con el requerido.

Convenciones:
    - ``rol_administrador`` = 2 (acceso total)
    - ``rol_empleado`` = 1 (alias comercial: Vendedor; acceso limitado)

Mensajes de error siempre en español.
"""

from rest_framework.permissions import BasePermission

from .models import Usuario


# Roles conocidos. Si el modelo Rol agrega más, sólo se modifica este archivo.
ROL_ADMINISTRADOR = 2
ROL_EMPLEADO = 1

# Mensajes en español reutilizables.
MENSAJE_AUTENTICACION_REQUERIDA = (
    "Se requiere un id_usuario en el body o en el header X-User-Id para realizar esta acción."
)
MENSAJE_USUARIO_NO_ENCONTRADO = "El usuario autenticado no existe."
MENSAJE_SOLO_ADMIN = "No tienes permisos para realizar esta acción. Se requiere rol Administrador."


def _extraer_id_usuario(request):
    """Busca el id_usuario en el header primero y luego en el body/query.

    El header gana porque es más explícito y permite que un GET sin body
    siga siendo identificable. Devuelve ``None`` si no se encontró un id
    utilizable.
    """
    header_id = request.META.get('HTTP_X_USER_ID')
    if header_id not in (None, ''):
        try:
            return int(header_id)
        except (TypeError, ValueError):
            return None

    candidatos = []
    if hasattr(request, 'data') and request.data:
        candidatos.append(request.data.get('id_usuario'))
    candidatos.append(request.query_params.get('id_usuario'))

    for candidato in candidatos:
        if candidato in (None, ''):
            continue
        try:
            return int(candidato)
        except (TypeError, ValueError):
            continue

    return None


def obtener_usuario_desde_request(request):
    """Devuelve la instancia ``Usuario`` asociada al solicitante o ``None``.

    Prioriza el header ``X-User-Id``; si no existe, busca ``id_usuario`` en
    el body y finalmente en los query params. Si el id no corresponde a un
    usuario existente en la BD, devuelve ``None`` (no lanza excepción).
    """
    id_usuario = _extraer_id_usuario(request)
    if id_usuario is None:
        return None

    try:
        return Usuario.objects.get(id_usuario=id_usuario)
    except Usuario.DoesNotExist:
        return None


class EsAdministrador(BasePermission):
    """Permite la acción únicamente a usuarios con ``id_rol == 2``.

    Se aplica a endpoints donde sólo un Administrador debe poder
    crear/editar/eliminar (por ejemplo, artículos y registro de empleados).
    La lectura del header/body se hace a través de
    :func:`obtener_usuario_desde_request`.
    """

    message = MENSAJE_SOLO_ADMIN

    def has_permission(self, request, view):
        usuario = obtener_usuario_desde_request(request)
        if usuario is None:
            self.message = (
                MENSAJE_AUTENTICACION_REQUERIDA
                if _extraer_id_usuario(request) is None
                else MENSAJE_USUARIO_NO_ENCONTRADO
            )
            return False

        if int(usuario.id_rol) != ROL_ADMINISTRADOR:
            self.message = MENSAJE_SOLO_ADMIN
            return False

        return True


class EsEmpleadoOAdmin(BasePermission):
    """Permite la acción a usuarios con ``id_rol == 1`` o ``id_rol == 2``.

    Sirve para endpoints accesibles tanto por Empleados/Vendedores como por
    Administradores (por ejemplo, registrar movimientos de inventario).
    """

    def has_permission(self, request, view):
        usuario = obtener_usuario_desde_request(request)
        if usuario is None:
            self.message = (
                MENSAJE_AUTENTICACION_REQUERIDA
                if _extraer_id_usuario(request) is None
                else MENSAJE_USUARIO_NO_ENCONTRADO
            )
            return False

        if int(usuario.id_rol) not in (ROL_EMPLEADO, ROL_ADMINISTRADOR):
            self.message = MENSAJE_SOLO_ADMIN
            return False

        return True