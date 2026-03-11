# SmartDoc Request System - Backend

Django REST API for the SmartDoc Request System (SDRS).

---

## Documentation

- **[Setup Guide](./docs/SETUP.md)** - Complete installation instructions
- **[API Documentation](./docs/API.md)** - REST API endpoints reference
- **[Database Schema](./docs/DATABASE.md)** - Data models and relationships
- **[Deployment Guide](./docs/DEPLOYMENT.md)** - Production deployment steps

---

## Quick Start

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Start server
python manage.py runserver
```

Server starts at: **http://localhost:8000**

---

## Tech Stack

| Technology | Version | Purpose |
|-----------|---------|---------|
| Django | 6.0.3 | Web framework |
| Django REST Framework | 3.16.1 | API framework |
| PostgreSQL | Latest | Production database |
| SQLite | Built-in | Development database |
| JWT | 5.5.1 | Authentication |
| Python | 3.13.2 | Programming language |

---

## Project Structure

```
backend/
├── config/                    # Django project configuration
│   ├── settings/
│   │   ├── __init__.py
│   │   ├── base.py           # Shared settings
│   │   ├── development.py    # Dev settings (SQLite, DEBUG=True)
│   │   └── production.py     # Prod settings (PostgreSQL, DEBUG=False)
│   ├── urls.py               # URL routing
│   ├── wsgi.py              # WSGI application
│   └── asgi.py              # ASGI application
│
├── apps/                      # Django applications
│   ├── users/                # User authentication & management
│   │   ├── models.py         # Custom User model with roles
│   │   ├── serializers.py    # API serializers
│   │   ├── views.py          # API views
│   │   ├── permissions.py    # Custom permissions
│   │   └── urls.py           # URL routes
│   │
│   ├── requests/             # Document request management
│   │   ├── models.py         # DocumentRequest model
│   │   ├── serializers.py
│   │   ├── views.py
│   │   ├── filters.py        # Request filtering
│   │   └── urls.py
│   │
│   ├── analytics/            # Processing time predictions
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── utils.py          # Analytics calculations
│   │   └── urls.py
│   │
│   └── notifications/        # Email notifications
│       ├── models.py
│       ├── tasks.py          # Background tasks
│       └── utils.py          # Email utilities
│
├── docs/                      # Documentation
│   ├── SETUP.md
│   ├── API.md
│   ├── DATABASE.md
│   └── DEPLOYMENT.md
│
├── manage.py                  # Django management script
├── requirements.txt           # Python dependencies
├── .env.example              # Environment variables template
└── README.md                 # This file
```

---

## User Roles

The system implements three user roles:

### Student
- Submit document requests
- Track request status
- View request history
- Update profile

### Staff (Registrar Office)
- View all requests
- Process documents
- Update request statuses
- Manage workload

### Admin (System Administrator)
- View analytics dashboard
- Monitor system performance
- Generate reports
- System configuration (**analytics only**)

---

## Environment Variables

Create `.env` file in the backend root:

```env
# Django Settings
DEBUG=True
SECRET_KEY=your-secret-key-here
ALLOWED_HOSTS=localhost,127.0.0.1

# Database
DATABASE_URL=sqlite:///db.sqlite3

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://127.0.0.1:5173

# Email (Optional for development)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

---

## Testing

```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test apps.users

# Check code coverage
coverage run --source='.' manage.py test
coverage report
```

---

## Common Commands

```bash
# Check for issues
python manage.py check

# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Run Django shell
python manage.py shell

# Collect static files (production)
python manage.py collectstatic
```

---

## API Endpoints

### Authentication
- `POST /api/auth/register/` - Register new user
- `POST /api/auth/login/` - Login and get JWT tokens
- `POST /api/auth/refresh/` - Refresh access token
- `GET /api/auth/profile/` - Get user profile

### Requests
- `GET /api/requests/` - List requests (filtered by role)
- `POST /api/requests/` - Create new request
- `GET /api/requests/{id}/` - Get request details
- `PATCH /api/requests/{id}/` - Update request
- `DELETE /api/requests/{id}/` - Delete request

### Analytics (Admin only)
- `GET /api/analytics/dashboard/` - Dashboard statistics
- `GET /api/analytics/processing-time/` - Time estimates

**Full API Documentation**: [docs/API.md](./docs/API.md)

---

## Deployment

The backend is deployed on **Render** (free tier).

**Production URL**: `https://your-app.onrender.com`

See [docs/DEPLOYMENT.md](./docs/DEPLOYMENT.md) for complete deployment guide.

---

## Development Guidelines

### Code Style
- Follow PEP 8 guidelines
- Use meaningful variable names
- Add docstrings to functions and classes
- Keep functions small and focused

### Commit Messages
```
feat: Add new feature
fix: Bug fix
docs: Documentation update
style: Code style changes
refactor: Code refactoring
test: Add tests
chore: Maintenance tasks
```

---

## Troubleshooting

### Common Issues

**Issue**: `ModuleNotFoundError`
```bash
# Solution: Activate virtual environment
venv\Scripts\activate
```

**Issue**: `ImproperlyConfigured`
```bash
# Solution: Check .env file exists and is configured
cp .env.example .env
```

**Issue**: Database errors
```bash
# Solution: Run migrations
python manage.py migrate
```

**Issue**: Static files not loading
```bash
# Solution: Collect static files
python manage.py collectstatic --noinput
```

---

## Support

For backend-specific issues:
- Check [docs/SETUP.md](./docs/SETUP.md)
- Open an issue on GitHub
- Review Django documentation

---

## License

Academic Project - 2026
