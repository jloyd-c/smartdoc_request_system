# SmartDoc Request System (SDRS)

Cloud-Based Intelligent Document Request and Tracking System with Data Analytics for Educational Institutions.

![Status](https://img.shields.io/badge/status-in%20development-yellow)
![Python](https://img.shields.io/badge/python-3.13.2-blue)
![Django](https://img.shields.io/badge/django-6.0.3-green)
![React](https://img.shields.io/badge/react-18.2-blue)

---

## Overview

SmartDoc Request System modernizes academic document processing for educational institutions. Students can submit and track document requests (transcripts, certificates, enrollment verifications) online, while staff efficiently manages processing with predictive analytics for estimated completion times.

### Key Features

 **For Students**
- Submit document requests online 24/7
- Real-time status tracking with progress visualization
- View complete request history
- Email notifications for status updates

 **For Registrar Staff**
- Centralized request management dashboard
- Update request statuses efficiently
- Process multiple requests with bulk actions
- Workload distribution and queue management

 **For Administrators**
- Comprehensive analytics dashboard
- Processing time predictions using historical data
- Performance monitoring and reporting
- System usage statistics

---

## Architecture

```
┌─────────────┐         ┌─────────────┐         ┌──────────────┐
│   React     │   ◄───► │   Django    │   ◄───► │  PostgreSQL  │
│  Frontend   │   API   │   Backend   │   ORM   │   Database   │
└─────────────┘         └─────────────┘         └──────────────┘
     Vercel                 Render                    Render
```

**Technology Stack:**

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Frontend** | React 18.2 + Vite + Tailwind CSS | User interface |
| **Backend** | Django 6.0.3 + DRF | REST API server |
| **Database** | PostgreSQL (Prod) / SQLite (Dev) | Data storage |
| **Authentication** | JWT (Simple JWT) | Secure auth |
| **Deployment** | Vercel + Render | Cloud hosting |

---

## Quick Start

### Prerequisites

- **Backend**: Python 3.13.2+, pip
- **Frontend**: Node.js 18+, npm
- **Database**: SQLite (dev) / PostgreSQL (prod)

### Backend Setup

```bash
cd backend
python -m venv venv
venv\Scripts\activate  # Windows | source venv/bin/activate (Mac/Linux)
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Backend runs at:** `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

**Frontend runs at:** `http://localhost:5173`

### Access Points

- **Frontend App**: http://localhost:5173
- **Backend API**: http://localhost:8000/api
- **Admin Panel**: http://localhost:8000/admin

**Detailed Setup**: See [Backend Setup](./backend/docs/SETUP.md) | [Frontend Setup](./frontend/docs/SETUP.md)

---

## User Roles

The system supports three distinct user roles:

| Role | Permissions | Access |
|------|------------|--------|
| **Student** | Submit requests, track status, view history | Student Dashboard |
| **Staff** | Process requests, update statuses, manage queue | Staff Dashboard |
| **Admin** | View analytics, generate reports, monitor system | Analytics Dashboard |

---

## Project Structure

```
SmartDoc Request System/
├── backend/                    # Django REST API
│   ├── config/                # Project settings
│   │   └── settings/         # Modular settings (dev/prod)
│   ├── apps/                 # Django applications
│   │   ├── users/           # User authentication & roles
│   │   ├── requests/        # Document request management
│   │   ├── analytics/       # Processing time predictions
│   │   └── notifications/   # Email notifications
│   ├── docs/                # Backend documentation
│   └── requirements.txt     # Python dependencies
│
├── frontend/                  # React Application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Page components (by role)
│   │   ├── services/       # API service functions
│   │   ├── hooks/          # Custom React hooks
│   │   ├── context/        # State management
│   │   └── routes/         # Route configuration
│   ├── docs/               # Frontend documentation
│   └── package.json        # Node dependencies
│
└── docs/                     # Shared documentation
    ├── ARCHITECTURE.md      # System design
    ├── CONTRIBUTING.md      # Contribution guide
    └── USER_GUIDE.md        # End-user manual
```

---

## Documentation

### Backend Documentation
- [Setup Guide](./backend/docs/SETUP.md) - Installation and configuration
- [API Reference](./backend/docs/API.md) - REST API endpoints
- [Database Schema](./backend/docs/DATABASE.md) - Data models
- [Deployment](./backend/docs/DEPLOYMENT.md) - Production deployment

### Frontend Documentation
- [Setup Guide](./frontend/docs/SETUP.md) - Installation and configuration
- [Components](./frontend/docs/COMPONENTS.md) - UI component library
- [Styling Guide](./frontend/docs/STYLING.md) - Design system
- [Deployment](./frontend/docs/DEPLOYMENT.md) - Production deployment

### Project Documentation
- [Architecture](./docs/ARCHITECTURE.md) - System architecture and design decisions
- [Contributing](./docs/CONTRIBUTING.md) - How to contribute to the project
- [User Guide](./docs/USER_GUIDE.md) - End-user documentation

---

## Testing

### Backend Tests
```bash
cd backend
python manage.py test
```

### Frontend Tests
```bash
cd frontend
npm test
```

---

## Deployment

### Production Deployment

**Backend**: Deployed on [Render](https://render.com) (Free tier)
**Frontend**: Deployed on [Vercel](https://vercel.com) (Free tier)
**Database**: PostgreSQL on Render (Free tier)

**Total Cost**: $0/month 

See deployment guides:
- [Backend Deployment](./backend/docs/DEPLOYMENT.md)
- [Frontend Deployment](./frontend/docs/DEPLOYMENT.md)

---

## Contributing

This is an academic project. Contributions, issues, and feature requests are welcome!

See [CONTRIBUTING.md](./docs/CONTRIBUTING.md) for guidelines.

---

## License

This project is developed as an academic project for educational purposes.

**Academic Project** - 2026

---

## Authors

- **Jhon loyd E. Canaria** - Initial work and development

---

## Acknowledgments

- Educational institution requirements analysis
- Modern cloud computing best practices
- Data analytics and predictive modeling integration
- Open-source community tools and libraries

---

## Support

For questions or issues:
- Open an issue on GitHub
- Contact: jhonloydcanaria4@gmail.com

---

## Roadmap

- [x] Project setup and structure
- [x] User authentication with JWT
- [x] Custom user model with roles
- [ ] Document request CRUD operations
- [ ] Processing time prediction algorithm
- [ ] Email notification system
- [ ] Analytics dashboard
- [ ] Production deployment
- [ ] User acceptance testing
