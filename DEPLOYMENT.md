# Quick Deployment Guide

## For Your School Project

### Option 1: Quick Start (Easiest)

Just run the start script:

```bash
cd /home/davolcano/python-elearning
./start_server.sh
```

This will:
- Activate the virtual environment
- Check for database and run migrations if needed
- Load sample data if database is new
- Start the server on http://0.0.0.0:8000

### Option 2: Manual Start

```bash
cd /home/davolcano/python-elearning
source venv/bin/activate
python manage.py runserver 0.0.0.0:8000
```

### Access the Application

**On the same computer:**
- Main site: http://localhost:8000
- Admin panel: http://localhost:8000/admin

**From other devices on your network:**
1. Find your computer's IP address:
   ```bash
   hostname -I
   # or
   ip addr show
   ```

2. Access from other devices:
   - Main site: http://YOUR_IP:8000
   - Admin panel: http://YOUR_IP:8000/admin

### Default Admin Account

For testing purposes, an admin account has been created:

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change this password immediately after first login!

### Sample Content

The database includes:
- 1 Course: "Python Fundamentals"
- 3 Lessons:
  1. Introduction to Python
  2. Variables and Data Types
  3. Control Flow - If Statements
- 6 Exercises (2 per lesson)

## For Students to Use Your App

1. **Share your IP address** with students
2. Students navigate to: `http://YOUR_IP:8000`
3. Students click "Register" to create an account
4. Students can then:
   - View available courses
   - Complete lessons
   - Write and submit Python code
   - Track their progress
   - Earn points

## Managing Content

### Adding New Courses/Lessons

1. Go to: http://YOUR_IP:8000/admin
2. Login with admin credentials
3. Navigate to Courses/Lessons/Exercises
4. Click "Add" to create new content

### Monitoring Student Progress

In the admin panel, you can:
- View all user submissions
- Check which lessons students have completed
- See earned points
- Review submitted code

## Stopping the Server

Press `Ctrl + C` in the terminal where the server is running.

## Troubleshooting

### "Port already in use" error

```bash
# Find what's using port 8000
sudo lsof -i :8000

# Kill that process
kill -9 <PID>
```

### Server not accessible from other devices

1. Check firewall settings:
   ```bash
   sudo ufw allow 8000
   ```

2. Verify server is running on 0.0.0.0:
   - Look for "Starting development server at http://0.0.0.0:8000/"

3. Make sure devices are on the same network

### Students can't register

- Check that the server is running
- Verify the URL is correct
- Check network connectivity

## Tips for Your Presentation

1. **Demo the registration process** - Show how students create accounts
2. **Show a lesson** - Walk through a Python lesson with exercises
3. **Submit code** - Demonstrate the code editor and execution
4. **Show the dashboard** - Highlight progress tracking
5. **Admin panel** - Show how you can manage content

## Making It Better

Consider adding:
- More Python lessons (loops, functions, lists, dictionaries)
- A leaderboard to show top students
- Certificates for course completion
- Code syntax highlighting
- Better test case system
- Video tutorials support

Good luck with your school project! 🚀
