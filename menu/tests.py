
from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status

from .models import CategoriaMenu, Plato, InfoRestaurante


class FudoAPITest(APITestCase):

    def setUp(self):

        # Usuario temporal para las pruebas
        self.usuario = User.objects.create_user(
            username='cocina_prueba',
            password='ClaveTemporalSoloTests2026!'
        )

        # Categoria activa
        self.categoria = CategoriaMenu.objects.create(
            nombre='Hamburguesas',
            icono='🍔',
            orden=1,
            activa=True
        )

        # Categoria inactiva
        CategoriaMenu.objects.create(
            nombre='Bebidas',
            icono='🥤',
            orden=2,
            activa=False
        )

        # Plato de prueba
        self.plato = Plato.objects.create(
            codigo='PLT-001',
            nombre='Hamburguesa clasica',
            descripcion='Plato de prueba',
            precio=6990,
            imagen='platos/hamburguesa.jpg',
            disponible=True,
            es_vegano=False,
            categoria=self.categoria
        )

        # Informacion del restaurante
        InfoRestaurante.objects.create(
            nombre_fantasia='Fudo de prueba',
            direccion='Direccion de prueba',
            telefono_reservas='000000000',
            horario_atencion='12:00 a 22:00',
            logo='logos/logo.png',
            abierto_ahora=True
        )

        # Datos para crear un nuevo plato
        self.datos = {
            'codigo': 'PLT-002',
            'nombre': 'Hamburguesa doble',
            'descripcion': 'Nuevo plato de prueba',
            'precio': 8990,
            'disponible': True,
            'es_vegano': False,
            'categoria': self.categoria.id
        }

        self.url_plato = f'/api/platos/{self.plato.id}/'

    # Metodo auxiliar para obtener un token
    def autenticar(self):
        respuesta = self.client.post(
            '/api/token/',
            {
                'username': 'cocina_prueba',
                'password': 'ClaveTemporalSoloTests2026!'
            },
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_200_OK
        )

        token = respuesta.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {token}'
        )

    # PRUEBAS DE LECTURA PUBLICA

    def test_obtener_restaurante(self):
        respuesta = self.client.get('/api/restaurante/')

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(
            respuesta.data['nombre_fantasia'],
            'Fudo de prueba'
        )
        self.assertTrue(respuesta.data['abierto_ahora'])

    def test_listar_categorias_activas(self):
        respuesta = self.client.get('/api/categorias/')

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)
        self.assertEqual(respuesta.data[0]['nombre'], 'Hamburguesas')

    def test_listar_platos(self):
        respuesta = self.client.get('/api/platos/')

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(len(respuesta.data), 1)
        self.assertEqual(
            respuesta.data[0]['categoria_nombre'],
            'Hamburguesas'
        )

    def test_detalle_plato(self):
        respuesta = self.client.get(self.url_plato)

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertEqual(respuesta.data['codigo'], 'PLT-001')

    def test_plato_inexistente(self):
        respuesta = self.client.get('/api/platos/999999/')

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_404_NOT_FOUND
        )

    # PRUEBAS DE AUTENTICACION JWT

    def test_login_correcto(self):
        respuesta = self.client.post(
            '/api/token/',
            {
                'username': 'cocina_prueba',
                'password': 'ClaveTemporalSoloTests2026!'
            },
            format='json'
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn('access', respuesta.data)
        self.assertIn('refresh', respuesta.data)

    def test_login_incorrecto(self):
        respuesta = self.client.post(
            '/api/token/',
            {
                'username': 'cocina_prueba',
                'password': 'incorrecta'
            },
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    def test_renovar_token(self):
        login = self.client.post(
            '/api/token/',
            {
                'username': 'cocina_prueba',
                'password': 'ClaveTemporalSoloTests2026!'
            },
            format='json'
        )

        respuesta = self.client.post(
            '/api/token/refresh/',
            {'refresh': login.data['refresh']},
            format='json'
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)
        self.assertIn('access', respuesta.data)

    def test_token_invalido(self):
        self.client.credentials(
            HTTP_AUTHORIZATION='Bearer token_invalido'
        )

        respuesta = self.client.post(
            '/api/platos/',
            self.datos,
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

    # PRUEBAS DE PERMISOS

    def test_crear_sin_token(self):
        respuesta = self.client.post(
            '/api/platos/',
            self.datos,
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

        self.assertEqual(Plato.objects.count(), 1)

    def test_modificar_sin_token(self):
        respuesta = self.client.patch(
            self.url_plato,
            {'disponible': False},
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

        self.plato.refresh_from_db()
        self.assertTrue(self.plato.disponible)

    def test_eliminar_sin_token(self):
        respuesta = self.client.delete(self.url_plato)

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )

        self.assertTrue(
            Plato.objects.filter(id=self.plato.id).exists()
        )

    # PRUEBAS CRUD AUTENTICADAS

    def test_crear_plato(self):
        self.autenticar()

        respuesta = self.client.post(
            '/api/platos/',
            self.datos,
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(Plato.objects.count(), 2)

    def test_modificar_plato(self):
        self.autenticar()

        respuesta = self.client.patch(
            self.url_plato,
            {
                'disponible': False,
                'precio': 7500
            },
            format='json'
        )

        self.assertEqual(respuesta.status_code, status.HTTP_200_OK)

        self.plato.refresh_from_db()

        self.assertFalse(self.plato.disponible)
        self.assertEqual(self.plato.precio, 7500)

    def test_eliminar_plato(self):
        self.autenticar()

        respuesta = self.client.delete(self.url_plato)

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Plato.objects.filter(id=self.plato.id).exists()
        )

    # PRUEBAS DE VALIDACIONES

    def test_precio_invalido(self):
        self.autenticar()

        for precio in [0, -1000]:
            self.datos['precio'] = precio

            respuesta = self.client.post(
                '/api/platos/',
                self.datos,
                format='json'
            )

            self.assertEqual(
                respuesta.status_code,
                status.HTTP_400_BAD_REQUEST
            )

            self.assertIn('precio', respuesta.data)

        self.assertEqual(Plato.objects.count(), 1)

    def test_codigo_reservado(self):
        self.autenticar()

        self.datos['codigo'] = 'PLT-002-TST'

        respuesta = self.client.post(
            '/api/platos/',
            self.datos,
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('codigo', respuesta.data)
        self.assertEqual(Plato.objects.count(), 1)

    def test_codigo_duplicado(self):
        self.autenticar()

        self.datos['codigo'] = 'PLT-001'

        respuesta = self.client.post(
            '/api/platos/',
            self.datos,
            format='json'
        )

        self.assertEqual(
            respuesta.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertIn('codigo', respuesta.data)

    # PRUEBA DE URL MULTIMEDIA

    def test_url_multimedia(self):
        plato = self.client.get(self.url_plato)
        restaurante = self.client.get('/api/restaurante/')

        self.assertEqual(
            plato.data['imagen'],
            'http://testserver/media/platos/hamburguesa.jpg'
        )

        self.assertEqual(
            restaurante.data['logo'],
            'http://testserver/media/logos/logo.png'
        )
