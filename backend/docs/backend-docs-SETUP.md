# Backend Setup Guide

Complete installation and configuration guide for SmartDoc Request System backend.

---

## 📋 Table of Contents

- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Server](#running-the-server)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)

---

## Prerequisites

### Required Software

| Software | Version | Purpose |
|----------|---------|---------|
| Python | 3.13.2+ | Programming language |
| pip | Latest | Package manager |
| Git | 2.x+ | Version control |
| PostgreSQL | 17+ (Production) | Production database |

### Operating System

- **Windows**: 10/11
- **macOS**: 10.15+
- **Linux**: Ubuntu 20.04+

---

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/smartdoc-request-system.git
cd smartdoc-request-system/backend
```

---

### Step 2: Create Virtual Environment

**Windows**:
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux**:
```bash
python3 -m venv venv
source venv/bin/activate
```

You should see `(venv)` appear in your terminal.

---

### Step 3: Upgrade pip (Optional but Recommended)

```bash
python -m pip install --upgrade pip
```

---

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

**Installed packages**:
- Django 6.0.3
- djangorestframework 3.16.1
- django-cors-headers 4.9.0
- djangorestframework-simplejwt 5.5.1
- psycopg2 2.9.11
- python-dotenv 1.2.2
- django-filter 24.x
- And their dependencies

**Installation time**: ~2-3 minutes

---

### Step 5: Verify Installation

```bash
python manage.py --version
```

Should output: `6.0.3`

```bash
python manage.py check --deploy
```

Should show configuration warnings (we'll fix these next).

---

## Configuration

### Step 1: Create Environment File

**Copy the example**:
```bash
cp .env.example .env
```

If `.env.example` doesn't exist, create `.env` manually.

---

### Step 2: Configure Environment Variables

Open `.env` in a text editor and configure:

**Development Configuration**:
```env
# Django Settings
DEBUG=True
SECRET_KEY=django-insecure-change-this-in-production-12345
DJANGO_ENV=development

# Allowed Hosts
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite for development)
DATABASE_URL=sqlite:///db.sqlite3

# CORS Settings
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

# Email Settings (Optional for development)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

**Production Configuration** (when deploying):
```env
# Django Settings
DEBUG=False
SECRET_KEY=<generate-a-strong-secret-key>
DJANGO_ENV=production

# Allowed Hosts
ALLOWED_HOSTS=.onrender.com

# Database (PostgreSQL on Render)
DATABASE_URL=postgresql://user:password@host:5432/dbname

# CORS Settings
CORS_ALLOWED_ORIGINS=https://your-frontend.vercel.app

# Email Settings
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

---

### Step 3: Generate Secret Key (Production)

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the output and use it as your `SECRET_KEY`.

---

## Database Setup

### Step 1: Create Migrations

```bash
python manage.py makemigrations
```

**Expected output**:
```
Migrations for 'users':
  apps\users\migrations\0001_initial.py
    - Create model User
Migrations for 'requests':
  apps\requests\migrations\0001_initial.py
    - Create model DocumentRequest
    - Create model RequestStatusHistory
```

---

### Step 2: Apply Migrations

```bash
python manage.py migrate
```

**Expected output**:
```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes, sessions, users, requests
Running migrations:
  Applying contenttypes.0001_initial... OK
  Applying contenttypes.0002_remove_content_type_name... OK
  Applying auth.0001_initial... OK
  ...
  Applying users.0001_initial... OK
  Applying requests.0001_initial... OK
```

This creates all database tables.

---

### Step 3: Create Superuser

```bash
python manage.py createsuperuser
```

**Follow the prompts**:
```
Username: admin
Email address: admin@school.com
Password: ********
Password (again): ********
Role: admin
Superuser created successfully.
```

**Important**: Remember these credentials!

---

### Step 4: Create Test Users (Optional)

```bash
python manage.py shell
```

In the Python shell:
```python
from apps.users.models import User

# Create a student
student = User.objects.create_user(
    username='john_student',
    email='john@student.com',
    password='testpass123',
    role='student',
    first_name='John',
    last_name='Doe',
    student_id='2024-12345'
)
print(f"Created: {student.username}")

# Create a staff member
staff = User.objects.create_user(
    username='jane_staff',
    email='jane@staff.com',
    password='testpass123',
    role='staff',
    first_name='Jane',
    last_name='Smith'
)
print(f"Created: {staff.username}")

# Exit
exit()
```

---

## Running the Server

### Development Server

```bash
python manage.py runserver
```

**Expected output**:
```
🔧 Running in DEVELOPMENT mode
📂 Database: SQLite at C:\...\db.sqlite3
🌐 Allowed origins: ['http://localhost:5173', 'http://127.0.0.1:5173']
System check identified no issues (0 silenced).
March 11, 2026 - 14:30:00
Django version 6.0.3, using settings 'config.settings.development'
Starting development server at http://127.0.0.1:8000/
Quit the server with CTRL-BREAK.
```

---

### Custom Port

```bash
python manage.py runserver 8080
```

Runs on `http://127.0.0.1:8080/`

---

### Access Points

| URL | Purpose |
|-----|---------|
| http://localhost:8000/admin | Django Admin Panel |
| http://localhost:8000/api/requests/ | API Browsable Interface |
| http://localhost:8000/api/auth/login/ | Login Endpoint |

---

## Testing

### Run All Tests

```bash
python manage.py test
```

---

### Run Specific App Tests

```bash
python manage.py test apps.users
python manage.py test apps.requests
```

---

### Run with Coverage

```bash
# Install coverage
pip install coverage

# Run tests with coverage
coverage run --source='.' manage.py test

# View report
coverage report

# Generate HTML report
coverage html
```

Open `htmlcov/index.html` in a browser.

---

### Check for Issues

