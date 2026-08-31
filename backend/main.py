"""
Main FastAPI Application
=========================
This is the main entry point for the Medical Diagnosis Assistant API.
"""

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import time

from .database.models import init_db
from .api import api_router

# Create FastAPI application
app = FastAPI(
    title="Medical Diagnosis Assistant",
    description="""
## AI-Powered Medical Diagnosis System

This API provides endpoints for:
- **Patient Management**: Create, read, update, and delete patient records
- **AI Diagnosis**: Analyze symptoms and get AI-powered diagnosis suggestions
- **Authentication**: User registration and login with JWT tokens
- **Medical Records**: Manage medical records, lab results, and diagnoses

### Features:
- Secure authentication with JWT tokens
- Role-based access control
- AI-powered symptom analysis
- Comprehensive patient data management
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",  # React frontend
        "http://localhost:8080",  # Alternative frontend port
        "*",  # In production, specify exact origins
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request logging middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all incoming requests and their response times"""
    start_time = time.time()
    response = await call_next(request)
    process_time = time.time() - start_time
    response.headers["X-Process-Time"] = str(process_time)
    return response


# Exception handlers
@app.exception_handler(ValueError)
async def value_error_handler(request: Request, exc: ValueError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error occurred"}
    )


# Include API routers
app.include_router(api_router)


# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Medical Diagnosis Assistant API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "timestamp": time.time()
    }


# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    print("Starting up Medical Diagnosis Assistant API...")
    init_db()
    print("Database initialized successfully!")


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    print("Shutting down Medical Diagnosis Assistant API...")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
