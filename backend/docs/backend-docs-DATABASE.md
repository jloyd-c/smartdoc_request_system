# Database Schema Documentation

Complete database structure for SmartDoc Request System.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Database Configuration](#database-configuration)
- [Models](#models)
- [Relationships](#relationships)
- [Indexes](#indexes)
- [Migrations](#migrations)

---

## Overview

**Development Database**: SQLite (`db.sqlite3`)  
**Production Database**: PostgreSQL (on Render)

**Total Tables**: 3 main tables
- `users` - Custom user model with roles
- `document_requests` - Document request management
- `request_status_history` - Audit trail for status changes

---

## Database Configuration

### Development (SQLite)

Located in: `backend/config/settings/development.py`

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
```

### Production (PostgreSQL)

Located in: `backend/config/settings/production.py`

```python
DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
    )
}
```

---

## Models

### 1. User Model

**App**: `apps.users`  
**Table Name**: `users`  
**Extends**: Django's `AbstractUser`

#### Fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | Integer | PK, Auto | Primary key |
| `username` | String(150) | Unique, Required | Login username |
| `email` | String(254) | Required | Email address |
| `password` | String(128) | Required | Hashed password |
| `first_name` | String(150) | Optional | First name |
| `last_name` | String(150) | Optional | Last name |
| `role` | String(20) | Required, Default: 'student' | User role |
| `student_id` | String(50) | Unique, Nullable | Student ID number |
| `phone_number` | String(20) | Nullable | Contact phone |
| `department` | String(100) | Nullable | Department/Program |
| `is_active` | Boolean | Default: True | Account active status |
| `is_staff` | Boolean | Default: False | Django admin access |
| `is_superuser` | Boolean | Default: False | Superuser privileges |
| `date_joined` | DateTime | Auto | Account creation date |
| `created_at` | DateTime | Auto | Record creation timestamp |
| `updated_at` | DateTime | Auto | Last update timestamp |

#### Role Choices

```python
ROLE_CHOICES = [
    ('student', 'Student'),
    ('staff', 'Staff'),
    ('admin', 'Administrator'),
]
```

#### Methods

```python
def is_student(self) -> bool:
    """Check if user is a student"""
    return self.role == 'student'

def is_staff_member(self) -> bool:
    """Check if user is registrar staff"""
    return self.role == 'staff'

def is_administrator(self) -> bool:
    """Check if user is system administrator"""
    return self.role == 'admin'
```

#### Indexes

- `username` (unique)
- `email`
- `student_id` (unique, sparse)
- `role`

---

### 2. DocumentRequest Model

**App**: `apps.requests`  
**Table Name**: `document_requests`

#### Fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | Integer | PK, Auto | Primary key |
| `user` | ForeignKey | User, CASCADE | Request owner (student) |
| `request_id` | String(20) | Unique, Auto | Human-readable ID (REQ-YYYY-NNNN) |
| `document_type` | String(20) | Required | Type of document |
| `status` | String(20) | Required, Default: 'pending' | Current status |
| `copies` | Integer | Default: 1, Min: 1 | Number of copies |
| `purpose` | String(20) | Required | Purpose of request |
| `delivery_method` | String(20) | Default: 'pickup' | Preferred delivery |
| `notes` | Text | Nullable | Additional notes |
| `processed_by` | ForeignKey | User, SET_NULL | Staff who processed |
| `rejection_reason` | Text | Nullable | Reason if rejected |
| `created_at` | DateTime | Auto | Request submission time |
| `updated_at` | DateTime | Auto | Last update time |
| `estimated_completion` | Date | Nullable | Estimated ready date |
| `completed_at` | DateTime | Nullable | Actual completion time |

#### Document Type Choices

```python
DOCUMENT_TYPE_CHOICES = [
    ('transcript', 'Official Transcript'),
    ('certificate', 'Certificate of Completion'),
    ('enrollment', 'Enrollment Verification'),
    ('diploma', 'Diploma Copy'),
    ('recommendation', 'Recommendation Letter'),
    ('other', 'Other Document'),
]
```

#### Status Choices

```python
STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('under_review', 'Under Review'),
    ('processing', 'Processing'),
    ('ready', 'Ready for Pickup'),
    ('completed', 'Completed'),
    ('rejected', 'Rejected'),
    ('cancelled', 'Cancelled'),
]
```

#### Purpose Choices

```python
PURPOSE_CHOICES = [
    ('employment', 'Employment'),
    ('further_study', 'Further Education'),
    ('scholarship', 'Scholarship Application'),
    ('personal', 'Personal Record'),
    ('transfer', 'School Transfer'),
    ('other', 'Other'),
]
```

#### Delivery Method Choices

```python
DELIVERY_CHOICES = [
    ('pickup', 'Pickup at Registrar Office'),
    ('email', 'Email (Digital Copy)'),
    ('mail', 'Mail to Address'),
]
```

#### Properties

```python
@property
def processing_time(self) -> int | None:
    """Calculate processing time in days"""
    if self.completed_at:
        delta = self.completed_at - self.created_at
        return delta.days
    return None

@property
def is_overdue(self) -> bool:
    """Check if request is overdue"""
    if self.estimated_completion and self.status not in ['completed', 'rejected', 'cancelled']:
        from datetime import date
        return date.today() > self.estimated_completion
    return False
```

#### Auto-Generated Fields

**Request ID Generation**:
```python
def save(self, *args, **kwargs):
    if not self.request_id:
        from datetime import datetime
        year = datetime.now().year
        count = DocumentRequest.objects.filter(
            created_at__year=year
        ).count() + 1
        self.request_id = f"REQ-{year}-{count:04d}"
    
    if self.status == 'completed' and not self.completed_at:
        self.completed_at = timezone.now()
    
    super().save(*args, **kwargs)
```

**Example Request IDs**:
- `REQ-2026-0001`
- `REQ-2026-0002`
- `REQ-2026-0123`

#### Indexes

- `request_id` (unique)
- `user_id, status` (composite)
- `status, created_at` (composite)
- `created_at` (descending, default ordering)

---

### 3. RequestStatusHistory Model

**App**: `apps.requests`  
**Table Name**: `request_status_history`

Tracks all status changes for audit trail.

#### Fields

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| `id` | Integer | PK, Auto | Primary key |
| `request` | ForeignKey | DocumentRequest, CASCADE | Related request |
| `old_status` | String(20) | Required | Previous status |
| `new_status` | String(20) | Required | New status |
| `changed_by` | ForeignKey | User, SET_NULL | Who made the change |
| `notes` | Text | Nullable | Change notes/reason |
| `changed_at` | DateTime | Auto | When change occurred |

#### Purpose

- Complete audit trail
- Track who changed what and when
- Store reason for status changes
- Enable status change analytics

#### Example Entry

```python
{
    "request": DocumentRequest(id=1),
    "old_status": "pending",
    "new_status": "processing",
    "changed_by": User(id=3, username="jane_staff"),
    "notes": "Started processing your transcript request",
    "changed_at": "2026-03-11T11:40:24.583958Z"
}
```

#### Indexes

- `request_id` (foreign key)
- `changed_at` (descending, default ordering)

---

## Relationships

### Entity Relationship Diagram

```
┌──────────────┐
│    User      │
│ (users)      │
└──────┬───────┘
       │ 1
       │
       │ *
┌──────┴──────────────┐
│ DocumentRequest     │
│ (document_requests) │
└──────┬──────────────┘
       │ 1
       │
       │ *
┌──────┴──────────────────────┐
│ RequestStatusHistory        │
│ (request_status_history)    │
└─────────────────────────────┘
```

### Relationship Details

#### User → DocumentRequest (One-to-Many)

**As Request Owner**:
- One user can create many document requests
- Each request belongs to exactly one user
- Relationship: `user.document_requests.all()`
- Delete behavior: `CASCADE` (delete requests if user deleted)

**As Processor**:
- One staff member can process many requests
- Each request can be processed by one staff member
- Relationship: `user.processed_requests.all()`
- Delete behavior: `SET_NULL` (keep request if staff deleted)

#### DocumentRequest → RequestStatusHistory (One-to-Many)

- One request can have many status changes
- Each status change belongs to one request
- Relationship: `request.status_history.all()`
- Delete behavior: `CASCADE` (delete history if request deleted)

#### User → RequestStatusHistory (One-to-Many)

- One user can make many status changes
- Each change is made by one user
- Relationship: `user.status_changes.all()`
- Delete behavior: `SET_NULL` (keep history if user deleted)

---

## Indexes

### Performance Indexes

**Purpose**: Optimize common queries

#### User Table
```sql
CREATE INDEX idx_users_role ON users(role);
CREATE INDEX idx_users_student_id ON users(student_id) WHERE student_id IS NOT NULL;
```

#### DocumentRequest Table
```sql
CREATE INDEX idx_requests_user_status ON document_requests(user_id, status);
CREATE INDEX idx_requests_status_created ON document_requests(status, created_at DESC);
CREATE INDEX idx_requests_request_id ON document_requests(request_id);
```

#### RequestStatusHistory Table
```sql
CREATE INDEX idx_history_request ON request_status_history(request_id);
CREATE INDEX idx_history_changed_at ON request_status_history(changed_at DESC);
```

### Query Optimization

**Common Queries**:

1. **Get user's pending requests**:
```sql
SELECT * FROM document_requests 
WHERE user_id = ? AND status = 'pending'
ORDER BY created_at DESC;
-- Uses: idx_requests_user_status
```

2. **Get all processing requests**:
```sql
SELECT * FROM document_requests 
WHERE status = 'processing'
ORDER BY created_at DESC;
-- Uses: idx_requests_status_created
```

3. **Get request by ID**:
```sql
SELECT * FROM document_requests 
WHERE request_id = 'REQ-2026-0001';
-- Uses: idx_requests_request_id
```

---

## Migrations

### Migration Commands

**Create migrations**:
```bash
python manage.py makemigrations
```

**Apply migrations**:
```bash
python manage.py migrate
```

**View migration status**:
```bash
python manage.py showmigrations
```

**Rollback migration**:
```bash
python manage.py migrate <app_name> <migration_name>
```

### Migration History

#### Initial Migrations

**apps/users/migrations/0001_initial.py**
- Create custom User model
- Add role field
- Add student_id field
- Add phone_number and department fields

**apps/requests/migrations/0001_initial.py**
- Create DocumentRequest model
- Create RequestStatusHistory model
- Set up foreign key relationships
- Create indexes

### Sample Data

#### Create Test Users

```bash
python manage.py shell
```

```python
from apps.users.models import User

# Create student
student = User.objects.create_user(
    username='john_student',
    email='john@student.com',
    password='testpass123',
    role='student',
    first_name='John',
    last_name='Doe',
    student_id='2024-12345'
)

# Create staff
staff = User.objects.create_user(
    username='jane_staff',
    email='jane@staff.com',
    password='testpass123',
    role='staff',
    first_name='Jane',
    last_name='Smith'
)

# Create admin
admin = User.objects.create_superuser(
    username='admin',
    email='admin@school.com',
    password='admin123',
    role='admin'
)
```

#### Create Test Requests

```python
from apps.requests.models import DocumentRequest

# Create request
request = DocumentRequest.objects.create(
    user=student,
    document_type='transcript',
    copies=2,
    purpose='employment',
    delivery_method='pickup',
    notes='Need for job application'
)
```

---

## Database Maintenance

### Backup (SQLite Development)

```bash
# Backup database
cp db.sqlite3 db.sqlite3.backup

# Restore from backup
cp db.sqlite3.backup db.sqlite3
```

### Backup (PostgreSQL Production)

```bash
# Backup
pg_dump -h <host> -U <user> -d <database> > backup.sql

# Restore
psql -h <host> -U <user> -d <database> < backup.sql
```

### Reset Database (Development Only)

```bash
# Delete database
rm db.sqlite3

# Delete migrations (optional)
find . -path "*/migrations/*.py" -not -name "__init__.py" -delete
find . -path "*/migrations/*.pyc" -delete

# Recreate everything
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

---

## Database Statistics

### Expected Growth

| Table | Records/Year | Size/Year |
|-------|--------------|-----------|
| users | ~500 | ~100 KB |
| document_requests | ~10,000 | ~5 MB |
| request_status_history | ~30,000 | ~10 MB |

**Total estimated**: ~15 MB per year

### Query Performance

**Target Response Times**:
- Simple queries (by ID): < 10ms
- List queries (with filters): < 50ms
- Statistics queries: < 100ms
- Complex joins: < 200ms

---

## Security Considerations

### Password Storage

- Uses Django's `PBKDF2` algorithm
- Salted and hashed
- Never stored in plain text

### SQL Injection Prevention

- Django ORM prevents SQL injection
- All queries use parameterized statements
- User input is always escaped

### Access Control

- Row-level security through Django permissions
- Students can only access their own records
- Staff can access all records
- Enforced at application level

---

## Changelog

### Version 1.0.0 (March 11, 2026)

**Initial Schema**
- User model with roles
- DocumentRequest model
- RequestStatusHistory model
- Indexes for performance
- Initial migrations

---

**Last Updated**: March 11, 2026
