from django.contrib.auth.hashers import identify_hasher, make_password
from django.db import migrations


def proteger(apps, schema_editor):
    """Convierte en hash las contraseñas que se guardaron como texto."""
    Practica = apps.get_model('vistas', 'Practica')
    for usuario in Practica.objects.all():
        try:
            identify_hasher(usuario.password)
        except ValueError:
            usuario.password = make_password(usuario.password)
            usuario.save(update_fields=['password'])


class Migration(migrations.Migration):
    dependencies = [('vistas', '0006_capitulo')]
    operations = [migrations.RunPython(proteger, migrations.RunPython.noop)]
