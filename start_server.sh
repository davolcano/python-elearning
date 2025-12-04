#!/bin/bash

# Python E-Learning Platform - Start Server Script

echo "========================================="
echo "Python E-Learning Platform"
echo "========================================="
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Check if database exists
if [ ! -f "db.sqlite3" ]; then
    echo "Database not found. Running migrations..."
    python manage.py migrate
    
    echo ""
    echo "Loading sample data..."
    python manage.py populate_data
    
    echo ""
    echo "Creating admin account..."
    echo "Please create a superuser account:"
    python manage.py createsuperuser
fi

echo ""
echo "========================================="
echo "Starting Django development server..."
echo "========================================="
echo ""
echo "Access the application at:"
echo "  - Main site: http://127.0.0.1:8000/"
echo "  - Admin panel: http://127.0.0.1:8000/admin/"
echo ""
echo "To access from other devices on your network:"
echo "  - Find your IP address with: ip addr show"
echo "  - Access at: http://YOUR_IP:8000/"
echo ""
echo "Press Ctrl+C to stop the server"
echo "========================================="
echo ""

# Start the server on all interfaces
python manage.py runserver 0.0.0.0:8000
