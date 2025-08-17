"""Pydantic models for data validation and serialization."""

from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field, field_validator, ConfigDict


class HeartRateReading(BaseModel):
    """Model for a single heart rate reading."""
    
    bpm: int = Field(..., ge=30, le=250, description="Heart rate in beats per minute")
    timestamp: Optional[datetime] = Field(
        default_factory=datetime.now,
        description="Timestamp when the reading was taken"
    )
    device_id: Optional[str] = Field(None, description="Device identifier")
    quality: Optional[str] = Field(None, description="Signal quality indicator")
    
    @field_validator('timestamp', mode='before')
    @classmethod
    def parse_timestamp(cls, v):
        """Parse timestamp from various formats."""
        if isinstance(v, str):
            try:
                return datetime.fromisoformat(v.replace('Z', '+00:00'))
            except ValueError:
                return datetime.now()
        return v or datetime.now()
    
    model_config = ConfigDict(
        json_encoders={
            datetime: lambda v: v.isoformat()
        }
    )


class HeartRateReadingCreate(BaseModel):
    """Model for creating a new heart rate reading."""
    
    bpm: int = Field(..., ge=30, le=250, description="Heart rate in beats per minute")
    device_id: Optional[str] = Field(None, description="Device identifier")
    quality: Optional[str] = Field(None, description="Signal quality indicator")


class HeartRateReadingsResponse(BaseModel):
    """Model for heart rate readings response."""
    
    readings: List[HeartRateReading]
    count: int
    timestamp: datetime = Field(default_factory=datetime.now)


class HeartRateStats(BaseModel):
    """Model for heart rate statistics."""
    
    count: int
    average: Optional[float] = Field(None, description="Average heart rate")
    min: Optional[int] = Field(None, description="Minimum heart rate")
    max: Optional[int] = Field(None, description="Maximum heart rate")
    latest: Optional[HeartRateReading] = Field(None, description="Most recent reading")


class HealthCheck(BaseModel):
    """Model for health check response."""
    
    status: str = "healthy"
    timestamp: datetime = Field(default_factory=datetime.now)
    version: str


class APIResponse(BaseModel):
    """Generic API response model."""
    
    status: str
    message: str
    timestamp: datetime = Field(default_factory=datetime.now)
