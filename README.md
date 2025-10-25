# FastBooks — Proyecto de ejemplo

Repositorio de la aplicación FastBooks: un servicio backend en Spring Boot con un cliente Python de ejemplo.

## Estructura relevante

- `fastbooks/` — proyecto Maven con la aplicación Spring Boot.
  - `src/main/java/com/fastbooks/controller/` — controladores REST.
  - `src/main/resources/application.properties` — configuración de la aplicación.
- `fastbooks/cliente-python/` — cliente Python de ejemplo.
  - `client.py` — script cliente.
  - `requirements.txt` — dependencias Python.

## Resumen rápido

El backend expone una API REST para administrar libros, usuarios y préstamos.

Rutas principales (según los controladores):

- Libros: `/api/libros`
  - GET `/api/libros` — listar todos los libros
  - POST `/api/libros` — crear un libro
  - GET `/api/libros/{id}` — ver un libro
  - PUT `/api/libros/{id}` — actualizar un libro
  - DELETE `/api/libros/{id}` — eliminar un libro

- Usuarios: `/api/usuarios`
  - GET `/api/usuarios` — listar usuarios
  - POST `/api/usuarios` — crear usuario
  - GET `/api/usuarios/{id}` — obtener usuario
  - PUT `/api/usuarios/{id}` — actualizar usuario
  - DELETE `/api/usuarios/{id}` — eliminar usuario

- Préstamos: `/api/prestamos`
  - GET `/api/prestamos` — listar préstamos
  - POST `/api/prestamos` — crear préstamo (valida existencia de libro y usuario; marca libro como prestado)
  - GET `/api/prestamos/{id}` — obtener préstamo
  - PUT `/api/prestamos/{id}/devolver` — devolver préstamo (marca fecha de devolución y libera el libro)
  - DELETE `/api/prestamos/{id}` — eliminar préstamo

> Nota: las rutas y comportamiento fueron extraídos de los controladores en `src/main/java/com/fastbooks/controller`.

## Ejemplos de requests (JSON)

- Crear libro (POST `/api/libros`):

```json
{
  "titulo": "Cien años de soledad",
  "autor": "Gabriel García Márquez",
  "prestado": false
}
```

- Crear usuario (POST `/api/usuarios`):

```json
{
  "nombre": "María Pérez",
  "email": "maria@example.com"
}
```

- Crear préstamo (POST `/api/prestamos`):

```json
{
  "libro": { "id": 1 },
  "usuario": { "id": 1 },
  "fechaPrestamo": null,
  "fechaDevolucion": null
}
```

El backend asignará `fechaPrestamo` si se envía `null` y rechazará préstamos si el libro ya está prestado.

## Cómo ejecutar (Windows PowerShell)

1) Backend (Spring Boot)

Abrir PowerShell y ejecutar desde la carpeta `fastbooks`:

```powershell
cd .\fastbooks
.\mvnw.cmd spring-boot:run
```

Si tienes Maven instalado globalmente también puedes usar:

```powershell
mvn spring-boot:run
```

La aplicación por defecto corre en el puerto configurado en `application.properties` (si no se cambió, Spring Boot usa 8080).

2) Tests (Maven)

```powershell
cd .\fastbooks
.\mvnw.cmd test
```

3) Cliente Python

```powershell
cd .\fastbooks\cliente-python
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python client.py
```

El `client.py` contiene ejemplos de uso de la API; ajusta la URL del servidor si no corre en `http://localhost:8080`.

## Contrato mínimo (inputs/outputs)

- Inputs: JSON para crear/actualizar `Libro`, `Usuario`, `Prestamo`.
- Outputs: JSON con las entidades creadas/actualizadas o mensajes de error.

Errores comunes manejados por la API:
- Libro o Usuario no encontrado al crear un préstamo → 400 Bad Request con mensaje.
- Intentar prestar un libro ya prestado → 400 Bad Request con mensaje.



