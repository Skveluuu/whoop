"""Health check routes."""

from fastapi import APIRouter
from ..models import HealthCheck
from ..config import settings

router = APIRouter()


@router.get("/health", response_model=HealthCheck)
async def health_check():
    """Health check endpoint."""
    return HealthCheck(version=settings.VERSION)
