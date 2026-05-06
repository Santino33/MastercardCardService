# Mastercard Card Service

Servicio base en Python + FastAPI para consulta de tarjetas Mastercard.

## Incluye

- Endpoint `GET /health`
- Conexion a PostgreSQL por variables de entorno
- Tabla unica `mastercard_cards` creada al iniciar la app
- Orquestacion con Docker Compose (`app` + `db`)

## Estructura de datos

Tabla: `mastercard_cards`

- `id` (PK)
- `card_number`
- `user_id`
- `security_code`
- `expiration_date`
- `status`

## Variables de entorno

Copiar `.env.example` a `.env` y ajustar valores si es necesario.

## Ejecutar con Docker Compose

```bash
docker compose up --build -d
```

## Probar health

```bash
curl http://localhost:8000/health
```

Respuesta esperada:

```json
{"status":"ok"}
```

## Detener servicios

```bash
docker compose down
```
