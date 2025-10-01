# Framework Performance Test

This project contains five *identical* applications built with different frameworks to measure performance differences:

- **Express.js Application** (`express-app/`)
- **Express.js Bun Application** (`express-app-bun/`)
- **Next.js Application** (`nextjs-app/`)
- **FastAPI Application** (`fastapi-app/`)
- **Starlette Application** (`starlette-app/`)
- **Quarkus Application** (`quarkus-app/`)

## TL;DR

- Run `./start_all_apps.sh` to start all applications.
- Run `./kill_all_apps.sh` to stop all applications.
- **Results are saved in `results/` directory.** Graphs are very useful otherwise it is an average of increase load run which does not make too much sense.
- Check `stress_test/README.md` for instructions on how to run the stress test.

### Quick results

- Add name loadtest to 1 400 RPS:
  - **Express.js**: 880 RPS
  - **Express.js Bun**: 1030 RPS
  - **Next.js**: 750 RPS
  - **FastAPI**: 180 RPS
  - **Starlette**: 180 RPS
  - **Quarkus**: 1 375 RPS (did not throttle)
    - With adjusted test maxed at 2 550 RPS (peak 2 900 with high latency)

## Findings

- By setting `UV_THREADPOOL_SIZE=1` does not make much difference (880 RPS vs 920 RPS).
- Quarkus is the fastest. However, it behaves the most unpredictably. In some tests it peaked at 1 800 RPS, in others it was at 400 RPS or stoped responding for POST but health endpoint still worked. (See, `results/quarkus-add-name-strange-behavior.html` vs `results/express-add-name-sequential-runs.html`)
  - Maybe MacOS with ARM chip is not the best for Quarkus?
  - Maybe JVM is behaving?
- Starlette and FastAPI have similar performance.
- Surprisingly, Next.js is not much slower than Express.js.

## Test environment

- MacBook Pro M2 Pro 32 GB RAM
- macOS Sequoia 15.6
- Colima with 4 CPU and 8 GB RAM

## Features

All applications provide identical functionality:
- POST `/api/names` - Create a new name with validation
- GET `/api/names` - Get all names
- GET `/api/names/[id]` - Get a specific name by ID

## Architecture

All applications use **3-layer architecture**:
1. **Presentation Layer** - Controllers and API routes
2. **Domain Layer** - Business logic and validation  
3. **Database Layer** - Repository pattern with ORM

### Technology Stack
- **Express.js**: TypeScript + Zod validation + Drizzle ORM
- **Express.js Bun**: TypeScript + Zod validation + Drizzle ORM
- **Next.js**: TypeScript + Zod validation + Drizzle ORM  
- **FastAPI**: Python + Pydantic validation + SQLAlchemy ORM
- **Starlette**: Python + Pydantic validation + SQLAlchemy ORM
- **Quarkus**: Java + Jakarta Bean Validation + Hibernate Reactive Panache

## Database Schema

The `names` table contains:
- `id` (serial, primary key)
- `name` (varchar, required)
- `birthdate` (varchar, YYYY-MM-DD format)
- `email` (varchar, email validation)
- `age` (integer, 0-150)
- `city` (varchar, required)
- `country` (varchar, required)
- `occupation` (varchar, required)
- `phone` (varchar, phone format validation)
- `isActive` (boolean, default true)
- `createdAt` (timestamp)
- `updatedAt` (timestamp)

## Prerequisites

- Node.js 24
- Python 3.13
- Docker & Docker Compose
- PostgreSQL (via Docker)

## Setup

- Have Bun, Node.js, Python, OpenJDK, Docker installed
- Run `./start_all_apps.sh` to start all applications.
- Run `./kill_all_apps.sh` to stop all applications.

## Single CPU Core Configuration

All applications are configured to use only **1 CPU core**:

- **Express.js**: Node.js cluster with 1 worker + `UV_THREADPOOL_SIZE=1`
- **Express.js Bun**: Bun cluster with 1 worker + `UV_THREADPOOL_SIZE=1`
- **Next.js**: `next.config.js` with `cpus: 1` + `UV_THREADPOOL_SIZE=1`
- **FastAPI**: Uvicorn with `workers=1` + uvloop event loop
- **Starlette**: Uvicorn with `workers=1` + uvloop event loop
- **Quarkus**: Vert.x with `quarkus.vertx.event-loops-pool-size=1` + `quarkus.vertx.worker-pool-size=1` + `quarkus.http.io-threads=1`

## Testing the API

### Create a Name (POST /api/names)

```bash
curl -X POST http://localhost:3000/api/names \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "birthdate": "1990-01-15", 
    "email": "john.doe@example.com",
    "age": 34,
    "city": "New York",
    "country": "USA",
    "occupation": "Software Engineer",
    "phone": "+1-555-123-4567",
    "isActive": true
  }'
```

**Expected Response:**
```json
{
  "id": 1
}
```

### Get All Names (GET /api/names)

```bash
curl http://localhost:3001/api/names
```

### Get Name by ID (GET /api/names/1)

```bash
curl http://localhost:3001/api/names/1
```

## Performance Testing

Go to `stress-test/` and follow the instructions to run the stress test `README.md`.


## Clean Up

To stop and remove the database:

```bash
docker-compose down -v
```


## Vibecoding notes

I used solely Cursor with Claude 4 Sonnet to write the code. 

I started with long descriptions of the application. 3 layers, async... and create 3 applications. Next.js, express.js, fastapi.

### Next.js and Express.js

- There were no issues with Next.js nor Express.js.
- The prompt itself was sufficient to write functional code. 
- Fastest to make POC.

### FastAPI

- FastAPI did not work out of the box.
- Also it created main.py and run.py files which were basically the same.
- I had to explicitly state using venv and not system python.
- After some reprompts and small manual edits I was able to get it working.

### Quarkus

- I told Cursor specifically to use Quarkus CLI to create the project.
- It created a project and basic scaffolding. However, it did not work.
- Fortunatelly, after many reprompts with errors, Cursor was able to fix it.
- I needed to explicitly state that it should not use quarkus dev mode but rather run the application.