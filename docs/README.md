# SmartDoc Request System - Backend

Django REST API for the SmartDoc Request System (SDRS).

## Quick Links

- [Setup Guide](./docs/SETUP.md)
- [API Documentation](./docs/API.md)
- [Database Schema](./docs/DATABASE.md)
- [Deployment Guide](./docs/DEPLOYMENT.md)

## Tech Stack

- **Framework**: Django 6.0.3
- **API**: Django REST Framework 3.16.1
- **Database**: SQLite (Development) / PostgreSQL (Production)
- **Authentication**: JWT (djangorestframework-simplejwt)
- **Python Version**: 3.13.2

## Project Structure

backend/
├── config/                 # Django project settings
│   ├── settings/
│   │   ├── base.py        # Shared settings
│   │   ├── development.py # Dev settings (SQLite)
│   │   └── production.py  # Prod settings (PostgreSQL)
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── users/             # User authentication & roles
│   ├── requests/          # Document request management
│   ├── analytics/         # Processing time estimation
│   └── notifications/     # Email notifications
├── docs/                  # Documentation
├── manage.py
└── requirements.txt

## Quick Start
```bashInstall dependencies
pip install -r requirements.txtRun migrations
python manage.py migrateCreate superuser
python manage.py createsuperuserRun server
python manage.py runserver

See [Setup Guide](./docs/SETUP.md) for detailed instructions.

## User Roles

- **Student**: Submit and track document requests
- **Staff**: Process and manage requests  
- **Admin**: View analytics and system performance

## License

Academic Project - 2026