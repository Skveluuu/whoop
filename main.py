"""Entry point for the refactored Whoop Heart Rate Reader application."""

import uvicorn
from app.main import app
from app.config import settings


def main():
    """Main function to run the server."""
    print(f"🫀 Starting {settings.APP_NAME} v{settings.VERSION}...")
    print("📍 Server will be available at:")
    print(f"   • {settings.server_url}")
    print("\n📝 Important:")
    print("   • Web Bluetooth requires HTTPS in production")
    print("   • Use Chrome or Edge browser")
    print("   • Make sure your Whoop device is nearby\n")
    
    if settings.has_ssl_certificates:
        print("🔒 SSL certificates found - starting with HTTPS")
        uvicorn.run(
            "app.main:app",
            host=settings.HOST,
            port=settings.PORT,
            ssl_keyfile=settings.SSL_KEYFILE,
            ssl_certfile=settings.SSL_CERTFILE,
            reload=settings.DEBUG
        )
    else:
        print("⚠️  No SSL certificates found - starting with HTTP")
        print("   For Web Bluetooth, run: python setup_https.py")
        uvicorn.run(
            "app.main:app",
            host=settings.HOST,
            port=settings.PORT,
            reload=settings.DEBUG
        )


if __name__ == "__main__":
    main()
