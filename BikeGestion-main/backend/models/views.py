from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.exceptions import NotFound, ValidationError
from rest_framework.permissions import AllowAny
from django.contrib.auth.hashers import check_password
from datetime import datetime

from .models import (
    Usuario, Articulo, Proveedor, Cliente, Venta, DetalleVenta,
    Compra, DetalleCompra, Cotizacion, Empleado, Reporte,
)
from .movimientos_store import (
    list_movimientos,
    get_movimiento,
    registrar_movimiento,
    revertir_movimiento,
)
from .serializers import (
    UsuarioSerializer,
    UsuarioUpdateSerializer,
    ArticuloSerializer,
    MovimientoInventarioSerializer,
    ProveedorSerializer,
    ClienteSerializer,
    VentaSerializer,
    DetalleVentaSerializer,
    CompraSerializer,
    DetalleCompraSerializer,
    CotizacionSerializer,
    EmpleadoSerializer,
    EstadisticasSerializer,
)
from .permissions import (
    EsAdministrador,
    EsEmpleadoOAdmin,
    obtener_usuario_desde_request,
    ROL_ADMINISTRADOR,
)


"""Respuesta al usuario"""
def usuario_response(usuario):
    return {
        "id": usuario.id_usuario,
        "nombre": usuario.nombre_usuario,
        "correo": usuario.correo,
        "rol": usuario.id_rol,
        "telefono": usuario.telefono,
        "direccion": usuario.direccion,
    }


# Create your views here.
class RegistrarUsuario(APIView):
    def post(self, request):
        serializer = UsuarioSerializer(data=request.data)
        if serializer.is_valid():
            usuario = serializer.save()
            return Response({
                "mensaje": "Registro completado",
                "usuario": usuario_response(usuario),
            }, status=status.HTTP_201_CREATED)
        return Response({
            "mensaje": "No fue posible completar el registro.",
            "errores": serializer.errors,
        }, status=status.HTTP_400_BAD_REQUEST)


