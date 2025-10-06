#!/bin/bash

echo "🚀 Starting Vulnerable Python Application..."
echo "⚠️  WARNING: This application is intentionally vulnerable!"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "📥 Installing dependencies..."
pip install -r requirements.txt

# Create uploads directory
mkdir -p /tmp/uploads

# Run the application
echo ""
echo "✅ Starting Flask application on http://localhost:5000"
echo "   Press Ctrl+C to stop"
echo ""
python app.py
