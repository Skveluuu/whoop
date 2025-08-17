"""Heart rate API routes."""

from typing import Optional
from fastapi import APIRouter, HTTPException, Query
from pydantic import ValidationError

from ..models import (
    HeartRateReading,
    HeartRateReadingCreate,
    HeartRateReadingsResponse,
    HeartRateStats,
    APIResponse
)
from ..services import heart_rate_service

router = APIRouter(prefix="/api", tags=["Heart Rate"])


@router.post("/readings", response_model=HeartRateReading)
async def create_heart_rate_reading(reading_data: HeartRateReadingCreate):
    """Save a new heart rate reading."""
    try:
        reading = heart_rate_service.add_reading(reading_data)
        return reading
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save reading: {str(e)}")


@router.get("/readings", response_model=HeartRateReadingsResponse)
async def get_heart_rate_readings(
    limit: Optional[int] = Query(100, ge=1, le=1000, description="Maximum number of readings to return")
):
    """Get recent heart rate readings."""
    try:
        readings = heart_rate_service.get_readings(limit)
        return HeartRateReadingsResponse(
            readings=readings,
            count=len(readings)
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get readings: {str(e)}")


@router.delete("/readings", response_model=APIResponse)
async def clear_heart_rate_readings():
    """Clear all heart rate readings."""
    try:
        response = heart_rate_service.clear_readings()
        return response
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to clear readings: {str(e)}")


@router.get("/stats", response_model=HeartRateStats)
async def get_heart_rate_statistics():
    """Get heart rate statistics."""
    try:
        stats = heart_rate_service.get_statistics()
        return stats
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get statistics: {str(e)}")


# Legacy endpoint for backward compatibility
@router.post("/readings/legacy")
async def create_heart_rate_reading_legacy(reading_data: dict):
    """Legacy endpoint for saving heart rate readings (accepts dict)."""
    try:
        validated_data = heart_rate_service.validate_reading_data(reading_data)
        reading = heart_rate_service.add_reading(validated_data)
        return {"status": "success", "message": "Reading saved", "data": reading}
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save reading: {str(e)}")
