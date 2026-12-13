# Indestream API RESTful

API RESTful desarrollada con **Python, Django y Django REST Framework**, integrada con **MariaDB/MySQL** y autenticación mediante **JWT (JSON Web Tokens)**.

## 1. Presentación de la Empresa y Problemática
**Indestream** es una plataforma digital enfocada en la distribución y venta de música independiente. Anteriormente, el catálogo de canciones y la gestión de pedidos operaban únicamente mediante vistas web tradicionales acopladas al servidor. Para permitir la integración con aplicaciones móviles y clientes externos de forma escalable y sin estado (*stateless*), se migró la lógica de negocio hacia una arquitectura **API RESTful**.

## 2. Requisitos e Instalación
1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Crear y activar el entorno virtual:
   - `python -m venv venv`
   - `venv\Scripts\activate`
3. Instalar dependencias:
   - `pip install django djangorestframework djangorestframework-simplejwt mysqlclient pillow`
4. Crear la base de datos `indestream_api_db` en MySQL/MariaDB y verificar credenciales en `indestream_project/settings.py`.
5. Ejecutar migraciones y crear superusuario:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
   - `python manage.py createsuperuser`
6. Iniciar el servidor de desarrollo:
   - `python manage.py runserver`

## 3. Documentación de Endpoints

| Método | Endpoint | Descripción | Autenticación |
| :--- | :--- | :--- | :--- |
| `POST` | `/api/token/` | Obtiene el par de tokens JWT (`access` y `refresh`). | Pública |
| `POST` | `/api/token/refresh/` | Renueva el token de acceso expirado. | Pública |
| `GET` | `/api/canciones/` | Lista todas las canciones del catálogo. | Pública (Solo lectura) |
| `POST` | `/api/canciones/` | Crea una nueva canción (soporta subida de imagen `portada` vía `multipart/form-data`). | Requiere Bearer Token |
| `GET` | `/api/canciones/{id}/` | Obtiene el detalle de una canción específica. | Pública (Solo lectura) |
| `PUT` | `/api/canciones/{id}/` | Actualiza los datos de una canción existente. | Requiere Bearer Token |
| `DELETE` | `/api/canciones/{id}/` | Elimina una canción del catálogo. | Requiere Bearer Token |
| `GET` | `/api/pedidos/` | Lista todos los pedidos registrados. | Pública (Solo lectura) |
| `POST` | `/api/pedidos/` | Registra un nuevo pedido asociado a una canción. | Requiere Bearer Token |
| `GET` | `/api/pedidos/{id}/` | Obtiene el detalle de un pedido. | Pública (Solo lectura) |
| `PUT` | `/api/pedidos/{id}/` | Actualiza un pedido existente. | Requiere Bearer Token |
| `DELETE` | `/api/pedidos/{id}/` | Elimina un pedido. | Requiere Bearer Token |