# Deploy to PythonAnywhere - Step by Step Guide

## Prerequisites
- PythonAnywhere account (free): https://www.pythonanywhere.com/registration/register/beginner/
- Your project files ready

## Step-by-Step Deployment

### Step 1: Create PythonAnywhere Account
1. Go to https://www.pythonanywhere.com
2. Click "Start running Python online in less than a minute!"
3. Choose **Beginner account** (Free)
4. Complete registration
5. Verify your email

---

### Step 2: Upload Your Code to GitHub (Easiest Method)

**Option A: Using GitHub (Recommended)**

On your local machine:

```bash
cd /home/davolcano/python-elearning

# Initialize git if not already done
git init

# Create .gitignore
cat > .gitignore << 'EOF'
*.pyc
__pycache__/
db.sqlite3
venv/
*.log
.env
media/
staticfiles/
EOF

# Add all files
git add .
git commit -m "Initial commit - Python E-Learning Platform"

# Create a GitHub repository at github.com and then:
git remote add origin https://github.com/YOUR_USERNAME/python-elearning.git
git branch -M main
git push -u origin main
```

**Option B: Direct Upload (Alternative)**
- ZIP your project folder (excluding venv/ and db.sqlite3)
- Upload via PythonAnywhere's Files tab

---

### Step 3: Clone/Upload to PythonAnywhere

1. **Login to PythonAnywhere**
2. **Open a Bash console**: Dashboard → "$ Bash" button
3. **Clone your repository**:

```bash
# Clone from GitHub
git clone https://github.com/YOUR_USERNAME/python-elearning.git
cd python-elearning

# Or if you uploaded a ZIP, extract it:
# unzip python-elearning.zip
# cd python-elearning
```

---

### Step 4: Set Up Virtual Environment

In the PythonAnywhere Bash console:

```bash
# Create virtual environment (Python 3.10 recommended on free tier)
mkvirtualenv --python=/usr/bin/python3.10 mysite-venv

# Activate it
workon mysite-venv

# Install dependencies
pip install -r requirements.txt
```

---

### Step 5: Set Up Database

```bash
# Make sure you're in the project directory
cd ~/python-elearning

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser
# Enter username: admin
# Enter email: your-email@example.com
# Enter password: (choose a secure password)

# Load sample data
python manage.py populate_data

# Collect static files
python manage.py collectstatic --noinput
```

---

### Step 6: Configure Web App

1. **Go to Web tab** in PythonAnywhere dashboard
2. **Click "Add a new web app"**
3. **Choose "Manual configuration"** (NOT Django wizard)
4. **Select Python 3.10**
5. Click through to create

---

### Step 7: Configure WSGI File

1. In the **Web tab**, find "Code" section
2. Click on **WSGI configuration file** link
3. **Delete all existing content**
4. **Paste this configuration**:

```python
import os
import sys

# Add your project directory to the sys.path
project_home = '/home/YOUR_USERNAME/python-elearning'
if project_home not in sys.path:
    sys.path.insert(0, project_home)

# Set environment variable to tell Django where settings are
os.environ['DJANGO_SETTINGS_MODULE'] = 'mysite.settings'

# Activate virtual environment
activate_this = '/home/YOUR_USERNAME/.virtualenvs/mysite-venv/bin/activate_this.py'
with open(activate_this) as f:
    exec(f.read(), {'__file__': activate_this})

# Import Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

**IMPORTANT**: Replace `YOUR_USERNAME` with your actual PythonAnywhere username (appears in the path at top of editor)

5. **Save the file** (Ctrl+S or click Save button)

---

### Step 8: Configure Static Files

In the **Web tab**, scroll to "Static files" section:

Add these entries:

| URL | Directory |
|-----|-----------|
| `/static/` | `/home/YOUR_USERNAME/python-elearning/staticfiles` |
| `/media/` | `/home/YOUR_USERNAME/python-elearning/media` |

(Replace YOUR_USERNAME with your actual username)

---

### Step 9: Set Virtual Environment Path

In the **Web tab**, find "Virtualenv" section:

Enter: `/home/YOUR_USERNAME/.virtualenvs/mysite-venv`

(Replace YOUR_USERNAME with your actual username)

---

### Step 10: Update Django Settings (Important!)

Go back to Bash console:

```bash
cd ~/python-elearning
nano mysite/settings.py
```

Update these settings:

```python
# Find and update:
DEBUG = False  # Change from True to False

# Find ALLOWED_HOSTS and update:
ALLOWED_HOSTS = ['YOUR_USERNAME.pythonanywhere.com']
```

Save and exit (Ctrl+X, then Y, then Enter)

---

### Step 11: Reload Web App

1. Go to **Web tab**
2. Click the big green **"Reload YOUR_USERNAME.pythonanywhere.com"** button
3. Wait for reload to complete

---

### Step 12: Test Your Site!

Visit: `https://YOUR_USERNAME.pythonanywhere.com`

You should see your Python E-Learning Platform!

**Login URLs:**
- Main site: `https://YOUR_USERNAME.pythonanywhere.com`
- Admin: `https://YOUR_USERNAME.pythonanywhere.com/admin`

---

## Troubleshooting

### Error: "Something went wrong :-("

**Check Error Logs:**
1. Go to Web tab
2. Scroll down to "Log files"
3. Click on **Error log**
4. Look for error messages

**Common Issues:**

**1. Import Error / Module Not Found**
```bash
# Reinstall requirements
workon mysite-venv
cd ~/python-elearning
pip install -r requirements.txt
```

**2. Static Files Not Loading**
```bash
cd ~/python-elearning
python manage.py collectstatic --noinput
# Then reload web app
```

**3. Database Errors**
```bash
cd ~/python-elearning
python manage.py migrate
python manage.py populate_data
```

**4. WSGI Configuration Error**
- Double-check all paths have correct username
- Make sure no typos in WSGI file
- Verify virtual environment path exists

**5. 502 Bad Gateway**
- Check error log for details
- Verify WSGI file is correct
- Make sure virtual environment is activated

---

## Post-Deployment

### Update ALLOWED_HOSTS (Security)

```bash
nano ~/python-elearning/mysite/settings.py
```

Change:
```python
ALLOWED_HOSTS = ['yourusername.pythonanywhere.com']
```

### Update SECRET_KEY (Security)

Generate a new secret key:
```bash
python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Update in settings.py

### Reload after changes:
Web tab → Reload button

---

## Updating Your Site Later

When you make changes:

```bash
# On PythonAnywhere Bash console:
cd ~/python-elearning
git pull origin main  # If using GitHub

# Activate virtualenv
workon mysite-venv

# Update dependencies if needed
pip install -r requirements.txt

# Run migrations if models changed
python manage.py migrate

# Collect static files if changed
python manage.py collectstatic --noinput

# Then reload web app from Web tab
```

---

## Free Tier Limitations

- ✅ 512MB disk space
- ✅ One web app
- ✅ 100 second CPU time per day
- ⚠️ No HTTPS on custom domains (pythonanywhere.com subdomain is HTTPS)
- ⚠️ Always-on tasks not included

---

## Success! 🎉

Your site is now live at:
**https://YOUR_USERNAME.pythonanywhere.com**

Share this URL with your students and start teaching Python!

---

## Need Help?

- PythonAnywhere Help: https://help.pythonanywhere.com
- PythonAnywhere Forums: https://www.pythonanywhere.com/forums/
- Django Documentation: https://docs.djangoproject.com
