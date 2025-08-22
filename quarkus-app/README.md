# Quarkus Speedtest Application

This is a Quarkus application built with reactive programming, providing the same functionality as the Express.js and other framework applications for performance comparison.

## Features

- **Reactive Programming**: Built with Quarkus reactive extensions
- **3-Layer Architecture**: Presentation, Domain, and Database layers
- **PostgreSQL Database**: Using Hibernate Reactive with Panache
- **Bean Validation**: Request validation with Jakarta Bean Validation
- **Single CPU Core**: Configured for performance testing (event-loops-pool-size=1)
- **Health Checks**: Built-in health endpoint monitoring

## API Endpoints

All endpoints provide identical functionality to the Express.js application:

- `POST /api/names` - Create a new name with validation
- `GET /api/names` - Get all names
- `GET /api/names/{id}` - Get a specific name by ID
- `GET /health` - Health check endpoint

## Architecture

### 3-Layer Architecture

1. **Presentation Layer** (`com.speedtest.presentation.controller`)
   - `NameController` - REST API endpoints
   - `HealthController` - Health check endpoint
   - `GlobalExceptionHandler` - Exception handling and validation errors

2. **Domain Layer** (`com.speedtest.domain`)
   - `NameService` - Business logic
   - `CreateNameRequest` - Request DTO with validation
   - `NameResponse` - Response DTO
   - `CreateNameResponse` - Create response DTO

3. **Database Layer** (`com.speedtest.database`)
   - `Name` - JPA Entity with validation annotations
   - `NameRepository` - Data access layer using Panache

## Technology Stack

- **Quarkus 3.25.4** - Reactive framework
- **Hibernate Reactive Panache** - ORM with reactive support
- **PostgreSQL Reactive Client** - Database connectivity
- **Jakarta Bean Validation** - Request validation
- **RESTEasy Reactive** - REST endpoints
- **SmallRye Health** - Health checks
- **Java 21** - Programming language

## Database Schema

The application uses the same PostgreSQL database schema as other applications:

```sql
CREATE TABLE names (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    birthdate VARCHAR(10) NOT NULL, -- YYYY-MM-DD format
    email VARCHAR(255) NOT NULL,
    age INTEGER NOT NULL,
    city VARCHAR(50) NOT NULL,
    country VARCHAR(50) NOT NULL,
    occupation VARCHAR(100) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    is_active BOOLEAN NOT NULL DEFAULT true,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

## Prerequisites

- Java 21
- Maven 3.8+
- PostgreSQL database (via Docker from parent project)

## Running the Application

### Development Mode

```bash
cd quarkus-app
./mvnw quarkus:dev
```

The application will start on `http://localhost:3003`

### Production Mode

```bash
# Build the application
./mvnw clean package -DskipTests

# Run the built JAR
java -jar target/quarkus-app/quarkus-run.jar
```

The application will start on `http://localhost:3003`


## Configuration

Key configuration properties in `application.properties`:

- **Port**: `quarkus.http.port=3003`
- **Database**: PostgreSQL connection to `speedtest` database
- **Single CPU Core**: `quarkus.vertx.event-loops-pool-size=1`
- **CORS**: Enabled for cross-origin requests

## Testing the API

### Create a Name

```bash
curl -X POST http://localhost:3003/api/names \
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

### Get All Names

```bash
curl http://localhost:3003/api/names
```

### Get Name by ID

```bash
curl http://localhost:3003/api/names/1
```

### Health Check

```bash
curl http://localhost:3003/health
```

## Performance Configuration

The application is configured for single CPU core usage to match other applications in the performance comparison:

- Event loops pool size: 1
- Worker pool size: 1
- Database connection pool: 1

This ensures fair performance comparison across all frameworks.