"""Configuration settings for the Whoop Heart Rate Reader application."""

import os
from pathlib import Path
from typing import Optional


class Settings:
    """Application settings and configuration."""
    
    # App metadata
    APP_NAME: str = "Whoop HR Reader"
    APP_DESCRIPTION: str = "Web app to read heart rate from Whoop device via BLE"
    VERSION: str = "0.1.0"
    
    # Server settings
    HOST: str = "0.0.0.0"
    PORT: int = 8000
    DEBUG: bool = True
    
    # Paths
    BASE_DIR: Path = Path(__file__).parent.parent
    STATIC_DIR: Path = BASE_DIR / "whoop"
    DATA_DIR: Path = BASE_DIR / "data"
    
    # SSL settings
    SSL_KEYFILE: str = "localhost-key.pem"
    SSL_CERTFILE: str = "localhost.pem"
    
    # Data storage
    READINGS_FILE: Path = DATA_DIR / "heart_rate_readings.json"
    MAX_READINGS: int = 1000
    
    # CORS settings
    CORS_ORIGINS: list = ["*"]  # In production, specify actual origins
    CORS_METHODS: list = ["*"]
    CORS_HEADERS: list = ["*"]
    
    def __init__(self):
        """Initialize settings and create necessary directories."""
        self.DATA_DIR.mkdir(exist_ok=True)
    
    @property
    def has_ssl_certificates(self) -> bool:
        """Check if SSL certificates exist."""
        return (
            os.path.exists(self.SSL_KEYFILE) and 
            os.path.exists(self.SSL_CERTFILE)
        )
    
    @property
    def server_url(self) -> str:
        """Get the server URL based on SSL availability."""
        protocol = "https" if self.has_ssl_certificates else "http"
        return f"{protocol}://localhost:{self.PORT}"


# Global settings instance
settings = Settings()
