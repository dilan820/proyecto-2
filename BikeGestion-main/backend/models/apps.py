from django.apps import AppConfig


class ModelsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'backend.models'

    def ready(self):
        """Aplica parches de compatibilidad al iniciar la app.

        Hay un bug conocido en ``mysql-connector-python==9.6.0`` combinado
        con ``Django==4.2.30``: ``DatabaseWrapper.display_name`` está
        decorada como ``@staticmethod`` pero Django 4.2 la llama como
        método de instancia. Esto rompe ``manage.py check`` cuando se
        ejecuta con ``databases=...`` (lo que hace ``manage.py test`` y
        ``migrate`` internamente).

        El parche redefine ``display_name`` como método de instancia que
        ignora el argumento ``alias``. Sólo afecta al proceso Python
        actual; no toca la BD ni el modelo de datos.
        """
        from mysql.connector.django import base as _mysql_base

        def _display_name_patched(self, alias=None):
            return "MySQL"

        _mysql_base.DatabaseWrapper.display_name = _display_name_patched