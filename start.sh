#!/bin/bash

# Active Recall Study System - Startup Script

cd "$(dirname "$0")"

# Load environment variables from .env if exists
if [ -f .env ]; then
    echo "🔧 Loading environment from .env..."
    export $(grep -v '^#' .env | xargs)
fi

echo "📚 Active Recall Study System"
echo "=============================="
echo ""
echo "📝 Study notes directory: ${STUDY_NOTES_DIR:-./notes}"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "🔧 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "🚀 Starting Study Server..."
echo ""
echo "URLs:"
echo "  📊 Dashboard: http://localhost:8081/dashboard"
echo "  📖 API Docs:   http://localhost:8081/docs"
echo "  🌐 API Base:   http://localhost:8081"
echo ""
echo "Press Ctrl+C to stop"
echo ""

python3 -m uvicorn main:app --host 0.0.0.0 --port 8081 --reload
