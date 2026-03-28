# TravelPulse

Search & Itinerary Platform — FastAPI · React · PostgreSQL · DynamoDB · Redis · AWS ECS

## Architecture

```
+--------------+     +------------------------------------------+
|   React UI   |---->|           FastAPI Backend                |
|  (Vite/JSX)  |     |  /api/v1/search  /itineraries  /users    |
+--------------+     +----------+------------------+------------+
                                |                  |
                       +--------+--------+  +------+---------+
                       |   Redis         |  | PostgreSQL     |
                       |  (cache)        |  | (users,        |
                       |  TTL: 2-5m      |  |  itineraries)  |
                       +-----------------+  +----------------+
                                |
                       +--------+--------+
                       |  DynamoDB       |
                       |  (pricing)      |
                       +-----------------+
```

## Key Design Decisions

| Concern | Decision | Why |
|---|---|---|
| Search caching | Redis, 2-min TTL | Absorbs 10K+ concurrent duplicate queries |
| Itinerary storage | PostgreSQL (normalized) | ACID guarantees, relational joins for legs |
| Pricing storage | DynamoDB | High-throughput point reads, route#date PK |
| Deployment | AWS ECS Fargate | No servers to manage, scales per service |
| Latency target | p99 < 300ms | Achieved via async FastAPI + Redis cache hit |

## Quick Start

### Local (Docker Compose)
```bash
cd infrastructure
docker compose up -d
```

Services:
- API: http://localhost:8000 · Docs: http://localhost:8000/docs
- Frontend: http://localhost:3000
- DynamoDB Local: http://localhost:8001

### Backend only
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Run Tests
```bash
cd backend
pytest
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## API Endpoints

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | /api/v1/search/flights | — | Search flights (Redis-cached) |
| POST | /api/v1/users/register | — | Register user |
| POST | /api/v1/users/login | — | Login, returns JWT |
| GET | /api/v1/itineraries/ | JWT | List user itineraries |
| POST | /api/v1/itineraries/ | JWT | Create itinerary |
| GET | /api/v1/itineraries/{id} | JWT | Get itinerary |
| DELETE | /api/v1/itineraries/{id} | JWT | Delete itinerary |
| GET | /health | — | Health check |

## Performance

- **Caching**: Search results cached 2 min in Redis; pricing cached 5 min
- **Connection pooling**: SQLAlchemy async pool (20 base + 40 overflow)
- **Redis pool**: 100 max connections, allkeys-lru eviction
- **ECS**: 4 uvicorn workers per container, horizontal scaling via ECS service

## AWS ECS Deployment

Task definitions are in `infrastructure/ecs/`. Update `ACCOUNT_ID` and endpoint placeholders, then:

```bash
aws ecs register-task-definition --cli-input-json file://infrastructure/ecs/task-definition-backend.json
aws ecs register-task-definition --cli-input-json file://infrastructure/ecs/task-definition-frontend.json
```

## Testing

- **pytest**: `cd backend && pytest` — covers search, cache, itinerary service
- **Postman**: Import `postman/TravelPulse.postman_collection.json` for end-to-end API testing

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| POSTGRES_HOST | localhost | PostgreSQL host |
| POSTGRES_PASSWORD | postgres | DB password |
| REDIS_HOST | localhost | Redis host |
| REDIS_PASSWORD | — | Redis auth (optional) |
| DYNAMODB_ENDPOINT_URL | — | Override for local DynamoDB |
| SECRET_KEY | CHANGE_ME | JWT signing key |
| AWS_REGION | us-east-1 | AWS region |
