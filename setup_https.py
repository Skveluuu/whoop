#!/usr/bin/env python3
"""
Setup script to generate local SSL certificates for HTTPS development.
This is required for Web Bluetooth API to work.
"""

import subprocess
import sys
import os
from pathlib import Path

def check_mkcert():
    """Check if mkcert is installed"""
    try:
        subprocess.run(["mkcert", "-version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False

def install_mkcert_instructions():
    """Print instructions for installing mkcert"""
    print("🔧 mkcert is not installed. Please install it first:")
    print("\n📦 Installation options:")
    print("  • macOS (Homebrew):  brew install mkcert")
    print("  • macOS (MacPorts):   sudo port install mkcert")
    print("  • Windows (Chocolatey): choco install mkcert")
    print("  • Windows (Scoop):    scoop install mkcert")
    print("  • Linux (see https://github.com/FiloSottile/mkcert#installation)")
    print("\n🔗 More info: https://github.com/FiloSottile/mkcert")

def setup_certificates():
    """Generate SSL certificates for localhost"""
    try:
        print("🔒 Setting up local SSL certificates...")
        
        # Install local CA
        print("📋 Installing local Certificate Authority...")
        subprocess.run(["mkcert", "-install"], check=True)
        
        # Generate localhost certificates
        print("🔑 Generating localhost certificates...")
        subprocess.run(["mkcert", "localhost"], check=True)
        
        # Check if certificates were created
        if os.path.exists("localhost.pem") and os.path.exists("localhost-key.pem"):
            print("✅ SSL certificates created successfully!")
            print("   • localhost.pem (certificate)")
            print("   • localhost-key.pem (private key)")
            print("\n🚀 You can now run the server with HTTPS support!")
            return True
        else:
            print("❌ Certificates were not created properly")
            return False
            
    except subprocess.CalledProcessError as e:
        print(f"❌ Error creating certificates: {e}")
        return False

def alternative_https_setup():
    """Show alternative HTTPS setup options"""
    print("\n🔧 Alternative HTTPS options:")
    print("\n1. 📡 Use ngrok (easiest for testing):")
    print("   • Install: https://ngrok.com/download")
    print("   • Run your app: python main.py")
    print("   • In another terminal: ngrok http 8000")
    print("   • Use the https:// URL provided by ngrok")
    
    print("\n2. 🐳 Use a reverse proxy:")
    print("   • nginx, caddy, or traefik")
    print("   • Configure SSL termination")
    
    print("\n3. ☁️  Deploy to a hosting service:")
    print("   • Heroku, Vercel, Railway, etc.")
    print("   • They provide HTTPS automatically")

def main():
    """Main setup function"""
    print("🫀 Whoop HR Reader - HTTPS Setup")
    print("=" * 40)
    print("Web Bluetooth API requires HTTPS to work properly.\n")
    
    if check_mkcert():
        print("✅ mkcert is installed")
        
        # Check if certificates already exist
        if os.path.exists("localhost.pem") and os.path.exists("localhost-key.pem"):
            print("📋 SSL certificates already exist!")
            print("   • localhost.pem")
            print("   • localhost-key.pem")
            print("\n🚀 You're ready to run with HTTPS!")
        else:
            success = setup_certificates()
            if not success:
                alternative_https_setup()
    else:
        print("❌ mkcert is not installed")
        install_mkcert_instructions()
        alternative_https_setup()

if __name__ == "__main__":
    main()
