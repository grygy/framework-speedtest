import asyncio
import os
import sys
from datetime import datetime
from pathlib import Path

from starlette.applications import Starlette
from starlette.middleware import Middleware
from starlette.middleware.cors import CORSMiddleware
from starlette.responses import JSONResponse
from starlette.routing import Route

# Add the src directory to Python path
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

# Set single CPU core usage
os.environ["PYTHONASYNCIODEBUG"] = "0"
os.environ["PYTHONUNBUFFERED"] = "1"

# Try to use uvloop if available, fallback to default asyncio
try:
    import uvloop
    asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
    UVLOOP_AVAILABLE = True
except ImportError:
    UVLOOP_AVAILABLE = False

# Import local application modules
from database.connection import init_db
from presentation.routes.name_routes import name_routes


async def startup():
    """Handle startup events"""
    print("🚀 Starlette application starting...")
    if UVLOOP_AVAILABLE:
        print("⚡ uvloop enabled for high performance")
    else:
        print("⚠️ uvloop not available, using default asyncio")
    print("🔧 Single CPU core configuration active")
    
    # Initialize database tables
    await init_db()
    print("📊 Database tables initialized")

async def shutdown():
    """Handle shutdown events"""
    print("🛑 Starlette application shutting down...")

async def health_check(request):
    """Health check endpoint"""
    return JSONResponse({
        "status": "OK",
        "timestamp": datetime.now().isoformat(),
        "service": "starlette-speedtest",
        "version": "1.0.0",
        "uvloop": UVLOOP_AVAILABLE,
        "single_cpu": True
    })

async def root(request):
    """Root endpoint"""
    return JSONResponse({
        "message": "Starlette Speed Test Application",
        "health": "/health",
        "api": "/api/names"
    })

# Define routes
routes = [
    Route("/", root, methods=["GET"]),
    Route("/health", health_check, methods=["GET"]),
    *name_routes,
]

# Configure middleware
middleware = [
    Middleware(CORSMiddleware, 
               allow_origins=["*"],
               allow_credentials=True,
               allow_methods=["*"],
               allow_headers=["*"])
]

# Create Starlette application
app = Starlette(
    routes=routes,
    middleware=middleware,
    on_startup=[startup],
    on_shutdown=[shutdown]
)

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        {
            "detail": f"Internal server error: {str(exc)}",
            "path": str(request.url)
        },
        status_code=500
    )

# Note: Use uvicorn directly to start the application:
# uvicorn --host 0.0.0.0 --port 8081 main:app --no-access-log --loop uvloop --http httptools --timeout-graceful-shutdown 30
