# Bitácora de Uso de Inteligencia Artificial (`prompts_ia.md`)

**Asignatura:** Programación Back End (TI3041)  
**Evaluación:** Sumativa Hito 4 - Proyecto Fudo REST  
**Herramienta Utilizada:** ChatGPT  
**Criterio Documentado:** 3.1.2 Autenticación y Seguridad (JWT)

---

## Registro de Interacción en Formato RTCF

### 1. Rol (Role)

Actúa como un Ingeniero Senior de Desarrollo Back-End especializado en Python, Django 5, Django REST Framework (DRF) y seguridad de APIs RESTful mediante JSON Web Tokens (SimpleJWT).

### 2. Tarea (Task)

Implementar y validar la capa de autenticación y autorización basada en tokens JWT para proteger las operaciones de mutación del sistema de cocina (`POST`, `PATCH` y `DELETE`), manteniendo el acceso público de solo lectura (`GET`) para el menú digital del cliente.

### 3. Contexto (Context)

Se está desarrollando el servidor Back-End en Django (`http://127.0.0.1:8000`) bajo un modelo de Desarrollo Guiado por Contrato para conectarse con un cliente Front-End en Vite (`http://localhost:5173`). Para cumplir con los requerimientos de seguridad del proyecto Fudo REST, se necesita:

- Registrar `rest_framework_simplejwt` en `INSTALLED_APPS` dentro de `FudoProject/settings.py` y definir `rest_framework_simplejwt.authentication.JWTAuthentication` en `DEFAULT_AUTHENTICATION_CLASSES` dentro de `REST_FRAMEWORK`.
- Exponer los endpoints oficiales `/api/token/` (`TokenObtainPairView`) y `/api/token/refresh/` (`TokenRefreshView`) en `FudoProject/urls.py` para emitir los tokens (`access` y `refresh`) y renovar el token de acceso.
- Configurar los permisos en `PlatoViewSet` (`menu/views.py`) utilizando `permission_classes = [IsAuthenticatedOrReadOnly]`, asegurando que cualquier intento de mutación sin autenticación válida mediante la cabecera `Authorization: Bearer <access_token>` sea bloqueado con código HTTP `401 Unauthorized`.

### 4. Formato (Format)

Entrega los bloques de código exactos y listos para integrar en los archivos `FudoProject/settings.py`, `FudoProject/urls.py` y `menu/views.py`, acompañados de una breve explicación técnica de cómo verificar el flujo de emisión de tokens y el bloqueo `401` mediante las herramientas de desarrollo del navegador.

---

## Resultado y Aplicación en el Proyecto

A partir de la respuesta generada por ChatGPT, se registró `rest_framework_simplejwt` en `INSTALLED_APPS` y se configuró `JWTAuthentication` mediante `DEFAULT_AUTHENTICATION_CLASSES` dentro de `REST_FRAMEWORK` en `FudoProject/settings.py`, utilizando los valores predeterminados de SimpleJWT.

Se enrutaron las vistas `TokenObtainPairView` y `TokenRefreshView` en el archivo principal `FudoProject/urls.py` y se aplicó el permiso `IsAuthenticatedOrReadOnly` en la clase `PlatoViewSet` de `menu/views.py`.

Esto permitió que el Front-End en Vite autenticara al superusuario correctamente, almacenara el token de acceso (`access`) y enviara la cabecera `Authorization: Bearer` de forma automática al crear platos, modificar su disponibilidad o eliminar registros en el Modo Cocina.