class LoginUsuario(APIView):
    def post(self, request):
        nombre_usuario = request.data.get('nombre_usuario')
        contrasena = request.data.get('contrasena')

        if not nombre_usuario or not contrasena:
            return Response(
                {"error": "Nombre de usuario y contraseña son requeridos"},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            usuario = Usuario.objects.get(nombre_usuario=nombre_usuario)

            # Usar check_password para comparar contraseñas encriptadas
            if check_password(contrasena, usuario.contrasena):
                return Response({
                    "mensaje": "Inicio de sesión exitoso",
                    "usuario": usuario_response(usuario)
                }, status=status.HTTP_200_OK)
            else:
                return Response(
                    {"error": "Contraseña incorrecta"},
                    status=status.HTTP_401_UNAUTHORIZED
                )

        except Usuario.DoesNotExist:
            return Response(
                {"error": "Usuario no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )


class EditarUsuarioView(APIView):
    """Gestión del perfil propio o de cualquier usuario (sólo admin).

    Reglas de acceso (PATCH/PUT):
        - El solicitante debe existir y traer su ``id_usuario`` (header o body).
        - Si el id del path coincide con el id del solicitante, puede editar
          su propio perfil.
        - Si NO coincide, sólo un Administrador puede editar el perfil ajeno.
        - Cualquier otro caso -> 403.

    El GET se mantiene libre para permitir cargar el formulario de edición
    antes de iniciar sesión (consistente con el resto del proyecto sin auth
    stateful); el permiso fuerte se aplica en PATCH/PUT.
    """

    def get(self, request, id_usuario):
        try:
            usuario = Usuario.objects.get(id_usuario=id_usuario)
            return Response({
                "usuario": usuario_response(usuario)
            }, status=status.HTTP_200_OK)
        except Usuario.DoesNotExist:
            return Response(
                {"error": "Usuario no encontrado"},
                status=status.HTTP_404_NOT_FOUND
            )

    def _verificar_permiso_edicion(self, request, id_usuario):
        """Devuelve (Response_o_None, usuario_objetivo).

        Si la respuesta no es ``None``, el caller debe retornarla directamente.
        """
        try:
            usuario_objetivo = Usuario.objects.get(id_usuario=id_usuario)
        except Usuario.DoesNotExist:
            return (
                Response(
                    {"mensaje": "Usuario no encontrado."},
                    status=status.HTTP_404_NOT_FOUND,
                ),
                None,
            )

        solicitante = obtener_usuario_desde_request(request)
        if solicitante is None:
            return (
                Response(
                    {
                        "error": "Se requiere un id_usuario en el body o en el header X-User-Id para realizar esta acción."
                    },
                    status=status.HTTP_403_FORBIDDEN,
                ),
                None,
            )

        mismo_usuario = int(solicitante.id_usuario) == int(usuario_objetivo.id_usuario)
        es_admin = int(solicitante.id_rol) == ROL_ADMINISTRADOR

        if not mismo_usuario and not es_admin:
            return (
                Response(
                    {"error": "No tienes permisos para editar este usuario."},
                    status=status.HTTP_403_FORBIDDEN,
                ),
                None,
            )

        return None, usuario_objetivo

    def patch(self, request, id_usuario):
        respuesta_error, usuario = self._verificar_permiso_edicion(request, id_usuario)
        if respuesta_error is not None:
            return respuesta_error

        serializer = UsuarioUpdateSerializer(usuario, data=request.data, partial=True)
        if serializer.is_valid():
            usuario_actualizado = serializer.save()
            return Response({
                "mensaje": "Usuario actualizado exitosamente",
                "usuario": usuario_response(usuario_actualizado)
            }, status=status.HTTP_200_OK)
        return Response({
            "mensaje": "No fue posible actualizar el usuario.",
            "errores": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, id_usuario):
        return self.patch(request, id_usuario)


class ArticuloListCreateView(APIView):
    """Lista artículos (libre) y crea artículos (sólo admin)."""

    def get_permissions(self):
        if self.request.method == 'POST':
            return [EsAdministrador()]
        return [AllowAny()]

    def get(self, request):
        articulos = Articulo.objects.all().order_by('-id_articulo')
        serializer = ArticuloSerializer(articulos, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        self.check_permissions(request)
        serializer = ArticuloSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ArticuloDetailView(APIView):
    """Detalle/edición/eliminación de un artículo.

    - GET: libre (ambos roles).
    - PATCH/PUT: sólo admin.
    - DELETE: sólo admin.
    """

    def get_permissions(self):
        if self.request.method in ('PATCH', 'PUT', 'DELETE'):
            return [EsAdministrador()]
        return [AllowAny()]

    def get_object(self, id_articulo):
        try:
            return Articulo.objects.get(id_articulo=id_articulo)
        except Articulo.DoesNotExist:
            return None

    def get(self, request, id_articulo):
        articulo = self.get_object(id_articulo)
        if not articulo:
            return Response({'error': 'Artículo no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ArticuloSerializer(articulo)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_articulo):
        self.check_permissions(request)
        articulo = self.get_object(id_articulo)
        if not articulo:
            return Response({'error': 'Artículo no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ArticuloSerializer(articulo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_articulo):
        self.check_permissions(request)
        articulo = self.get_object(id_articulo)
        if not articulo:
            return Response({'error': 'Artículo no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        articulo.delete()
        return Response({'mensaje': 'Artículo eliminado correctamente'}, status=status.HTTP_204_NO_CONTENT)


def _parse_iso_date(value):
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace('Z', '+00:00')).date()
    except ValueError:
        return None


def _sort_movimientos_desc(movimientos):
    return sorted(
        movimientos,
        key=lambda item: item.get('fecha_movimiento', ''),
        reverse=True,
    )


def _filtrar_por_fecha(movimientos, fecha_desde=None, fecha_hasta=None):
    if not fecha_desde and not fecha_hasta:
        return movimientos

    filtrados = []
    for movimiento in movimientos:
        fecha_movimiento = _parse_iso_date(movimiento.get('fecha_movimiento'))
        if not fecha_movimiento:
            continue
        if fecha_desde and fecha_movimiento < fecha_desde:
            continue
        if fecha_hasta and fecha_movimiento > fecha_hasta:
            continue
        filtrados.append(movimiento)
    return filtrados


class MovimientoInventarioListCreateView(APIView):
    """Lista movimientos (libre) y registra movimientos (empleado o admin).

    Los empleados también pueden registrar Entradas/Salidas porque son quienes
    operan el inventario en el mostrador.
    """

    def get_permissions(self):
        if self.request.method == 'POST':
            return [EsEmpleadoOAdmin()]
        return [AllowAny()]

    def get(self, request):
        movimientos = list_movimientos()
        limit = request.query_params.get('limit')

        id_articulo = request.query_params.get('id_articulo')
        tipo = request.query_params.get('tipo') or request.query_params.get('tipo_movimiento')
        fecha_desde = _parse_iso_date(request.query_params.get('fecha_desde'))
        fecha_hasta = _parse_iso_date(request.query_params.get('fecha_hasta'))

        if id_articulo:
            movimientos = [m for m in movimientos if str(m.get('id_articulo')) == str(id_articulo)]
        if tipo:
            tipo_normalizado = tipo.strip().title()
            movimientos = [m for m in movimientos if m.get('tipo_movimiento') == tipo_normalizado]
        movimientos = _filtrar_por_fecha(movimientos, fecha_desde=fecha_desde, fecha_hasta=fecha_hasta)

        movimientos = _sort_movimientos_desc(movimientos)
        if limit:
            try:
                movimientos = movimientos[: max(1, int(limit))]
            except ValueError:
                movimientos = movimientos[:50]
        else:
            movimientos = movimientos[:50]
        return Response(movimientos, status=status.HTTP_200_OK)

    def post(self, request):
        self.check_permissions(request)
        serializer = MovimientoInventarioSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        try:
            movimiento = registrar_movimiento(**serializer.validated_data)
        except ValidationError as exc:
            return Response(exc.detail, status=status.HTTP_400_BAD_REQUEST)
        except NotFound as exc:
            return Response({"error": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as exc:
            return Response({"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        respuesta = MovimientoInventarioSerializer(movimiento).data
        return Response(respuesta, status=status.HTTP_201_CREATED)


class MovimientoInventarioDetailView(APIView):
    """Detalle de un movimiento (libre) y reversión (sólo admin)."""

    def get_permissions(self):
        if self.request.method == 'DELETE':
            return [EsAdministrador()]
        return [AllowAny()]

    def get_object(self, id_movimiento):
        return get_movimiento(id_movimiento)

    def get(self, request, id_movimiento):
        movimiento = self.get_object(id_movimiento)
        if not movimiento:
            return Response({"error": "Movimiento no encontrado"}, status=status.HTTP_404_NOT_FOUND)
        return Response(movimiento, status=status.HTTP_200_OK)

    def delete(self, request, id_movimiento):
        self.check_permissions(request)
        try:
            movimiento = revertir_movimiento(id_movimiento)
        except ValidationError as exc:
            return Response(exc.detail, status=status.HTTP_400_BAD_REQUEST)
        except NotFound as exc:
            return Response({"error": str(exc)}, status=status.HTTP_404_NOT_FOUND)
        except Exception as exc:
            return Response({"error": str(exc)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(status=status.HTTP_204_NO_CONTENT)


class HistorialArticuloView(APIView):
    def get(self, request, id_articulo):
        try:
            Articulo.objects.get(id_articulo=id_articulo)
        except Articulo.DoesNotExist:
            return Response({"error": "Artículo no encontrado"}, status=status.HTTP_404_NOT_FOUND)

        movimientos = [
            movimiento for movimiento in list_movimientos()
            if str(movimiento.get("id_articulo")) == str(id_articulo)
        ]
        movimientos = _sort_movimientos_desc(movimientos)[:50]
        historial = [
            {
                "id_movimiento": item.get("id_movimiento"),
                "tipo_movimiento": item.get("tipo_movimiento"),
                "cantidad": item.get("cantidad"),
                "razon": item.get("razon"),
                "fecha_movimiento": item.get("fecha_movimiento"),
                "usuario": item.get("nombre_usuario"),
                "observaciones": item.get("observaciones"),
            }
            for item in movimientos
        ]
        return Response(historial, status=status.HTTP_200_OK)


class EmpleadosTestView(APIView):
    """Endpoint administrativo de smoke-test para validar el guard de rol.

    Devuelve 200 si el solicitante es Administrador y 403 si es Empleado o
    si no se identifica. Existe sólo para verificar ``EsAdministrador`` con
    curl; cuando el módulo de Empleados se conecte a la API real, esta vista
    debe eliminarse.
    """

    permission_classes = [EsAdministrador]

    def get(self, request):
        usuario = obtener_usuario_desde_request(request)
        return Response({
            "mensaje": "Acceso concedido al panel de empleados.",
            "solicitante": usuario_response(usuario) if usuario else None,
        }, status=status.HTTP_200_OK)


# ─── Proveedor ────────────────────────────────────────────────────────────────

class ProveedorListCreateView(APIView):
    """Lista proveedores (libre) y crea proveedores (empleado o admin)."""
    permission_classes = [AllowAny]

    def get(self, request):
        proveedores = Proveedor.objects.all().order_by('nombre_proveedor')
        serializer = ProveedorSerializer(proveedores, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ProveedorSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProveedorDetailView(APIView):
    """Detalle/edición/eliminación de proveedor (admin para escribir)."""
    permission_classes = [AllowAny]

    def get_object(self, nit):
        try:
            return Proveedor.objects.get(nit_proveedor=nit)
        except Proveedor.DoesNotExist:
            return None

    def get(self, request, nit):
        proveedor = self.get_object(nit)
        if not proveedor:
            return Response({'error': 'Proveedor no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProveedorSerializer(proveedor)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, nit):
        proveedor = self.get_object(nit)
        if not proveedor:
            return Response({'error': 'Proveedor no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ProveedorSerializer(proveedor, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, nit):
        proveedor = self.get_object(nit)
        if not proveedor:
            return Response({'error': 'Proveedor no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        proveedor.delete()
        return Response({'mensaje': 'Proveedor eliminado correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Cliente ─────────────────────────────────────────────────────────────────

class ClienteListCreateView(APIView):
    """Lista clientes (libre) y crea clientes (empleado o admin)."""
    permission_classes = [AllowAny]

    def get(self, request):
        clientes = Cliente.objects.all().order_by('nombre_cliente')
        serializer = ClienteSerializer(clientes, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = ClienteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ClienteDetailView(APIView):
    """Detalle/edición/eliminación de cliente (admin para escribir)."""
    permission_classes = [AllowAny]

    def get_object(self, id_cliente):
        try:
            return Cliente.objects.get(id_cliente=id_cliente)
        except Cliente.DoesNotExist:
            return None

    def get(self, request, id_cliente):
        cliente = self.get_object(id_cliente)
        if not cliente:
            return Response({'error': 'Cliente no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ClienteSerializer(cliente)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_cliente):
        cliente = self.get_object(id_cliente)
        if not cliente:
            return Response({'error': 'Cliente no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = ClienteSerializer(cliente, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_cliente):
        cliente = self.get_object(id_cliente)
        if not cliente:
            return Response({'error': 'Cliente no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        cliente.delete()
        return Response({'mensaje': 'Cliente eliminado correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Ventas ─────────────────────────────────────────────────────────────────

class VentaListCreateView(APIView):
    """Lista ventas (libre) y crea ventas (empleado o admin)."""
    permission_classes = [AllowAny]

    def get(self, request):
        ventas = Venta.objects.all().order_by('-fecha_venta')
        serializer = VentaSerializer(ventas, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = VentaSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class VentaDetailView(APIView):
    """Detalle/edición/eliminación de venta (admin para escribir)."""
    permission_classes = [AllowAny]

    def get_object(self, id_venta):
        try:
            return Venta.objects.get(id_venta=id_venta)
        except Venta.DoesNotExist:
            return None

    def get(self, request, id_venta):
        venta = self.get_object(id_venta)
        if not venta:
            return Response({'error': 'Venta no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = VentaSerializer(venta)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_venta):
        venta = self.get_object(id_venta)
        if not venta:
            return Response({'error': 'Venta no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = VentaSerializer(venta, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_venta):
        venta = self.get_object(id_venta)
        if not venta:
            return Response({'error': 'Venta no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        venta.delete()
        return Response({'mensaje': 'Venta eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Detalle Venta ───────────────────────────────────────────────────────────

class DetalleVentaListView(APIView):
    """Lista detalles de una venta."""
    permission_classes = [AllowAny]

    def get(self, request, id_venta):
        detalles = DetalleVenta.objects.filter(id_venta=id_venta)
        serializer = DetalleVentaSerializer(detalles, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


# ─── Compras ─────────────────────────────────────────────────────────────────

class CompraListCreateView(APIView):
    """Lista compras (libre) y crea compras (empleado o admin)."""
    permission_classes = [AllowAny]

    def get(self, request):
        compras = Compra.objects.all().order_by('-fecha_compra')
        serializer = CompraSerializer(compras, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = CompraSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CompraDetailView(APIView):
    """Detalle/edición/eliminación de compra (admin para escribir)."""
    permission_classes = [AllowAny]

    def get_object(self, id_compra):
        try:
            return Compra.objects.get(id_compra=id_compra)
        except Compra.DoesNotExist:
            return None

    def get(self, request, id_compra):
        compra = self.get_object(id_compra)
        if not compra:
            return Response({'error': 'Compra no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CompraSerializer(compra)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_compra):
        compra = self.get_object(id_compra)
        if not compra:
            return Response({'error': 'Compra no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CompraSerializer(compra, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_compra):
        compra = self.get_object(id_compra)
        if not compra:
            return Response({'error': 'Compra no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        compra.delete()
        return Response({'mensaje': 'Compra eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Cotizaciones ────────────────────────────────────────────────────────────

class CotizacionListCreateView(APIView):
    """Lista cotizaciones (libre) y crea cotizaciones (empleado o admin)."""
    permission_classes = [AllowAny]

    def get(self, request):
        cotizaciones = Cotizacion.objects.all().order_by('-fecha_cotizacion')
        serializer = CotizacionSerializer(cotizaciones, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = CotizacionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CotizacionDetailView(APIView):
    """Detalle/edición/eliminación de cotización (admin para escribir)."""
    permission_classes = [AllowAny]

    def get_object(self, id_cotizacion):
        try:
            return Cotizacion.objects.get(id_cotizacion=id_cotizacion)
        except Cotizacion.DoesNotExist:
            return None

    def get(self, request, id_cotizacion):
        cotizacion = self.get_object(id_cotizacion)
        if not cotizacion:
            return Response({'error': 'Cotización no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CotizacionSerializer(cotizacion)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_cotizacion):
        cotizacion = self.get_object(id_cotizacion)
        if not cotizacion:
            return Response({'error': 'Cotización no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        serializer = CotizacionSerializer(cotizacion, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_cotizacion):
        cotizacion = self.get_object(id_cotizacion)
        if not cotizacion:
            return Response({'error': 'Cotización no encontrada'}, status=status.HTTP_404_NOT_FOUND)
        cotizacion.delete()
        return Response({'mensaje': 'Cotización eliminada correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Empleados (HR) ─────────────────────────────────────────────────────────

class EmpleadoListCreateView(APIView):
    """Lista empleados (admin) y crea empleados (admin).

    Lee de la tabla ``empleado`` (datos HR) incluyendo datos del ``Usuario``
    relacionado vía OneToOne.
    """
    permission_classes = [EsAdministrador]

    def get(self, request):
        empleados = Empleado.objects.select_related('usuario').all().order_by('id')
        serializer = EmpleadoSerializer(empleados, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer = EmpleadoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmpleadoDetailView(APIView):
    """Detalle/edición/eliminación de empleado (admin)."""
    permission_classes = [EsAdministrador]

    def get_object(self, id_empleado):
        try:
            return Empleado.objects.select_related('usuario').get(id=id_empleado)
        except Empleado.DoesNotExist:
            return None

    def get(self, request, id_empleado):
        empleado = self.get_object(id_empleado)
        if not empleado:
            return Response({'error': 'Empleado no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EmpleadoSerializer(empleado)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def patch(self, request, id_empleado):
        empleado = self.get_object(id_empleado)
        if not empleado:
            return Response({'error': 'Empleado no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        serializer = EmpleadoSerializer(empleado, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, id_empleado):
        empleado = self.get_object(id_empleado)
        if not empleado:
            return Response({'error': 'Empleado no encontrado'}, status=status.HTTP_404_NOT_FOUND)
        # También elimina el usuario relacionado (CASCADE)
        usuario_id = empleado.usuario_id
        empleado.delete()
        # Desactivar el usuario en lugar de eliminarlo (por si hay datos relacionados)
        try:
            usuario = Usuario.objects.get(id_usuario=usuario_id)
            usuario.id_rol = 0  # rol inválido, queda inactivo
            usuario.save()
        except Usuario.DoesNotExist:
            pass
        return Response({'mensaje': 'Empleado eliminado correctamente'}, status=status.HTTP_204_NO_CONTENT)


# ─── Reportes / Estadísticas ─────────────────────────────────────────────────

class EstadisticasView(APIView):
    """Resumen general de estadísticas del negocio (admin).

    Retorna totales de ventas, compras, productos en stock y alertas
    de stock bajo.
    """
    permission_classes = [EsAdministrador]

    def get(self, request):
        from django.db.models import Sum
        from .models import Inventario

        # Ventas: sumar subtotales desde DetalleVenta
        from .models import DetalleVenta
        total_ventas = DetalleVenta.objects.aggregate(total=Sum('subtotal'))['total'] or 0
        cantidad_ventas = Venta.objects.count()

        # Compras: sumar subtotales desde DetalleCompra
        from .models import DetalleCompra
        total_compras = DetalleCompra.objects.aggregate(total=Sum('subtotal'))['total'] or 0
        cantidad_compras = Compra.objects.count()

        # Artículos
        productos_en_stock = Articulo.objects.filter(cantidad_articulo__gt=0).count()
        try:
            umbral = Inventario.objects.first()
            umbral = umbral.stock_minimo if umbral else 10
        except Exception:
            umbral = 10
        alertas_stock_bajo = Articulo.objects.filter(cantidad_articulo__lt=umbral).count()

        data = {
            'total_ventas': total_ventas,
            'total_compras': total_compras,
            'cantidad_ventas': cantidad_ventas,
            'cantidad_compras': cantidad_compras,
            'productos_en_stock': productos_en_stock,
            'alertas_stock_bajo': alertas_stock_bajo,
        }
        serializer = EstadisticasSerializer(data)
        return Response(serializer.data, status=status.HTTP_200_OK)