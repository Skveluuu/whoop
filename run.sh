#!/bin/bash
# Quick run script for the Whoop Heart Rate Reader

echo "🫀 Whoop Heart Rate Reader - Quick Start"
echo "========================================"

# Check if UV is installed
if ! command -v uv &> /dev/null; then
    echo "❌ UV not found. Installing UV..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    source $HOME/.cargo/env
fi

# Sync dependencies
echo "📦 Syncing dependencies..."
uv sync

# Run the application
echo "🚀 Starting the application..."
python3 main.py
