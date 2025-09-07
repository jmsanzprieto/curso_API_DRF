# Little Lemon API Project 🍋

Este proyecto es una API RESTful desarrollada con Django y Django REST Framework para el restaurante Little Lemon. La API permite a diferentes roles de usuario (Gerentes, Equipo de Entrega y Clientes) interactuar con el sistema del restaurante para gestionar menús, pedidos y roles de usuario.

## 🛠️ Tecnologías y Herramientas

- **Django**: El framework web principal
- **Django REST Framework (DRF)**: Para construir la API REST
- **Djoser**: Para la autenticación de usuarios y gestión de tokens
- **Django-Extensions**: Para comandos adicionales de desarrollo como runscript
- **Django-Filter**: Para filtrado avanzado en los endpoints
- **pipenv**: Para la gestión de dependencias y el entorno virtual
- **Insomnia / Postman**: Para la depuración y prueba de los endpoints de la API

## 🚀 Cómo Empezar

Sigue estos pasos para configurar y ejecutar el proyecto en tu máquina local.

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd littlelemon-api-project
```

### 2. Configurar el entorno virtual

Usa pipenv para instalar las dependencias y activar el entorno virtual.

```bash
pipenv install django djangorestframework djoser django-extensions django-filter
pipenv shell
```

### 3. Configurar el proyecto

Asegúrate de que tus archivos `settings.py` y `urls.py` estén configurados como se describió durante el desarrollo del proyecto.

### 4. Ejecutar las migraciones

Crea las tablas de la base de datos a partir de los modelos definidos.

```bash
python manage.py makemigrations LittleLemonAPI
python manage.py migrate
```

### 5. Poblar la base de datos

Para probar la API con datos, ejecuta el script de siembra.

```bash
python manage.py runscript seed
```

### 6. Crear un superusuario

Crea un usuario administrador para acceder al panel de Django y gestionar los roles.

```bash
python manage.py createsuperuser
```

### 7. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

La API ahora estará disponible en `http://127.0.0.1:8000/`.

## 🔑 Autenticación y Roles de Usuario

La API utiliza autenticación basada en tokens. Todos los usuarios deben obtener un token de autenticación para acceder a la mayoría de los endpoints.

### Roles de Usuario

Hay tres roles de usuario principales:

- **Cliente**: Usuario por defecto. Puede ver menús, gestionar su carrito y ver sus propios pedidos
- **Gerente**: Tiene control total sobre la API. Puede gestionar menús, ver todos los pedidos y asignar roles
- **Equipo de Entrega**: Puede ver los pedidos que le han sido asignados y actualizar su estado

> **Nota**: Para asignar roles, el superusuario debe crear los grupos `Manager` y `Delivery Crew` en el panel de administración de Django.

## 📋 Endpoints de la API

A continuación se detallan los endpoints principales, su funcionalidad, método HTTP y requisitos de autenticación.

### Autenticación

- `POST /auth/users/`: Registro de un nuevo usuario
- `POST /auth/token/login/`: Obtener un token de autenticación
- `POST /auth/token/logout/`: Cerrar sesión

### Menús (`/api/menu-items/`)

| Método | URL | Funcionalidad | Permisos |
|--------|-----|---------------|----------|
| GET | `/api/menu-items/` | Lista todos los ítems del menú. Permite paginación, filtrado y ordenación | Autenticado |
| POST | `/api/menu-items/` | Crea un nuevo ítem del menú | Gerente |
| GET | `/api/menu-items/{pk}` | Obtiene un ítem específico del menú | Autenticado |
| PUT/PATCH | `/api/menu-items/{pk}` | Actualiza un ítem del menú | Gerente |
| DELETE | `/api/menu-items/{pk}` | Elimina un ítem del menú | Gerente |

### Carrito (`/api/cart/menu-items/`)

| Método | URL | Funcionalidad | Permisos |
|--------|-----|---------------|----------|
| GET | `/api/cart/menu-items/` | Lista todos los ítems en el carrito del usuario | Cliente |
| POST | `/api/cart/menu-items/` | Añade un ítem al carrito | Cliente |
| DELETE | `/api/cart/menu-items/delete/` | Vacía todo el carrito | Cliente |

### Pedidos (`/api/orders/`)

| Método | URL | Funcionalidad | Permisos |
|--------|-----|---------------|----------|
| GET | `/api/orders/` | **Cliente**: Lista sus propios pedidos<br>**Gerente**: Lista todos los pedidos<br>**Equipo de Entrega**: Lista sus pedidos asignados | Autenticado |
| POST | `/api/orders/` | Crea un pedido a partir del carrito | Cliente |
| GET | `/api/orders/{pk}` | Obtiene los detalles de un pedido específico | Autenticado |
| PATCH | `/api/orders/{pk}` | **Gerente**: Asigna un repartidor y/o actualiza el estado<br>**Equipo de Entrega**: Actualiza solo el estado | Gerente / Equipo de Entrega |
| DELETE | `/api/orders/{pk}` | Elimina un pedido | Gerente |

## 🔒 Throttling

Se ha implementado el throttling para prevenir el abuso de la API:

- **Usuarios autenticados**: 5 llamadas por minuto
- **Usuarios anónimos**: 5 llamadas por minuto

## 📝 Notas de Desarrollo

- El proyecto se construyó con vistas basadas en clases de DRF para la mayoría de los endpoints
- Los endpoints de gestión de grupos de usuarios (`/api/groups/...`) se implementaron con vistas basadas en funciones para una lógica más precisa
- Se usó el Router de DRF para generar las URL de los endpoints de pedidos de forma automática
- La paginación, filtrado y ordenación están activados globalmente para los endpoints de listado

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Consulta el archivo `LICENSE` para más detalles.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor, abre un issue primero para discutir los cambios que te gustaría realizar.

## 📞 Contacto

Para cualquier pregunta o sugerencia, no dudes en contactar al equipo de desarrollo.

---

*Desarrollado con ❤️ para Little Lemon Restaurant*