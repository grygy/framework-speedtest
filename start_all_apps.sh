#!/bin/bash

# Framework Performance Test - Start All Applications
# This script builds and starts all 5 applications in nohup mode

set -e  # Exit on error

echo "🚀 Starting Framework Performance Test Applications..."
echo

# Create logs directory
mkdir -p logs

# Store PIDs for later cleanup
PID_FILE="app_pids.txt"
> $PID_FILE  # Clear existing PID file

echo "📦 Starting PostgreSQL Database..."
docker-compose up -d
sleep 5  # Wait for database to be ready

echo
echo "🔧 Building and Starting Express.js Application..."
cd express-app
npm install
npm run build
npm run db:push  # Create database tables
cd ..

# Start Express.js in nohup mode
echo "Starting Express.js on port 3001..."
nohup bash -c "cd express-app && npm start" > logs/express.log 2>&1 &
echo $! >> $PID_FILE
echo "Express.js started with PID: $!"

echo
echo "🔧 Building and Starting Express.js Bun Application..."
cd express-app-bun
bun install
bun run build
cd ..

# Start Express.js Bun in nohup mode
echo "Starting Express.js Bun on port 3002..."
nohup bash -c "cd express-app-bun && bun start" > logs/express-bun.log 2>&1 &
echo $! >> $PID_FILE
echo "Express.js Bun started with PID: $!"

echo
echo "🔧 Building and Starting Next.js Application..."
cd nextjs-app
npm install
npm run build
cd ..

# Start Next.js in nohup mode
echo "Starting Next.js on port 3000..."
nohup bash -c "cd nextjs-app && npm start" > logs/nextjs.log 2>&1 &
echo $! >> $PID_FILE
echo "Next.js started with PID: $!"

echo
echo "🔧 Building and Starting FastAPI Application..."
cd fastapi-app
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment for FastAPI..."
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt
deactivate
cd ..

# Start FastAPI in nohup mode
echo "Starting FastAPI on port 8082..."
nohup bash -c "cd fastapi-app && source venv/bin/activate && uvicorn --host 0.0.0.0 --port 8082 src.main:app --no-access-log --loop uvloop --http httptools --workers 1 --timeout-graceful-shutdown 30" > logs/fastapi.log 2>&1 &
echo $! >> $PID_FILE
echo "FastAPI started with PID: $!"

echo
echo "🔧 Building and Starting Starlette Application..."
cd starlette-app
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment for Starlette..."
    python3 -m venv venv
fi
source venv/bin/activate
pip install -r requirements.txt
deactivate
cd ..

# Start Starlette in nohup mode
echo "Starting Starlette on port 8081..."
nohup bash -c "cd starlette-app && source venv/bin/activate && uvicorn --host 0.0.0.0 --port 8081 src.main:app --no-access-log --loop uvloop --http httptools --workers 1 --timeout-graceful-shutdown 30" > logs/starlette.log 2>&1 &
echo $! >> $PID_FILE
echo "Starlette started with PID: $!"

echo
echo "🔧 Building and Starting Quarkus Application..."
cd quarkus-app
./mvnw clean package -DskipTests
cd ..

# Start Quarkus in nohup mode
echo "Starting Quarkus on port 3003..."
nohup bash -c "cd quarkus-app && java -jar target/quarkus-app/quarkus-run.jar" > logs/quarkus.log 2>&1 &
echo $! >> $PID_FILE
echo "Quarkus started with PID: $!"

echo
echo "✅ All applications started successfully!"
echo
echo "📊 Application URLs:"
echo "  - Express.js:  http://localhost:3001"
echo "  - Next.js:     http://localhost:3000"
echo "  - FastAPI:     http://localhost:8082"
echo "  - Starlette:   http://localhost:8081"
echo "  - Quarkus:     http://localhost:3003"
echo
echo "📝 Logs are available in the 'logs/' directory"
echo "🔧 Application PIDs are stored in: $PID_FILE"
echo
echo "⏱️  Waiting 5 seconds for all applications to fully start..."
sleep 5

echo
echo "🧪 Testing all applications by creating a test name..."

# Test data for POST request
TEST_DATA='{
  "name": "Test User",
  "birthdate": "1990-01-15", 
  "email": "test.user@example.com",
  "age": 34,
  "city": "Test City",
  "country": "Test Country",
  "occupation": "Software Tester",
  "phone": "+1-555-999-0000",
  "isActive": true
}'

echo
echo "Testing Express.js (port 3001)..."
curl -X POST http://localhost:3001/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ Express.js test failed"

echo
echo "Testing Express.js Bun (port 3002)..."
curl -X POST http://localhost:3002/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ Express.js Bun test failed"

echo
echo "Testing Next.js (port 3000)..."
curl -X POST http://localhost:3000/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ Next.js test failed"

echo
echo "Testing FastAPI (port 8082)..."
curl -X POST http://localhost:8082/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ FastAPI test failed"

echo
echo "Testing Starlette (port 8081)..."
curl -X POST http://localhost:8081/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ Starlette test failed"

echo
echo "Testing Quarkus (port 3003)..."
curl -X POST http://localhost:3003/api/names \
  -H "Content-Type: application/json" \
  -d "$TEST_DATA" \
  -w "\nResponse Code: %{http_code}\n" \
  -s || echo "❌ Quarkus test failed"

echo
echo "🎉 All applications tested!"
echo "🛑 To stop all applications, run: ./kill_all_apps.sh"
