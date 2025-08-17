"""Business logic services for the Whoop Heart Rate Reader."""

import logging
from typing import List, Optional
from datetime import datetime

from .models import (
    HeartRateReading, 
    HeartRateReadingCreate, 
    HeartRateStats,
    APIResponse
)
from .database import heart_rate_repo

logger = logging.getLogger(__name__)


class HeartRateService:
    """Service for heart rate operations."""
    
    def __init__(self):
        """Initialize the service."""
        self.repo = heart_rate_repo
    
    def get_readings(self, limit: Optional[int] = 100) -> List[HeartRateReading]:
        """Get heart rate readings with optional limit."""
        try:
            if limit and limit <= 0:
                raise ValueError("Limit must be a positive integer")
            
            readings = self.repo.get_recent_readings(limit or 100)
            logger.info(f"Retrieved {len(readings)} heart rate readings")
            return readings
            
        except Exception as e:
            logger.error(f"Failed to get readings: {e}")
            raise
    
    def add_reading(self, reading_data: HeartRateReadingCreate) -> HeartRateReading:
        """Add a new heart rate reading."""
        try:
            # Validate BPM range (additional business logic)
            if reading_data.bpm < 30 or reading_data.bpm > 250:
                raise ValueError("Heart rate must be between 30 and 250 BPM")
            
            reading = self.repo.add_reading(reading_data)
            logger.info(f"Successfully added reading: {reading.bpm} BPM")
            return reading
            
        except Exception as e:
            logger.error(f"Failed to add reading: {e}")
            raise
    
    def clear_readings(self) -> APIResponse:
        """Clear all heart rate readings."""
        try:
            self.repo.clear_all_readings()
            logger.info("Successfully cleared all readings")
            return APIResponse(
                status="success",
                message="All readings cleared"
            )
            
        except Exception as e:
            logger.error(f"Failed to clear readings: {e}")
            raise
    
    def get_statistics(self) -> HeartRateStats:
        """Get heart rate statistics."""
        try:
            stats_data = self.repo.get_stats()
            stats = HeartRateStats(**stats_data)
            logger.info(f"Generated stats for {stats.count} readings")
            return stats
            
        except Exception as e:
            logger.error(f"Failed to get statistics: {e}")
            raise
    
    def validate_reading_data(self, data: dict) -> HeartRateReadingCreate:
        """Validate and create reading data."""
        try:
            return HeartRateReadingCreate(**data)
        except Exception as e:
            logger.error(f"Invalid reading data: {e}")
            raise ValueError(f"Invalid reading data: {e}")


class StaticFileService:
    """Service for handling static files."""
    
    def __init__(self):
        """Initialize the service."""
        from .config import settings
        self.static_dir = settings.STATIC_DIR
    
    def get_index_html(self) -> str:
        """Get the main HTML page with correct asset paths."""
        try:
            html_file = self.static_dir / "index.html"
            
            if not html_file.exists():
                raise FileNotFoundError("Frontend files not found")
            
            with open(html_file, 'r') as f:
                html_content = f.read()
            
            # Update HTML to use correct static file paths
            html_content = html_content.replace(
                'href="style.css"', 
                'href="/static/style.css"'
            )
            html_content = html_content.replace(
                'src="ble-heart-rate.js"', 
                'src="/static/ble-heart-rate.js"'
            )
            
            logger.info("Served index.html")
            return html_content
            
        except Exception as e:
            logger.error(f"Failed to serve index.html: {e}")
            raise


# Global service instances
heart_rate_service = HeartRateService()
static_file_service = StaticFileService()
