from django.urls import path
from .views import (
    RegistrarUsuario,
    LoginUsuario,
    EditarUsuarioView,
    ArticuloListCreateView,
    ArticuloDetailView,
    MovimientoInventarioListCreateView,
    MovimientoInventarioDetailView,
    HistorialArticuloView,
    EmpleadosTestView,
    # Nuevas vistas
    ProveedorListCreateView,
    ProveedorDetailView,
    ClienteListCreateView,
    ClienteDetailView,
    VentaListCreateView,
    VentaDetailView,
    DetalleVentaListView,
    CompraListCreateView,
    CompraDetailView,
    CotizacionListCreateView,
    CotizacionDetailView,
    EmpleadoListCreateView,
    EmpleadoDetailView,
    EstadisticasView,
)

urlpatterns = [
    path('api/registrar/', RegistrarUsuario.as_view(), name='registrar-usuario'),
    path('api/login/', LoginUsuario.as_view(), name='login-usuario'),
    path('api/usuario/<int:id_usuario>/', EditarUsuarioView.as_view(), name='editar-usuario'),
    path('api/articulos/', ArticuloListCreateView.as_view(), name='articulo-list-create'),
    path('api/articulos/<int:id_articulo>/', ArticuloDetailView.as_view(), name='articulo-detail'),
    path('api/articulos/<int:id_articulo>/historial/', HistorialArticuloView.as_view(), name='historial-articulo'),
    path('api/movimientos/', MovimientoInventarioListCreateView.as_view(), name='movimiento-list-create'),
    path('api/movimientos/<int:id_movimiento>/', MovimientoInventarioDetailView.as_view(), name='movimiento-detail'),
    path('api/empleados-test/', EmpleadosTestView.as_view(), name='empleados-test'),
    # Proveedores
    path('api/proveedores/', ProveedorListCreateView.as_view(), name='proveedor-list-create'),
    path('api/proveedores/<int:nit>/', ProveedorDetailView.as_view(), name='proveedor-detail'),
    # Clientes
    path('api/clientes/', ClienteListCreateView.as_view(), name='cliente-list-create'),
    path('api/clientes/<int:id_cliente>/', ClienteDetailView.as_view(), name='cliente-detail'),
    # Ventas
    path('api/ventas/', VentaListCreateView.as_view(), name='venta-list-create'),
    path('api/ventas/<int:id_venta>/', VentaDetailView.as_view(), name='venta-detail'),
    path('api/ventas/<int:id_venta>/detalles/', DetalleVentaListView.as_view(), name='venta-detalles'),
    # Compras
    path('api/compras/', CompraListCreateView.as_view(), name='compra-list-create'),
    path('api/compras/<int:id_compra>/', CompraDetailView.as_view(), name='compra-detail'),
    # Cotizaciones
    path('api/cotizaciones/', CotizacionListCreateView.as_view(), name='cotizacion-list-create'),
    path('api/cotizaciones/<int:id_cotizacion>/', CotizacionDetailView.as_view(), name='cotizacion-detail'),
    # Empleados HR (admin)
    path('api/empleados/', EmpleadoListCreateView.as_view(), name='empleado-list-create'),
    path('api/empleados/<int:id_empleado>/', EmpleadoDetailView.as_view(), name='empleado-detail'),
    # Reportes
    path('api/estadisticas/', EstadisticasView.as_view(), name='estadisticas'),
]