```bash
python manage.py check
```

Should output:
```
System check identified no issues (0 silenced).
```

---

## Troubleshooting

### Common Issues

#### Issue 1: `ModuleNotFoundError: No module named 'apps'`

**Cause**: Virtual environment not activated

**Solution**:
```bash
# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

---

#### Issue 2: `ImproperlyConfigured: The SECRET_KEY setting must not be empty`

**Cause**: `.env` file missing or not loaded

**Solution**:
```bash
# Check if .env exists
dir .env  # Windows
ls -la .env  # macOS/Linux

# If missing, create it
cp .env.example .env
```

---

#### Issue 3: `django.db.utils.OperationalError: no such table: users`

**Cause**: Migrations not applied

**Solution**:
```bash
python manage.py migrate
```

---

#### Issue 4: `ImportError: cannot import name 'dj_database_url'`

**Cause**: Missing dependency

**Solution**:
```bash
pip install dj-database-url
```

---

#### Issue 5: Port 8000 already in use

**Cause**: Another process using the port

**Solution**:
```bash
# Windows - Find and kill process
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Or use different port
python manage.py runserver 8080
```

---

#### Issue 6: `CORS` errors in browser

**Cause**: Frontend origin not allowed

**Solution**:
Add frontend URL to `.env`:
```env
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

Then restart server.

---

### Database Issues

#### Reset Database (Development Only)

**Warning**: This deletes all data!

```bash
# Windows
del db.sqlite3
del /s *.pyc

# macOS/Linux
rm db.sqlite3
find . -name "*.pyc" -delete

# Recreate
python manage.py migrate
python manage.py createsuperuser
```

---

#### View Database

**Using Django shell**:
```bash
python manage.py shell
```

```python
from apps.users.models import User
from apps.requests.models import DocumentRequest

# View all users
User.objects.all()

# View all requests
DocumentRequest.objects.all()

# Count records
User.objects.count()
DocumentRequest.objects.count()
```

**Using DB Browser (SQLite)**:
1. Download: https://sqlitebrowser.org/
2. Open `db.sqlite3`
3. Browse tables

---

### Dependency Issues

#### Update All Packages

```bash
pip install --upgrade -r requirements.txt
```

#### Reinstall Everything

```bash
pip uninstall -r requirements.txt -y
pip install -r requirements.txt
```

#### Save Current Versions

```bash
pip freeze > requirements.txt
```

---

## Development Workflow

### Daily Workflow

```bash
# 1. Activate virtual environment
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# 2. Pull latest changes (if working in a team)
git pull origin main

# 3. Install any new dependencies
pip install -r requirements.txt

# 4. Apply new migrations
python manage.py migrate

# 5. Run server
python manage.py runserver
```

---

### Making Changes

#### Add New Model

1. Edit `apps/<app_name>/models.py`
2. Create migrations:
   ```bash
   python manage.py makemigrations
   ```
3. Apply migrations:
   ```bash
   python manage.py migrate
   ```
4. Register in admin (optional):
   Edit `apps/<app_name>/admin.py`

---

#### Add New API Endpoint

1. Create serializer in `apps/<app_name>/serializers.py`
2. Create view in `apps/<app_name>/views.py`
3. Add URL in `apps/<app_name>/urls.py`
4. Test with Postman or curl

---

### Code Quality

#### Format Code

```bash
# Install black
pip install black

# Format all Python files
black .
```

#### Lint Code

```bash
# Install flake8
pip install flake8

# Check for issues
flake8 .
```

---

## Environment Variables Reference

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `DEBUG` | No | False | Enable debug mode |
| `SECRET_KEY` | Yes | - | Django secret key |
| `DJANGO_ENV` | No | development | Environment (development/production) |
| `ALLOWED_HOSTS` | Production | localhost | Comma-separated hosts |
| `DATABASE_URL` | No | SQLite | Database connection string |
| `CORS_ALLOWED_ORIGINS` | No | - | Comma-separated frontend URLs |
| `EMAIL_BACKEND` | No | Console | Email backend |
| `EMAIL_HOST` | No | - | SMTP server |
| `EMAIL_PORT` | No | 587 | SMTP port |
| `EMAIL_USE_TLS` | No | True | Use TLS |
| `EMAIL_HOST_USER` | No | - | Email username |
| `EMAIL_HOST_PASSWORD` | No | - | Email password |

---

## Useful Commands

### Django Management Commands

```bash
# Check for issues
python manage.py check

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run server
python manage.py runserver

# Open Python shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic

# Run tests
python manage.py test

# Show migrations
python manage.py showmigrations

# Create new app
python manage.py startapp app_name
```

---

### Virtual Environment Commands

```bash
# Create venv
python -m venv venv

# Activate
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# Deactivate
deactivate

# Delete venv
rmdir /s venv  # Windows
rm -rf venv  # macOS/Linux
```

---

### Git Commands

```bash
# Check status
git status

# Add all changes
git add .

# Commit
git commit -m "Your message"

# Push to GitHub
git push origin main

# Pull latest
git pull origin main

# View history
git log --oneline
```

---

## Next Steps

After setup is complete:

1. ✅ **Test API with Postman** - See [API.md](./API.md)
2. ✅ **Review Database Schema** - See [DATABASE.md](./DATABASE.md)
3. ✅ **Deploy to Production** - See [DEPLOYMENT.md](./DEPLOYMENT.md)
4. ✅ **Connect Frontend** - See frontend documentation

---

## Support

**Issues?**
- Check this documentation
- Review error messages
- Check Django documentation: https://docs.djangoproject.com/
- Check DRF documentation: https://www.django-rest-framework.org/

**Need Help?**
- Open an issue on GitHub
- Contact: your.email@example.com

---

**Last Updated**: March 11, 2026
