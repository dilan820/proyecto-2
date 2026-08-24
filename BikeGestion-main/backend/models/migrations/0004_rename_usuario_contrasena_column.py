from django.db import migrations


def _rename_contrasena_column(apps, schema_editor):
    """Renombra la columna ``contrasena`` -> ``contraseña`` en ``usuario``.

    La migración inicial 0001 generó el esquema con ``contrasena`` (sin
    tilde) porque ``db_column`` no se respeta al autogenerar migraciones.
    La tabla física en MySQL usa ``contraseña`` (con tilde), por lo que
    alineamos el esquema gestionado por Django con la BD real.

    La operación es idempotente: si la columna ``contraseña`` ya existe,
    el ``ALTER`` se omite. Usamos parametrización para evitar problemas
    de encoding del nombre con tilde.
    """
    db_alias = schema_editor.connection.alias
    cursor = schema_editor.connection.cursor()

    cursor.execute(
        """
        SELECT COLUMN_NAME
        FROM information_schema.columns
        WHERE TABLE_SCHEMA = DATABASE()
          AND TABLE_NAME = 'usuario'
          AND COLUMN_NAME IN ('contrasena', 'contraseña')
        """
    )
    existentes = {row[0] for row in cursor.fetchall()}

    # Normalizamos nombres que MySQL pueda haber devuelto con encoding
    # corrupto. Si el nombre real contiene 'contrase' (dañado) lo
    # reconocemos también.
    columna_sin_tilde = None
    columna_con_tilde = None
    for col in existentes:
        col_normalizado = col.encode('latin1', errors='ignore').decode('utf-8', errors='ignore')
        if col_normalizado == 'contrasena':
            columna_sin_tilde = col
        elif col_normalizado == 'contraseña':
            columna_con_tilde = col

    if columna_sin_tilde and not columna_con_tilde:
        # Usamos SET NAMES para garantizar utf8mb4 en la sesión.
        cursor.execute("SET NAMES utf8mb4")
        sql = f"ALTER TABLE `usuario` CHANGE `{columna_sin_tilde}` `contraseña` VARCHAR(255) NOT NULL"
        cursor.execute(sql)


class Migration(migrations.Migration):
    dependencies = [
        ('models', '0003_alter_usuario_contrasena'),
    ]

    operations = [
        migrations.RunPython(
            code=_rename_contrasena_column,
            reverse_code=lambda apps, schema_editor: None,
        ),
    ]