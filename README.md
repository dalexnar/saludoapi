# Saludo API

Proyecto básico de API con FastAPI y MariaDB, orquestado con Docker Compose.

## Estructura

- `backend/`: Código fuente de la API (FastAPI)
- `docker-compose.yml`: Definición de servicios (API + DB)

## Requisitos

- Docker
- Docker Compose

## Ejecución

1. Levantar los servicios:
   ```bash
   docker-compose up --build
   ```

2. Acceder a la documentación de la API:
   - http://localhost:8000/docs

## Desarrollo

La carpeta `backend` está montada como volumen, por lo que los cambios en el código se reflejarán automáticamente (hot-reload activado).
