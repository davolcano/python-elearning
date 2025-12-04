# Python E-Learning Platform

A Django-based e-learning platform for teaching Python programming with interactive lessons and code exercises.

## Features

- 📚 Interactive Python lessons
- 💻 Built-in code editor with execution
- ✅ Automated exercise grading
- 📊 Progress tracking
- 🏆 Points system
- 👥 User authentication and profiles
- 📱 Responsive Bootstrap UI

## Technology Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite (default)
- **Frontend**: Bootstrap 5, JavaScript
- **Python**: 3.13+

## Installation & Setup

### 1. Prerequisites

- Python 3.13 or higher
- pip (Python package manager)
- Virtual environment support

### 2. Clone or Navigate to Project

```bash
cd /home/davolcano/python-elearning
```

### 3. Activate Virtual Environment

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install django djangorestframework pillow
```

### 5. Run Migrations

```bash
python manage.py migrate
```

### 6. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account.

### 7. Load Sample Data (Optional)

```bash
python manage.py populate_data
```

This will create a sample Python course with 3 lessons and 6 exercises.

## Running the Application

### Development Server

Start the Django development server:

```bash
python manage.py runserver
```

The application will be available at:
- **Main Site**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

### Running on Specific IP/Port

To make the server accessible on your local network:

```bash
python manage.py runserver 0.0.0.0:8000
```

Then access via:
- Local: http://localhost:8000/
- Network: http://YOUR_IP_ADDRESS:8000/

## Deployment on Local Server

### Option 1: Using Django Development Server (Simple)

For a school project or local deployment:

```bash
# Run on all network interfaces
python manage.py runserver 0.0.0.0:8000
```

**Note**: This is suitable for development and small-scale use, but not production.

### Option 2: Using Gunicorn (Recommended for Production-like Setup)

1. Install Gunicorn:
```bash
pip install gunicorn
```

2. Run the application:
```bash
gunicorn mysite.wsgi:application --bind 0.0.0.0:8000
```

### Option 3: Systemd Service (For Persistent Server)

Create a systemd service file for automatic startup:

```bash
sudo nano /etc/systemd/system/python-elearning.service
```

Add the following content:

```ini
[Unit]
Description=Python E-Learning Django Application
After=network.target

[Service]
User=davolcano
Group=davolcano
WorkingDirectory=/home/davolcano/python-elearning
Environment="PATH=/home/davolcano/python-elearning/venv/bin"
ExecStart=/home/davolcano/python-elearning/venv/bin/python manage.py runserver 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

Then enable and start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable python-elearning
sudo systemctl start python-elearning
sudo systemctl status python-elearning
```

## Project Structure

```
python-elearning/
├── courses/                # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View functions
│   ├── urls.py            # URL routing
│   ├── admin.py           # Admin configuration
│   ├── templates/         # HTML templates
│   │   └── courses/
│   ├── management/        # Custom management commands
│   │   └── commands/
│   └── templatetags/      # Custom template filters
├── mysite/                # Project settings
│   ├── settings.py        # Configuration
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI application
├── static/                # Static files (CSS, JS)
├── media/                 # User uploads
├── manage.py              # Django management script
├── db.sqlite3             # Database file
└── README.md              # This file
```

## Usage

### For Students

1. **Register**: Create an account at `/register/`
2. **Login**: Access your account at `/login/`
3. **Dashboard**: View your progress at `/dashboard/`
4. **Take Courses**: Browse courses and start learning
5. **Complete Exercises**: Write and submit Python code
6. **Track Progress**: See your completed lessons and earned points

### For Instructors/Admins

1. **Access Admin Panel**: http://127.0.0.1:8000/admin/
2. **Add Courses**: Create new courses in the admin panel
3. **Add Lessons**: Create lessons with content (HTML supported)
4. **Create Exercises**: Add coding exercises with test cases
5. **Monitor Progress**: View student submissions and progress

## Creating Content

### Adding a New Course

1. Go to Admin Panel → Courses → Add Course
2. Fill in:
   - Title
   - Description
   - Difficulty level
   - Order (for display order)

### Adding Lessons

1. Admin Panel → Lessons → Add Lesson
2. Select course
3. Add title and content (supports HTML)
4. Set order

### Adding Exercises

1. Admin Panel → Exercises → Add Exercise
2. Fill in:
   - Lesson
   - Title and description
   - Starter code (optional)
   - Solution
   - Test cases (JSON format)
   - Points

**Test Case Format:**
```json
[
    {"input": null, "expected": "Hello, World!"},
    {"input": "5", "expected": "25"}
]
```

## Security Notes

For production deployment:

1. **Change SECRET_KEY** in `mysite/settings.py`
2. **Set DEBUG = False** in settings
3. **Configure ALLOWED_HOSTS** with your server IP/domain
4. **Use PostgreSQL or MySQL** instead of SQLite
5. **Set up proper static file serving**
6. **Enable HTTPS**
7. **Use environment variables** for sensitive data

## Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
sudo lsof -i :8000
# Kill the process
kill -9 <PID>
```

### Database Issues
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
python manage.py populate_data
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

## Contributing

This is a school project. Feel free to extend it with:
- More lessons and exercises
- Additional programming languages
- Quiz functionality
- Discussion forums
- Video tutorials
- Certificates

## License

Educational use only.

## Contact

For questions about this project, contact the developer.
