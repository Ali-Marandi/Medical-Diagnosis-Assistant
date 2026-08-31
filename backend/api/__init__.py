"""API module initialization"""
from fastapi import APIRouter
from .auth import router as auth_router
from .patients import router as patients_router
from .diagnosis import router as diagnosis_router

# Create main API router and include all sub-routers
api_router = APIRouter()

api_router.include_router(auth_router)
api_router.include_router(patients_router)
api_router.include_router(diagnosis_router)

__all__ = ["api_router"]
