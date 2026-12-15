
# Fudo REST - Carta Digital Gastronómica

## Información del proyecto

- Estudiante: Akira Naipil
- Institución: INACAP
- Asignatura: Programación Back End
- Código de asignatura: TI3041
- Evaluación: Hito 4 - Unidad 3

## Descripción

Fudo REST es un sistema de carta digital gastronómica que permite consultar la información de un restaurante, visualizar las categorías del menú y acceder a los platos disponibles con sus respectivas fotografías, descripciones y precios.

El sistema cuenta con una arquitectura desacoplada, donde el frontend desarrollado con Vite consume una API REST implementada con Django y Django REST Framework.

Además, incorpora un modo cocina protegido mediante autenticación JWT, que permite a los usuarios autenticados agregar platos, modificar su disponibilidad y eliminar registros.

El backend fue desarrollado siguiendo los requerimientos de la Evaluación Sumativa 4 y tomando como referencia los contenidos y laboratorios del proyecto TecLab de la Unidad 3.

## Tecnologías utilizadas

### Backend

- Python
- Django 5.2
- Django REST Framework
- Django CORS Headers
- Django REST Framework SimpleJWT
- Pillow
- SQLite3

### Frontend

- HTML
- CSS
- JavaScript
- Vite
- Node.js

El frontend corresponde al repositorio proporcionado por el docente. No se realizaron modificaciones en su código visual ni en su lógica de funcionamiento.

## Funcionalidades principales

### Modo cliente

- Visualización de la información del restaurante.
- Visualización del logo, dirección, teléfono y horario.
- Indicador de restaurante abierto o cerrado.
- Consulta de categorías activas.
- Filtrado de platos por categoría.
- Visualización de fotografías y precios.
- Identificación de platos veganos.
- Identificación de platos disponibles y agotados.

### Modo cocina

- Inicio de sesión mediante JWT.
- Creación de platos.
- Carga de fotografías.
- Actualización de disponibilidad.
- Modificación de información mediante la API.
- Eliminación de platos.
- Cierre de sesión.

### Panel administrativo

Django Admin permite administrar la información del restaurante, las categorías, los platos y los usuarios del sistema.

## Arquitectura del sistema

El proyecto utiliza dos servidores locales que funcionan simultáneamente:

| Componente | Dirección |
|---|---|
| Frontend Vite | http://localhost:5173 |
| Backend Django | http://127.0.0.1:8000 |
| Django Admin | http://127.0.0.1:8000/admin/ |
| API REST | http://127.0.0.1:8000/api/ |

La comunicación entre el frontend y el backend se realiza mediante solicitudes HTTP y respuestas en formato JSON.

Los archivos multimedia se almacenan en la carpeta media y son entregados mediante URL generadas por Django REST Framework.

## Modelos de datos

### CategoriaMenu

Representa las categorías de la carta digital.

Campos principales:

- nombre
- icono
- orden
- activa

### Plato

Representa los platos pertenecientes a una categoría.

Campos principales:

- codigo
- nombre
- descripcion
- precio
- imagen
- disponible
- es_vegano
- categoria

La relación entre CategoriaMenu y Plato es de uno a muchos, implementada mediante ForeignKey, on_delete=models.CASCADE y related_name='platos'.

### InfoRestaurante

Modelo independiente que contiene la información institucional del restaurante.

Campos principales:

- nombre_fantasia
- direccion
- telefono_reservas
- horario_atencion
- logo
- abierto_ahora

## Instalación del backend

### 1. Descargar el repositorio

Clonar o descargar este repositorio de GitHub y abrir su carpeta principal en Visual Studio Code.

### 2. Crear el entorno virtual

```cmd
python -m venv .venv
```

### 3. Activar el entorno virtual en Windows (CMD)

```cmd
.venv\Scripts\activate.bat
```

### 4. Instalar las dependencias

```cmd
python -m pip install -r requirements.txt
```

### 5. Configurar la clave de desarrollo

Generar una clave secreta local:

```cmd
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiar la clave generada y definirla en la terminal:

```cmd
set "DJANGO_SECRET_KEY=CLAVE_GENERADA"
```

Esta variable debe estar disponible en la terminal donde se ejecuta Django. No publicar su valor en GitHub.

### 6. Aplicar las migraciones

```cmd
python manage.py migrate
```

Si la base de datos poblada se entrega por separado, colocar el archivo db.sqlite3 en la carpeta principal del backend antes de ejecutar las migraciones.


### Cargar los datos iniciales

Si se está utilizando una base de datos nueva y vacía, ejecutar:

```cmd
python manage.py loaddata datos_iniciales.json
```

Este archivo contiene la información del restaurante, las categorías y los platos.

Las fotografías y el logo se encuentran en la carpeta media.

No se incluyen usuarios ni credenciales en los datos iniciales. El superusuario debe crearse localmente mediante createsuperuser.


### 7. Crear un superusuario

```cmd
python manage.py createsuperuser
```

Ingresar un nombre de usuario y una contraseña exclusiva para el proyecto.

Este usuario permitirá acceder a Django Admin y al modo cocina.

### 8. Ejecutar el backend

```cmd
python manage.py runserver
```

El servidor estará disponible en:

http://127.0.0.1:8000

## Instalación del frontend

En una segunda terminal, clonar el repositorio entregado por el docente:

```cmd
git clone https://github.com/ematias10/fudo-frontend-vite.git
cd fudo-frontend-vite
```

Instalar las dependencias:

```cmd
npm install
```

Crear o comprobar el archivo .env con la siguiente configuración:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Si existe un archivo .env.example, puede copiarse mediante:

```cmd
copy .env.example .env
```

Ejecutar Vite:

```cmd
npm run dev
```

Abrir la aplicación en:

http://localhost:5173

Para el funcionamiento completo del sistema, ambos servidores deben permanecer ejecutándose simultáneamente.

## Endpoints de la API

### Endpoints públicos

| Método | Endpoint | Descripción | Respuesta |
|---|---|---|---|
| GET | /api/restaurante/ | Obtener información del restaurante | 200 OK |
| GET | /api/categorias/ | Listar categorías activas | 200 OK |
| GET | /api/platos/ | Listar platos | 200 OK |
| GET | /api/platos/ID/ | Consultar un plato específico | 200 OK |

### Endpoints de autenticación

| Método | Endpoint | Descripción |
|---|---|---|
| POST | /api/token/ | Obtener access token y refresh token |
| POST | /api/token/refresh/ | Obtener un nuevo access token |

### Endpoints protegidos

| Método | Endpoint | Descripción | Respuesta |
|---|---|---|---|
| POST | /api/platos/ | Crear un plato | 201 Created |
| PUT | /api/platos/ID/ | Actualizar un plato completamente | 200 OK |
| PATCH | /api/platos/ID/ | Actualizar parcialmente un plato | 200 OK |
| DELETE | /api/platos/ID/ | Eliminar un plato | 204 No Content |

Las operaciones protegidas requieren un access token válido.

## Autenticación y seguridad JWT

El sistema utiliza Django REST Framework SimpleJWT.

Para obtener los tokens se realiza una solicitud POST a:

/api/token/

Ejemplo de datos enviados:

```json
{
    "username": "usuario",
    "password": "contraseña"
}
```

La respuesta contiene:

```json
{
    "access": "access_token",
    "refresh": "refresh_token"
}
```

Para realizar operaciones protegidas se debe incluir la siguiente cabecera HTTP:

```text
Authorization: Bearer ACCESS_TOKEN
```

El permiso IsAuthenticatedOrReadOnly permite que cualquier cliente consulte la carta, pero restringe las operaciones de creación, modificación y eliminación a usuarios autenticados.

Las solicitudes de escritura sin autenticación reciben una respuesta 401 Unauthorized.

## Configuración CORS

El backend autoriza exclusivamente los siguientes orígenes mediante CORS_ALLOWED_ORIGINS:

- http://localhost:5173
- http://127.0.0.1:5173

CorsMiddleware se encuentra registrado en la primera posición de MIDDLEWARE.

## Validaciones de negocio

El serializador PlatoSerializer incorpora las siguientes validaciones:

- El precio debe ser mayor a cero.
- El código del plato debe ser único.
- El código no puede finalizar en -TST.
- La categoría debe corresponder a un registro existente.

El código reservado genera el siguiente mensaje:

Codigo reservado para pruebas internas

Los datos inválidos generan una respuesta 400 Bad Request.

## Soporte multimedia

El sistema utiliza ImageField y Pillow para almacenar las fotografías de los platos y el logo del restaurante.

Los archivos se encuentran organizados en:

- media/platos/
- media/logos/

La API devuelve URL absolutas para que el frontend pueda visualizar las imágenes.

## Pruebas funcionales

Se desarrollaron 19 pruebas automatizadas mediante APITestCase de Django REST Framework.

Las pruebas comprueban:

- Consulta pública del restaurante.
- Listado de categorías activas.
- Listado y detalle de platos.
- Obtención y renovación de tokens JWT.
- Rechazo de credenciales y tokens inválidos.
- Protección de operaciones sin autenticación.
- Creación, modificación y eliminación de platos.
- Validación de precios negativos y cero.
- Validación de códigos duplicados y reservados.
- Generación de URL absolutas de imágenes y logo.

Para ejecutar las pruebas:

```cmd
python manage.py test menu --verbosity=2
```

Las pruebas utilizan una base de datos temporal independiente de los registros habituales del restaurante.

## Códigos HTTP utilizados

| Código | Significado |
|---|---|
| 200 | Solicitud exitosa |
| 201 | Registro creado |
| 204 | Registro eliminado sin contenido de respuesta |
| 400 | Datos inválidos |
| 401 | Autenticación requerida o inválida |
| 404 | Recurso no encontrado |

## Estructura del proyecto

```text
fudo-backend/
├── FudoProject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── menu/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── serializers.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── media/
│   ├── logos/
│   └── platos/
├── .gitignore
├── manage.py
├── requirements.txt
├── prompts_ia.md
└── README.md
```

El archivo db.sqlite3 contiene la base de datos local del proyecto.

El entorno virtual .venv se genera localmente y no se incluye en el repositorio.

## Uso de inteligencia artificial

Durante el desarrollo se utilizó ChatGPT como herramienta de apoyo para comprender los contenidos de la Unidad 3, organizar el proyecto, implementar el backend y revisar las pruebas funcionales.

Las solicitudes realizadas y sus objetivos se documentan en el archivo prompts_ia.md utilizando el formato RTCF.

## Referencias

- Material de la Unidad 3 - Programación Back End, INACAP.
- Proyecto TecLab proporcionado por el docente.
- Laboratorios 27, 28 y 29 de la asignatura TI3041.
- Guía oficial de Evaluación Sumativa 4 - Fudo REST.
- Documentación de Django: https://docs.djangoproject.com/
- Documentación de Django REST Framework: https://www.django-rest-framework.org/
- Documentación de SimpleJWT: https://django-rest-framework-simplejwt.readthedocs.io/

## Autor

Akira Naipil

Proyecto académico desarrollado para la asignatura Programación Back End de INACAP.
