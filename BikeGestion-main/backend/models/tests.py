from django.test import TestCase, TransactionTestCase
from django.urls import reverse
from rest_framework import status
from django.contrib.auth.hashers import make_password, check_password
from .models import Rol, Usuario, Articulo
from .permissions import (
    EsAdministrador,
    EsEmpleadoOAdmin,
    obtener_usuario_desde_request,
)


class EditarUsuarioTests(TestCase):
    def setUp(self):
        self.role_empleado = Rol.objects.create(id_rol=1, nombre_rol="Empleado", permisos="lectura,escritura")
        self.role_admin = Rol.objects.create(id_rol=2, nombre_rol="Administrador", permisos="todos")

        self.user = Usuario.objects.create(
            nombre_usuario="testuser",
            id_rol=1,
            telefono="1234567890",
            correo="test@example.com",
            contrasena=make_password("OldPassword123"),
            direccion="Calle Falsa 123"
        )
        self.admin_user = Usuario.objects.create(
            nombre_usuario="adminuser",
            id_rol=2,
            telefono="2222222222",
            correo="admin@example.com",
            contrasena=make_password("AdminPass123"),
            direccion="Calle Admin 456"
        )
        self.url = reverse('editar-usuario', kwargs={'id_usuario': self.user.id_usuario})

    def _body_with_solicitante(self, payload, id_solicitante):
        return {**payload, 'id_usuario': id_solicitante}

    def test_get_user_success(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['usuario']['nombre'], "testuser")
        self.assertEqual(response.data['usuario']['correo'], "test@example.com")

    def test_get_user_not_found(self):
        url_invalid = reverse('editar-usuario', kwargs={'id_usuario': 99999})
        response = self.client.get(url_invalid)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_update_personal_info(self):
        data = self._body_with_solicitante({
            "nombre_usuario": "updateduser",
            "telefono": "0987654321",
            "correo": "updated@example.com",
            "direccion": "Avenida Siempre Viva 742",
            "id_rol": 2
        }, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertEqual(self.user.nombre_usuario, "updateduser")
        self.assertEqual(self.user.telefono, "0987654321")
        self.assertEqual(self.user.correo, "updated@example.com")
        self.assertEqual(self.user.direccion, "Avenida Siempre Viva 742")
        self.assertEqual(self.user.id_rol, 2)

    def test_update_password_incorrect_current(self):
        data = self._body_with_solicitante({
            "contrasena_actual": "WrongOldPassword",
            "contrasena": "NewPassword123",
            "contrasena_confirmacion": "NewPassword123"
        }, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('contrasena_actual', response.data['errores'])

    def test_update_password_mismatched_confirm(self):
        data = self._body_with_solicitante({
            "contrasena_actual": "OldPassword123",
            "contrasena": "NewPassword123",
            "contrasena_confirmacion": "NewPassword999"
        }, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('contrasena_confirmacion', response.data['errores'])

    def test_update_password_weak(self):
        data = self._body_with_solicitante({
            "contrasena_actual": "OldPassword123",
            "contrasena": "weak",
            "contrasena_confirmacion": "weak"
        }, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('contrasena', response.data['errores'])

    def test_update_password_success(self):
        data = self._body_with_solicitante({
            "contrasena_actual": "OldPassword123",
            "contrasena": "NewPassword123",
            "contrasena_confirmacion": "NewPassword123"
        }, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.user.refresh_from_db()
        self.assertTrue(check_password("NewPassword123", self.user.contrasena))

    def test_unique_validation(self):
        Usuario.objects.create(
            nombre_usuario="otheruser",
            id_rol=1,
            telefono="1111111111",
            correo="other@example.com",
            contrasena=make_password("SomePassword123"),
            direccion="Calle 456"
        )
        data = self._body_with_solicitante({"nombre_usuario": "otheruser"}, self.user.id_usuario)
        response = self.client.patch(self.url, data=data, content_type='application/json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('nombre_usuario', response.data['errores'])


class EsAdministradorTests(TransactionTestCase):
    """Verifica ``EsAdministrador`` contra el endpoint ``/api/empleados-test/``."""

    def setUp(self):
        Rol.objects.create(id_rol=1, nombre_rol="Empleado", permisos="lectura,escritura")
        Rol.objects.create(id_rol=2, nombre_rol="Administrador", permisos="todos")
        self.admin = Usuario.objects.create(
            nombre_usuario="admin",
            id_rol=2,
            telefono="1111111111",
            correo="admin@test.com",
            contrasena=make_password("Admin12345"),
            direccion="Calle 1 #1",
        )
        self.empleado = Usuario.objects.create(
            nombre_usuario="empleado",
            id_rol=1,
            telefono="2222222222",
            correo="empleado@test.com",
            contrasena=make_password("Emple12345"),
            direccion="Calle 2 #2",
        )
        self.url = '/bikegestion/api/empleados-test/'

    def test_admin_puede_entrar(self):
        response = self.client.get(self.url, HTTP_X_USER_ID=str(self.admin.id_usuario))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['solicitante']['rol'], 2)

    def test_empleado_bloqueado(self):
        response = self.client.get(self.url, HTTP_X_USER_ID=str(self.empleado.id_usuario))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_sin_id_usuario_bloqueado(self):
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_id_usuario_inexistente_bloqueado(self):
        response = self.client.get(self.url, HTTP_X_USER_ID="99999")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_id_usuario_via_body_tambien_acepta_admin(self):
        response = self.client.get(
            self.url + f"?id_usuario={self.admin.id_usuario}",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)


class EsEmpleadoOAdminTests(TransactionTestCase):
    """Verifica ``EsEmpleadoOAdmin`` contra ``/api/movimientos/`` (POST)."""

    def setUp(self):
        Rol.objects.create(id_rol=1, nombre_rol="Empleado", permisos="lectura,escritura")
        Rol.objects.create(id_rol=2, nombre_rol="Administrador", permisos="todos")
        self.admin = Usuario.objects.create(
            nombre_usuario="admin2",
            id_rol=2,
            telefono="3333333333",
            correo="admin2@test.com",
            contrasena=make_password("Admin12345"),
            direccion="Calle A #1",
        )
        self.empleado = Usuario.objects.create(
            nombre_usuario="empleado2",
            id_rol=1,
            telefono="4444444444",
            correo="empleado2@test.com",
            contrasena=make_password("Emple12345"),
            direccion="Calle B #2",
        )
        # Articulo es ``managed = False`` -> la tabla no se crea en
        # ``test_bikegestion``. La creamos manualmente para los tests.
        self._crear_tabla_articulo()
        Articulo.objects.update_or_create(
            id_articulo=1,
            defaults={
                "id_inventario": 1,
                "nombre_articulo": "Articulo de prueba",
                "cantidad_articulo": 100,
                "descripcion_articulo": "Test",
                "tipo_articulo": "General",
                "material": "N/A",
                "color": "N/A",
                "tamano": "M",
                "precio_articulo": "10.00",
            },
        )
        self.url = '/bikegestion/api/movimientos/'

    @staticmethod
    def _crear_tabla_articulo():
        from django.db import connection
        with connection.cursor() as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS articulo (
                    id_articulo INT AUTO_INCREMENT PRIMARY KEY,
                    id_inventario INT NOT NULL,
                    nombre_articulo VARCHAR(100) NOT NULL,
                    cantidad_articulo INT NULL,
                    descripcion_articulo VARCHAR(150) NULL,
                    tipo_articulo VARCHAR(50) NULL,
                    material VARCHAR(50) NULL,
                    color VARCHAR(50) NULL,
                    `tamaño` VARCHAR(50) NULL,
                    precio_articulo DECIMAL(12,2) NOT NULL
                )
            """)

    def _payload_valido(self, id_usuario):
        return {
            "id_articulo": 1,
            "id_usuario": id_usuario,
            "tipo_movimiento": "Entrada",
            "cantidad": 1,
            "razon": "Compra",
            "observaciones": "test",
        }

    def test_empleado_puede_registrar_movimiento(self):
        response = self.client.post(
            self.url,
            data=self._payload_valido(self.empleado.id_usuario),
            content_type='application/json',
            HTTP_X_USER_ID=str(self.empleado.id_usuario),
        )
        self.assertNotEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_puede_registrar_movimiento(self):
        response = self.client.post(
            self.url,
            data=self._payload_valido(self.admin.id_usuario),
            content_type='application/json',
            HTTP_X_USER_ID=str(self.admin.id_usuario),
        )
        self.assertNotEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_sin_id_usuario_bloqueado_en_post(self):
        # Sin header ni id_usuario en body -> 403
        response = self.client.post(
            self.url,
            data={"id_articulo": 1, "tipo_movimiento": "Entrada", "cantidad": 1, "razon": "Compra"},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_id_usuario_inexistente_bloqueado_en_post(self):
        response = self.client.post(
            self.url,
            data=self._payload_valido(99999),
            content_type='application/json',
            HTTP_X_USER_ID="99999",
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)


class HelperObtenerUsuarioTests(TransactionTestCase):
    """Tests unitarios de ``obtener_usuario_desde_request``."""

    def setUp(self):
        Rol.objects.create(id_rol=2, nombre_rol="Administrador", permisos="todos")
        self.admin = Usuario.objects.create(
            nombre_usuario="helper_admin",
            id_rol=2,
            telefono="5555555555",
            correo="helper@test.com",
            contrasena=make_password("Admin12345"),
            direccion="Calle Helper",
        )

    def test_helper_header_tiene_prioridad(self):
        from rest_framework.test import APIRequestFactory
        from rest_framework.request import Request

        factory = APIRequestFactory()
        wsgi_request = factory.get('/ruta', HTTP_X_USER_ID=str(self.admin.id_usuario))
        request = Request(wsgi_request)
        usuario = obtener_usuario_desde_request(request)
        self.assertIsNotNone(usuario)
        self.assertEqual(usuario.id_usuario, self.admin.id_usuario)

    def test_helper_devuelve_none_sin_id(self):
        from rest_framework.test import APIRequestFactory
        from rest_framework.request import Request

        factory = APIRequestFactory()
        wsgi_request = factory.get('/ruta')
        request = Request(wsgi_request)
        usuario = obtener_usuario_desde_request(request)
        self.assertIsNone(usuario)

    def test_helper_devuelve_none_si_id_no_existe(self):
        from rest_framework.test import APIRequestFactory
        from rest_framework.request import Request

        factory = APIRequestFactory()
        wsgi_request = factory.get('/ruta', HTTP_X_USER_ID="123456")
        request = Request(wsgi_request)
        usuario = obtener_usuario_desde_request(request)
        self.assertIsNone(usuario)


class EditarUsuarioPermisosTests(TestCase):
    """Verifica la regla de permiso para edición de perfil."""

    def setUp(self):
        Rol.objects.create(id_rol=1, nombre_rol="Empleado", permisos="lectura,escritura")
        Rol.objects.create(id_rol=2, nombre_rol="Administrador", permisos="todos")
        self.empleado_a = Usuario.objects.create(
            nombre_usuario="empleadoA",
            id_rol=1,
            telefono="6666666666",
            correo="a@test.com",
            contrasena=make_password("Emple12345"),
            direccion="Calle A 1",
        )
        self.empleado_b = Usuario.objects.create(
            nombre_usuario="empleadoB",
            id_rol=1,
            telefono="7777777777",
            correo="b@test.com",
            contrasena=make_password("Emple12345"),
            direccion="Calle B 2",
        )
        self.admin = Usuario.objects.create(
            nombre_usuario="adminperm",
            id_rol=2,
            telefono="8888888888",
            correo="adminperm@test.com",
            contrasena=make_password("Admin12345"),
            direccion="Calle Admin 9",
        )

    def test_empleado_no_puede_editar_a_otro_empleado(self):
        url = reverse('editar-usuario', kwargs={'id_usuario': self.empleado_b.id_usuario})
        response = self.client.patch(
            url,
            data={"id_usuario": self.empleado_a.id_usuario, "telefono": "0000000000"},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_puede_editar_a_otro_usuario(self):
        url = reverse('editar-usuario', kwargs={'id_usuario': self.empleado_a.id_usuario})
        response = self.client.patch(
            url,
            data={"id_usuario": self.admin.id_usuario, "telefono": "9999999999"},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.empleado_a.refresh_from_db()
        self.assertEqual(self.empleado_a.telefono, "9999999999")

    def test_empleado_puede_editarse_a_si_mismo(self):
        url = reverse('editar-usuario', kwargs={'id_usuario': self.empleado_a.id_usuario})
        response = self.client.patch(
            url,
            data={"id_usuario": self.empleado_a.id_usuario, "telefono": "1234567890"},
            content_type='application/json',
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)