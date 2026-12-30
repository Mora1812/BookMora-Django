from io import StringIO

from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Capitulo, Obra, Practica


class BookMoraTests(TestCase):
    def setUp(self):
        self.ana = self._usuario('ana')
        self.luis = self._usuario('luis')
        self.obra = Obra.objects.create(titulo='Prueba', descripcion='x', autor=self.ana)
        self.cap = Capitulo.objects.create(obra=self.obra, titulo='Uno', contenido='Hola')

    def _usuario(self, nombre):
        u = Practica(username=nombre, email=f'{nombre}@example.com')
        u.set_password('clave-de-prueba')
        u.save()
        return u

    def _entrar(self, nombre, clave='clave-de-prueba'):
        return self.client.post(reverse('login'), {'username': f'{nombre}@example.com', 'password': clave})

    def test_registro_guarda_hash_y_permite_entrar(self):
        self.client.post(reverse('formulario'), {'username': 'eva', 'email': 'eva@example.com', 'password': 'clave-de-prueba'})
        self.assertNotIn('clave-de-prueba', Practica.objects.get(username='eva').password)
        self.assertRedirects(self._entrar('eva'), reverse('dashboard'))

    def test_correo_repetido_no_se_registra(self):
        self.client.post(reverse('formulario'), {'username': 'otra', 'email': 'ana@example.com', 'password': 'x'})
        self.assertFalse(Practica.objects.filter(username='otra').exists())

    def test_clave_incorrecta(self):
        self.assertContains(self._entrar('ana', 'mala'), 'Correo o contraseña incorrectos')

    def test_paginas_privadas_piden_sesion(self):
        for ruta in ('dashboard', 'perfil', 'publicar'):
            self.assertRedirects(self.client.get(reverse(ruta)), reverse('login'))

    def test_paginas_publicas(self):
        for url in (reverse('inicio'), reverse('buscar') + '?q=Prueba', reverse('ver_obra', args=[self.obra.id]),
                    reverse('leer_capitulo', args=[self.obra.id, self.cap.id])):
            self.assertEqual(self.client.get(url).status_code, 200)

    def test_otra_persona_no_puede_editar_ni_borrar(self):
        self._entrar('luis')
        self.assertEqual(self.client.get(reverse('editar_obra', args=[self.obra.id])).status_code, 404)
        self.assertEqual(self.client.post(reverse('eliminar_obra', args=[self.obra.id])).status_code, 404)
        self.assertEqual(self.client.post(reverse('eliminar_capitulo', args=[self.cap.id])).status_code, 404)
        self.assertTrue(Obra.objects.filter(id=self.obra.id).exists())

    def test_autora_gestiona_su_obra(self):
        self._entrar('ana')
        for ruta in ('perfil', 'dashboard', 'publicar'):
            self.assertEqual(self.client.get(reverse(ruta)).status_code, 200)
        self.assertEqual(self.client.get(reverse('tabla_contenidos', args=[self.obra.id])).status_code, 200)
        self.assertEqual(self.client.get(reverse('eliminar_obra', args=[self.obra.id])).status_code, 405)
        self.client.post(reverse('publicar'), {'titulo': 'Nueva', 'descripcion': 'd'})
        self.client.post(reverse('escribir_contenido'), {'titulo_capitulo': 'I', 'contenido': 'c'})
        self.assertEqual(Capitulo.objects.filter(obra__titulo='Nueva').count(), 1)
        self.client.post(reverse('eliminar_obra', args=[self.obra.id]))
        self.assertFalse(Obra.objects.filter(id=self.obra.id).exists())

    def test_cargar_ejemplos_conserva_tildes_y_no_duplica(self):
        call_command('cargar_ejemplos', stdout=StringIO())
        call_command('cargar_ejemplos', stdout=StringIO())
        self.assertEqual(Obra.objects.filter(titulo='Crónicas de Sombras').count(), 1)
