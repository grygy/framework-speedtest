import asyncio
import os
import sys
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Set single CPU core usage
os.environ["PYTHONASYNCIODEBUG"] = "0"
os.environ["PYTHONUNBUFFERED"] = "1"

# Add the src directory to Python path
src_path = Path(__file__).parent
sys.path.insert(0, str(src_path))

# Try to use uvloop if available, fallback to default asyncio
try:
    import uvloop
    asyncio.set_event_loop_policy(uvloop.EventLoopPolicy())
    UVLOOP_AVAILABLE = True
except ImportError:
    UVLOOP_AVAILABLE = False

# Import application modules
from database.connection import init_db
from presentation.routes.name_routes import router as name_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle startup and shutdown events"""
    # Startup
    print("🚀 FastAPI application starting...")
    if UVLOOP_AVAILABLE:
        print("⚡ uvloop enabled for high performance")
    else:
        print("⚠️ uvloop not available, using default asyncio")
    print("🔧 Single CPU core configuration active")
    
    # Initialize database tables
    await init_db()
    print("📊 Database tables initialized")
    
    yield
    
    # Shutdown
    print("🛑 FastAPI application shutting down...")

# Create FastAPI application
app = FastAPI(
    title="FastAPI Speed Test Application",
    description="High-performance API for framework speed comparison",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(name_router)

# Health check endpoint
@app.get("/health", 
         summary="Health Check",
         description="Check if the API is running and responsive")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "OK",
        "timestamp": datetime.now().isoformat(),
        "service": "fastapi-speedtest",
        "version": "1.0.0",
        "uvloop": UVLOOP_AVAILABLE,
        "single_cpu": True
    }

# Root endpoint
@app.get("/", summary="Root", description="API root endpoint")
async def root():
    """Root endpoint"""
    return {
        "message": "FastAPI Speed Test Application",
        "docs": "/docs",
        "health": "/health",
        "api": "/api/names"
    }

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={
            "detail": f"Internal server error: {str(exc)}",
            "path": str(request.url)
        }
    )

# Note: Use uvicorn directly to start the application:
# uvicorn --host 0.0.0.0 --port 8082 main:app --no-access-log --loop uvloop --http httptools --timeout-graceful-shutdown 30
