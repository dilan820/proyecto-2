from django.db import models


class Usuario(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    id_rol = models.IntegerField()
    nombre_usuario = models.CharField(max_length=50)
    telefono = models.CharField(max_length=20)
    correo = models.EmailField(max_length=50)
    contrasena = models.CharField(max_length=255, db_column='contraseña')
    direccion = models.CharField(max_length=50)

    class Meta:
        db_table = 'usuario'

    def __str__(self):
        return self.nombre_usuario


class Rol(models.Model):
    id_rol = models.AutoField(primary_key=True)
    nombre_rol = models.CharField(max_length=50)
    permisos = models.CharField(max_length=50)

    class Meta:
        db_table = 'rol'

    def __str__(self):
        return self.nombre_rol


class Proveedor(models.Model):
    nit_proveedor = models.IntegerField(primary_key=True, db_column='NIT_Proveedor')
    nombre_proveedor = models.CharField(max_length=100)
    direccion = models.CharField(max_length=50, null=True, blank=True)
    telefono = models.CharField(max_length=20, null=True, blank=True)
    correo = models.CharField(max_length=50, null=True, blank=True)

    class Meta:
        db_table = 'proveedor'
        managed = False

    def __str__(self):
        return self.nombre_proveedor


class Cliente(models.Model):
    id_cliente = models.AutoField(primary_key=True)
    nombre_cliente = models.CharField(max_length=50)
    num_documento = models.CharField(max_length=20)
    telefono_cliente = models.CharField(max_length=20, null=True, blank=True)

    class Meta:
        db_table = 'cliente'
        managed = False

    def __str__(self):
        return self.nombre_cliente


class Inventario(models.Model):
    id_inventario = models.AutoField(primary_key=True)
    fecha_actualizacion = models.DateField()
    stock_maximo = models.IntegerField()
    stock_minimo = models.IntegerField()
    cantidad_actual = models.IntegerField()

    class Meta:
        db_table = 'inventario'
        managed = False

    def __str__(self):
        return f"Inventario {self.id_inventario}"


class Articulo(models.Model):
    id_articulo = models.AutoField(primary_key=True)
    id_inventario = models.IntegerField()
    nombre_articulo = models.CharField(max_length=100)
    cantidad_articulo = models.IntegerField(null=True, blank=True)
    descripcion_articulo = models.CharField(max_length=150, null=True, blank=True)
    tipo_articulo = models.CharField(max_length=50, null=True, blank=True)
    material = models.CharField(max_length=50, null=True, blank=True)
    color = models.CharField(max_length=50, null=True, blank=True)
    tamano = models.CharField(max_length=50, null=True, blank=True, db_column='tamaño')
    precio_articulo = models.DecimalField(max_digits=12, decimal_places=2)

    class Meta:
        db_table = 'articulo'
        managed = False

    def __str__(self):
        return self.nombre_articulo


class MovimientoInventario(models.Model):
    id_movimiento = models.AutoField(primary_key=True)
    id_articulo = models.IntegerField()
    id_usuario = models.IntegerField()
    tipo_movimiento = models.CharField(max_length=10)
    cantidad = models.IntegerField()
    razon = models.CharField(max_length=20)
    observaciones = models.TextField(null=True, blank=True)
    fecha_movimiento = models.DateTimeField()

    class Meta:
        db_table = 'movimiento_inventario'
        managed = False

    def __str__(self):
        return f"{self.tipo_movimiento} - Artículo {self.id_articulo} ({self.cantidad})"


class Venta(models.Model):
    id_venta = models.AutoField(primary_key=True)
    id_usuario = models.IntegerField(null=True, blank=True)
    id_cliente = models.IntegerField(null=True, blank=True)
    fecha_venta = models.DateField()
    estado_venta = models.CharField(
        max_length=10,
        choices=[('Pagada', 'Pagada'), ('Cancelada', 'Cancelada'), ('Proceso', 'Proceso')]
    )
    metodo_pago = models.CharField(
        max_length=20,
        choices=[('Tarjeta credito', 'Tarjeta crédito'), ('Debito', 'Débito'), ('transferencia', 'Transferencia')]
    )

    class Meta:
        db_table = 'venta'
        managed = False

    def __str__(self):
        return f"Venta {self.id_venta}"


class DetalleVenta(models.Model):
    id_detalleventa = models.AutoField(primary_key=True)
    id_venta = models.IntegerField()
    id_articulo = models.IntegerField()
    valor_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    cantidad_articulo = models.IntegerField()
    descuento_venta = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total_venta = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'detalle_venta'
        managed = False


class Compra(models.Model):
    id_compra = models.AutoField(primary_key=True)
    id_usuario = models.IntegerField(null=True, blank=True)
    nit_proveedor = models.IntegerField(null=True, blank=True)
    fecha_compra = models.DateField()
    estado_compra = models.CharField(
        max_length=20,
        choices=[('Entregado', 'Entregado'), ('Procesando', 'Procesando'), ('En espera de pago', 'En espera de pago')]
    )
    metodo_pago = models.CharField(
        max_length=20,
        choices=[('Tarjeta credito', 'Tarjeta crédito'), ('Debito', 'Débito'), ('transferencia', 'Transferencia')]
    )

    class Meta:
        db_table = 'compra'
        managed = False

    def __str__(self):
        return f"Compra {self.id_compra}"


class DetalleCompra(models.Model):
    id_detallecompra = models.AutoField(primary_key=True)
    id_compra = models.IntegerField()
    id_articulo = models.IntegerField()
    valor_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    cantidad_articulo = models.IntegerField()
    descuento_compra = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total_compra = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'detalle_compra'
        managed = False


class Cotizacion(models.Model):
    id_cotizacion = models.AutoField(primary_key=True)
    id_cliente = models.IntegerField(null=True, blank=True)
    id_usuario = models.IntegerField(null=True, blank=True)
    id_articulo = models.IntegerField()
    cantidad_articulo = models.IntegerField()
    fecha_cotizacion = models.DateField()
    valor_unitario = models.DecimalField(max_digits=12, decimal_places=2)
    total_cotizacion = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    class Meta:
        db_table = 'cotizacion'
        managed = False

    def __str__(self):
        return f"Cotización {self.id_cotizacion}"


class Empleado(models.Model):
    id = models.AutoField(primary_key=True)
    usuario = models.OneToOneField(Usuario, on_delete=models.CASCADE, to_field='id_usuario', db_column='usuario_id')
    tipo_documento = models.CharField(max_length=20, null=True, blank=True)
    numero_documento = models.CharField(max_length=20)
    fecha_nacimiento = models.DateField()
    estado_civil = models.CharField(max_length=20, null=True, blank=True)
    genero = models.CharField(max_length=10)
    cargo = models.CharField(max_length=100)
    departamento = models.CharField(max_length=100, null=True, blank=True)
    jefe_inmediato_id = models.IntegerField(null=True, blank=True)
    tipo_contrato = models.CharField(max_length=30)
    fecha_ingreso = models.DateField()
    fecha_retiro = models.DateField(null=True, blank=True)
    estado_activo = models.BooleanField(default=True)
    salario_base = models.DecimalField(max_digits=12, decimal_places=2)
    auxilio_transporte = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    bonificacion_fija = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    porcentaje_salud = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    porcentaje_pension = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    tiene_embargo = models.BooleanField(default=False)
    valor_embargo = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    banco_nomina = models.CharField(max_length=50, null=True, blank=True)
    tipo_cuenta = models.CharField(max_length=20, null=True, blank=True)
    numero_cuenta = models.CharField(max_length=30, null=True, blank=True)

    class Meta:
        db_table = 'empleado'
        managed = False

    def __str__(self):
        return f"Empleado {self.id} - {self.usuario.nombre_usuario if self.usuario else 'Sin usuario'}"


class Reporte(models.Model):
    id_reporte = models.AutoField(primary_key=True)
    id_articulo = models.IntegerField(null=True, blank=True)
    fecha_reporte = models.DateField()
    compras = models.CharField(max_length=50, null=True, blank=True)
    ventas = models.CharField(max_length=50, null=True, blank=True)
    rendimiento = models.CharField(max_length=50, null=True, blank=True)
    punto_reorden = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = 'reporte'
        managed = False

    def __str__(self):
        return f"Reporte {self.id_reporte}"
