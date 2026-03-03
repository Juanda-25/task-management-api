# 📋 API REST - Sistema de Gestión de Tareas

API REST desarrollada con Django y Django REST Framework para la gestión de tareas personales con autenticación JWT.

## 🚀 Tecnologías Utilizadas

- Python 3.14
- Django 5.0.1
- Django REST Framework 3.14.0
- Simple JWT 5.3.1
- SQLite

## 📋 Requisitos Previos

- Python 3.8 o superior
- pip
- Git

## 🔧 Instalación

### 1. Clonar el repositorio
```bash
git clone https://github.com/tu-usuario/task-management-api.git
cd task-management-api
```

### 2. Crear entorno virtual

**Windows:**
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Ejecutar migraciones
```bash
python manage.py migrate
```

### 5. Crear superusuario
```bash
python manage.py createsuperuser
```

### 6. Ejecutar el servidor
```bash
python manage.py runserver
```

La API estará disponible en: `http://127.0.0.1:8000/`

## 📚 Endpoints de la API

### 🔐 Autenticación

#### Registrar Usuario
```http
POST /api/register/
Content-Type: application/json

{
    "username": "usuario",
    "email": "usuario@ejemplo.com",
    "password": "contraseña123",
    "password2": "contraseña123"
}
```

#### Login
```http
POST /api/login/
Content-Type: application/json

{
    "username": "usuario",
    "password": "contraseña123"
}
```

#### Obtener Perfil
```http
GET /api/profile/
Authorization: Bearer {token}
```

### ✅ Gestión de Tareas

**Nota:** Todos los endpoints de tareas requieren autenticación.

#### Listar Tareas
```http
GET /api/tasks/
Authorization: Bearer {token}
```

#### Crear Tarea
```http
POST /api/tasks/
Authorization: Bearer {token}
Content-Type: application/json

{
    "titulo": "Nueva tarea",
    "descripcion": "Descripción de la tarea",
    "estado": false
}
```

#### Obtener Tarea Específica
```http
GET /api/tasks/{id}/
Authorization: Bearer {token}
```

#### Actualizar Tarea
```http
PUT /api/tasks/{id}/
Authorization: Bearer {token}
Content-Type: application/json

{
    "titulo": "Tarea actualizada",
    "descripcion": "Nueva descripción",
    "estado": true
}
```

#### Eliminar Tarea
```http
DELETE /api/tasks/{id}/
Authorization: Bearer {token}
```

#### Filtrar Tareas por Estado
```http
GET /api/tasks/?estado=true   # Completadas
GET /api/tasks/?estado=false  # Pendientes
```

## 🗂️ Estructura del Proyecto
```
task_management_api/
├── authentication/          # App de autenticación
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── tasks/                   # App de tareas
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── task_manager/           # Configuración del proyecto
│   ├── settings.py
│   └── urls.py
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🔑 Modelo de Datos

### Task (Tarea)
- `id` - Integer (PK)
- `titulo` - String (200 caracteres)
- `descripcion` - Text
- `estado` - Boolean (False=Pendiente, True=Completada)
- `fecha_creacion` - DateTime
- `usuario` - ForeignKey(User)

## 🛡️ Autenticación

La API utiliza JWT (JSON Web Tokens) para autenticación:

- **Access Token**: Válido por 2 horas
- **Refresh Token**: Válido por 1 día

## 🧪 Pruebas

Puedes probar la API usando:

- Navegador web (interfaz de Django REST Framework)
- Postman
- cURL
- Cualquier cliente HTTP

## 📝 Características

✅ CRUD completo de tareas  
✅ Autenticación JWT  
✅ Filtrado por estado  
✅ Paginación automática  
✅ Validaciones en serializers  
✅ Panel de administración de Django  
✅ Separación por usuario autenticado  

## 👨‍💻 Autor

Juan David Guevara Atencia

## 📄 Licencia

Este proyecto es de código abierto.
