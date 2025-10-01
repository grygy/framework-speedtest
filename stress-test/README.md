# Stress Test for Names API

This directory contains a Locust-based stress test for the `/api/names` endpoint. It can test any of the three framework implementations:

- **Next.js** (http://localhost:3000) - Default target
- **Express.js** (http://localhost:3001)  
- **Express.js Bun** (http://localhost:3002)  
- **FastAPI** (http://localhost:8082)
- **Starlette** (http://localhost:8081)
- **Quarkus** (http://localhost:3003)

## Setup

1. **Virtual Environment**: A Python virtual environment has been created with Locust installed.

2. **Activate the environment**:
   ```bash
   source venv/bin/activate
   ```

3. **Install dependencies** (already done):
   ```bash
   pip install -r requirements.txt
   ```

## Running the Tests

Run the following commands to start different locust instances.

```bash
# Next.js:
locust -f locustfile.py --web-port 8089 --host http://localhost:3000

# Express.js:
locust -f locustfile.py --web-port 8090 --host http://localhost:3001

# Express.js Bun:
locust -f locustfile.py --web-port 8094 --host http://localhost:3002

# FastAPI
locust -f locustfile.py --web-port 8091 --host http://localhost:8082

# Starlette
locust -f locustfile.py --web-port 8092 --host http://localhost:8081

# Quarkus
locust -f locustfile.py --web-port 8093 --host http://localhost:3003
```

Now go to the locust web interfaces and start the first test, then second,...

There is a graph that shows the latency and RPS.