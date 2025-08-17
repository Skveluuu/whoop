"""Data access layer for heart rate readings."""

import json
import logging
from pathlib import Path
from typing import List, Optional
from datetime import datetime

from .models import HeartRateReading, HeartRateReadingCreate
from .config import settings

logger = logging.getLogger(__name__)


class HeartRateRepository:
    """Repository for managing heart rate data storage."""
    
    def __init__(self, file_path: Optional[Path] = None):
        """Initialize the repository with a file path."""
        self.file_path = file_path or settings.READINGS_FILE
        self._ensure_file_exists()
    
    def _ensure_file_exists(self) -> None:
        """Ensure the data file exists."""
        if not self.file_path.exists():
            self.file_path.parent.mkdir(parents=True, exist_ok=True)
            self._save_readings([])
    
    def _load_readings_raw(self) -> List[dict]:
        """Load raw readings from file."""
        try:
            with open(self.file_path, 'r') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) as e:
            logger.warning(f"Failed to load readings: {e}")
            return []
    
    def _save_readings(self, readings: List[dict]) -> None:
        """Save raw readings to file."""
        try:
            with open(self.file_path, 'w') as f:
                json.dump(readings, f, indent=2, default=str)
        except Exception as e:
            logger.error(f"Failed to save readings: {e}")
            raise
    
    def get_all_readings(self) -> List[HeartRateReading]:
        """Get all heart rate readings."""
        raw_readings = self._load_readings_raw()
        readings = []
        
        for raw in raw_readings:
            try:
                reading = HeartRateReading(**raw)
                readings.append(reading)
            except Exception as e:
                logger.warning(f"Skipping invalid reading {raw}: {e}")
                continue
        
        return readings
    
    def get_recent_readings(self, limit: int = 100) -> List[HeartRateReading]:
        """Get recent heart rate readings with a limit."""
        all_readings = self.get_all_readings()
        return all_readings[-limit:] if limit else all_readings
    
    def add_reading(self, reading_data: HeartRateReadingCreate) -> HeartRateReading:
        """Add a new heart rate reading."""
        # Create the reading with timestamp
        reading = HeartRateReading(
            bpm=reading_data.bpm,
            device_id=reading_data.device_id,
            quality=reading_data.quality,
            timestamp=datetime.now()
        )
        
        # Load existing readings
        raw_readings = self._load_readings_raw()
        
        # Add new reading
        raw_readings.append(reading.model_dump())
        
        # Keep only the most recent readings
        if len(raw_readings) > settings.MAX_READINGS:
            raw_readings = raw_readings[-settings.MAX_READINGS:]
        
        # Save back to file
        self._save_readings(raw_readings)
        
        logger.info(f"Added heart rate reading: {reading.bpm} BPM")
        return reading
    
    def clear_all_readings(self) -> None:
        """Clear all heart rate readings."""
        self._save_readings([])
        logger.info("Cleared all heart rate readings")
    
    def get_stats(self) -> dict:
        """Get heart rate statistics."""
        readings = self.get_all_readings()
        
        if not readings:
            return {
                "count": 0,
                "average": None,
                "min": None,
                "max": None,
                "latest": None
            }
        
        bpm_values = [r.bpm for r in readings]
        
        return {
            "count": len(readings),
            "average": round(sum(bpm_values) / len(bpm_values), 1),
            "min": min(bpm_values),
            "max": max(bpm_values),
            "latest": readings[-1] if readings else None
        }


# Global repository instance
heart_rate_repo = HeartRateRepository()
