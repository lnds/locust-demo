# Locust Demo — Stress Testing de una BookStore

Ejemplo mínimo para aprender stress testing con [Locust](https://locust.io/).
Incluye una API Flask simple y dos perfiles de usuario para la prueba de carga.

## Requisitos

- Python 3.10+

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Levantar la aplicación

```bash
python app.py
```

La API queda en `http://localhost:3000`. Endpoints disponibles:

| Método | Ruta | Descripción |
|--------|------|-------------|
| GET | `/health` | Health check |
| GET | `/books` | Listar libros |
| GET | `/books/search?q=texto` | Buscar libros |
| GET | `/books/<id>` | Detalle de un libro |
| POST | `/login` | Login (JSON: `username`, `password`) |

## Ejecutar Locust

En otra terminal:

```bash
locust -f locustfile.py --host=http://localhost:3000
```

Abrir `http://localhost:8089` en el navegador. Configurar:

- **Number of users**: cuántos usuarios concurrentes simular (empezar con 10).
- **Ramp up**: cuántos usuarios agregar por segundo (empezar con 2).
- **Host**: `http://localhost:3000` (ya configurado).

## Perfiles de usuario

El `locustfile.py` define dos perfiles:

- **BookStoreUser**: usuario normal que navega, busca y hace login.
- **AggressiveUser**: simula un atacante haciendo fuerza bruta contra `/login` y escaneando endpoints inexistentes.

## Qué observar durante el test

- ¿A cuántos usuarios concurrentes el p95 de latencia se degrada?
- ¿El rate limiting funciona? (si lo implementas)
- ¿Los errores 401 se registran correctamente en los logs?
- ¿El servidor colapsa de golpe o degrada gradualmente?
