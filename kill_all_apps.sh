#!/bin/bash

# Framework Performance Test - Kill All Applications
# This script stops all running applications and the database

echo "🛑 Stopping Framework Performance Test Applications..."
echo

PID_FILE="app_pids.txt"

# Check if PID file exists
if [ -f "$PID_FILE" ]; then
    echo "📝 Found PID file, stopping applications..."
    
    # Read PIDs and kill each process
    while IFS= read -r pid; do
        if [ ! -z "$pid" ] && kill -0 "$pid" 2>/dev/null; then
            echo "Stopping process with PID: $pid"
            kill "$pid" 2>/dev/null
            
            # Wait a bit for graceful shutdown
            sleep 2
            
            # Force kill if still running
            if kill -0 "$pid" 2>/dev/null; then
                echo "Force killing process with PID: $pid"
                kill -9 "$pid" 2>/dev/null
            fi
        else
            echo "Process with PID $pid is not running or invalid"
        fi
    done < "$PID_FILE"
    
    # Remove PID file
    rm "$PID_FILE"
    echo "✅ PID file removed"
else
    echo "⚠️  No PID file found, attempting to kill processes by port..."
fi

echo
echo "🔍 Killing any remaining processes on application ports..."

# Kill processes by port (fallback method)
ports=(3000 3001 3003 8081 8082)

for port in "${ports[@]}"; do
    pid=$(lsof -ti:$port 2>/dev/null)
    if [ ! -z "$pid" ]; then
        echo "Killing process on port $port (PID: $pid)"
        kill "$pid" 2>/dev/null
        sleep 1
        # Force kill if still running
        if kill -0 "$pid" 2>/dev/null; then
            kill -9 "$pid" 2>/dev/null
        fi
    else
        echo "No process found on port $port"
    fi
done

echo
echo "🐳 Stopping PostgreSQL Database..."
docker-compose down -v

echo
echo "🧹 Cleaning up log files..."
if [ -d "logs" ]; then
    rm -rf logs
    echo "✅ Log directory removed"
fi

echo
echo "✅ All applications and database stopped successfully!"
echo "🔄 To restart all applications, run: ./start_all_apps.sh"
