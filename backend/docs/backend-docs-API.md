# API Documentation

Complete REST API reference for SmartDoc Request System backend.

---

## 📋 Table of Contents

- [Base URL](#base-url)
- [Authentication](#authentication)
- [Error Handling](#error-handling)
- [Authentication Endpoints](#authentication-endpoints)
- [Document Request Endpoints](#document-request-endpoints)
- [Response Examples](#response-examples)

---

## Base URL

**Development**: `http://localhost:8000/api`  
**Production**: `https://your-backend.onrender.com/api`

---

## Authentication

All endpoints (except login) require **JWT authentication**.

### Request Headers

```http
Authorization: Bearer <access_token>
Content-Type: application/json
```

### Token Expiration

- **Access Token**: 1 hour
- **Refresh Token**: 7 days

When access token expires, use the refresh endpoint to get a new one.

---

## Error Handling

### Standard Error Response Format

```json
{
  "detail": "Error message here"
}
```

### HTTP Status Codes

| Code | Meaning | Description |
|------|---------|-------------|
| 200 | OK | Request successful |
| 201 | Created | Resource created successfully |
| 204 | No Content | Successful deletion |
| 400 | Bad Request | Invalid input data |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Insufficient permissions |
| 404 | Not Found | Resource not found |
| 500 | Server Error | Internal server error |

---

## Authentication Endpoints

### 1. Login

Get JWT tokens for authentication.

**Endpoint**: `POST /api/auth/login/`

**Request Body**:
```json
{
  "username": "john_student",
  "password": "testpass123"
}
```

**Success Response** (200 OK):
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user": {
    "id": 2,
    "username": "john_student",
    "email": "john@student.com",
    "role": "student",
    "full_name": "John Doe"
  }
}
```

**Error Response** (401 Unauthorized):
```json
{
  "detail": "No active account found with the given credentials"
}
```

---

### 2. Refresh Token

Get a new access token using refresh token.

**Endpoint**: `POST /api/auth/refresh/`

**Request Body**:
```json
{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Success Response** (200 OK):
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

## Document Request Endpoints

### 1. List All Requests

Get all document requests (filtered by user role).

**Endpoint**: `GET /api/requests/`

**Authentication**: Required

**Query Parameters**:
- `status` (optional) - Filter by status: `pending`, `under_review`, `processing`, `ready`, `completed`, `rejected`, `cancelled`
- `document_type` (optional) - Filter by type: `transcript`, `certificate`, `enrollment`, `diploma`, `recommendation`, `other`
- `purpose` (optional) - Filter by purpose: `employment`, `further_study`, `scholarship`, `personal`, `transfer`, `other`
- `search` (optional) - Search in request_id and notes
- `ordering` (optional) - Order by: `created_at`, `-created_at`, `updated_at`, `estimated_completion`
- `page` (optional) - Page number (default: 1)
- `page_size` (optional) - Items per page (default: 10)

**Example Request**:
```http
GET /api/requests/?status=pending&page=1&page_size=10
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Success Response** (200 OK):
```json
{
  "count": 25,
  "next": "http://localhost:8000/api/requests/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "request_id": "REQ-2026-0001",
      "user": 2,
      "user_details": {
        "id": 2,
        "username": "john_student",
        "email": "john@student.com",
        "full_name": "John Doe",
        "role": "student"
      },
      "document_type": "transcript",
      "document_type_display": "Official Transcript",
      "status": "pending",
      "status_display": "Pending",
      "copies": 2,
      "purpose": "employment",
      "purpose_display": "Employment",
      "delivery_method": "pickup",
      "delivery_method_display": "Pickup at Registrar Office",
      "notes": "Need for job application",
      "processed_by": null,
      "processed_by_details": null,
      "rejection_reason": null,
      "created_at": "2026-03-11T10:54:57.744672Z",
      "updated_at": "2026-03-11T10:54:57.744672Z",
      "estimated_completion": null,
      "completed_at": null,
      "processing_time": null,
      "is_overdue": false,
      "status_history": []
    }
  ]
}
```

**Notes**:
- Students see only their own requests
- Staff and Admin see all requests

---

### 2. Create Request

Create a new document request (Students only).

**Endpoint**: `POST /api/requests/`

**Authentication**: Required (Student role)

**Request Body**:
```json
{
  "document_type": "transcript",
  "copies": 2,
  "purpose": "employment",
  "delivery_method": "pickup",
  "notes": "Need for job application - Urgent!"
}
```

**Field Descriptions**:

| Field | Type | Required | Options |
|-------|------|----------|---------|
| document_type | string | Yes | `transcript`, `certificate`, `enrollment`, `diploma`, `recommendation`, `other` |
| copies | integer | No | Default: 1, Min: 1 |
| purpose | string | Yes | `employment`, `further_study`, `scholarship`, `personal`, `transfer`, `other` |
| delivery_method | string | No | Default: `pickup`. Options: `pickup`, `email`, `mail` |
| notes | string | No | Additional information or special instructions |

**Success Response** (201 Created):
```json
{
  "id": 1,
  "request_id": "REQ-2026-0001",
  "user": 2,
  "user_details": {
    "id": 2,
    "username": "john_student",
    "email": "john@student.com",
    "full_name": "John Doe",
    "role": "student"
  },
  "document_type": "transcript",
  "document_type_display": "Official Transcript",
  "status": "pending",
  "status_display": "Pending",
  "copies": 2,
  "purpose": "employment",
  "purpose_display": "Employment",
  "delivery_method": "pickup",
  "delivery_method_display": "Pickup at Registrar Office",
  "notes": "Need for job application - Urgent!",
  "processed_by": null,
  "processed_by_details": null,
  "rejection_reason": null,
  "created_at": "2026-03-11T10:54:57.744672Z",
  "updated_at": "2026-03-11T10:54:57.744672Z",
  "estimated_completion": null,
  "completed_at": null,
  "processing_time": null,
  "is_overdue": false,
  "status_history": []
}
```

**Error Response** (400 Bad Request):
```json
{
  "document_type": ["This field is required."],
  "purpose": ["This field is required."]
}
```

---

### 3. Get Request Details

Get detailed information about a specific request.

**Endpoint**: `GET /api/requests/{id}/`

**Authentication**: Required

**Path Parameters**:
- `id` - Request ID (integer)

**Example Request**:
```http
GET /api/requests/1/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

**Success Response** (200 OK):
```json
{
  "id": 1,
  "request_id": "REQ-2026-0001",
  "user": 2,
  "user_details": {
    "id": 2,
    "username": "john_student",
    "email": "john@student.com",
    "full_name": "John Doe",
    "role": "student"
  },
  "document_type": "transcript",
  "document_type_display": "Official Transcript",
  "status": "processing",
  "status_display": "Processing",
  "copies": 2,
  "purpose": "employment",
  "purpose_display": "Employment",
  "delivery_method": "pickup",
  "delivery_method_display": "Pickup at Registrar Office",
  "notes": "Started processing your transcript request",
  "processed_by": 3,
  "processed_by_details": {
    "id": 3,
    "username": "jane_staff",
    "email": "jane@staff.com",
    "full_name": "Jane Smith",
    "role": "staff"
  },
  "rejection_reason": null,
  "created_at": "2026-03-11T10:54:57.744672Z",
  "updated_at": "2026-03-11T11:40:24.563998Z",
  "estimated_completion": "2026-03-20",
  "completed_at": null,
  "processing_time": null,
  "is_overdue": false,
  "status_history": [
    {
      "id": 1,
      "old_status": "pending",
      "new_status": "processing",
      "changed_by": 3,
      "changed_by_details": {
        "id": 3,
        "username": "jane_staff",
        "email": "jane@staff.com",
        "full_name": "Jane Smith",
        "role": "staff"
      },
      "notes": "Started processing your transcript request",
      "changed_at": "2026-03-11T11:40:24.583958Z"
    }
  ]
}
```

**Error Response** (404 Not Found):
```json
{
  "detail": "Not found."
}
```

**Notes**:
- Students can only view their own requests
- Staff can view any request

---

### 4. Update Request Status

Update the status of a request (Staff only).

**Endpoint**: `PATCH /api/requests/{id}/update_status/`

**Authentication**: Required (Staff or Admin role)

**Path Parameters**:
- `id` - Request ID (integer)

**Request Body**:
```json
{
  "status": "processing",
  "notes": "Started processing your transcript request",
  "estimated_completion": "2026-03-20"
}
```

**Field Descriptions**:

| Field | Type | Required | Options |
|-------|------|----------|---------|
| status | string | Yes | `pending`, `under_review`, `processing`, `ready`, `completed`, `rejected`, `cancelled` |
| notes | string | No | Additional notes about the status change |
| estimated_completion | date | No | Format: `YYYY-MM-DD` |
| rejection_reason | string | No | Required if status is `rejected` |

**Success Response** (200 OK):
```json
{
  "status": "processing",
  "processed_by": 3,
  "rejection_reason": null,
  "estimated_completion": "2026-03-20",
  "notes": "Started processing your transcript request"
}
```

**Error Response** (403 Forbidden):
```json
{
  "detail": "You do not have permission to perform this action."
}
```

**Notes**:
- Automatically sets `processed_by` to current staff member
- Creates entry in status history
- Sets `completed_at` timestamp when status changes to `completed`

---

### 5. Cancel Request

Cancel a pending request (soft delete).

**Endpoint**: `DELETE /api/requests/{id}/`

**Authentication**: Required (Request owner only)

**Path Parameters**:
- `id` - Request ID (integer)

**Success Response** (204 No Content):
```
(Empty body)
```

**Error Response** (400 Bad Request):
```json
{
  "detail": "Only pending requests can be cancelled."
}
```

**Notes**:
- Does not actually delete the request from database
- Changes status to `cancelled`
- Can only cancel requests with status `pending` or `under_review`

---

### 6. My Requests

Get all requests for the current user.

**Endpoint**: `GET /api/requests/my-requests/`

**Authentication**: Required

**Query Parameters**: Same as "List All Requests"

**Success Response** (200 OK):
```json
{
  "count": 5,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "request_id": "REQ-2026-0001",
      "status": "processing",
      ...
    }
  ]
}
```

**Notes**:
- Returns only requests created by the authenticated user
- Useful for student dashboard

---

### 7. Request Statistics

Get statistics about requests.

**Endpoint**: `GET /api/requests/statistics/`

**Authentication**: Required

**Success Response** (200 OK):
```json
{
  "total": 25,
  "pending": 5,
  "under_review": 3,
  "processing": 8,
  "ready": 2,
  "completed": 6,
  "rejected": 1,
  "cancelled": 0
}
```

**Notes**:
- Students see statistics for their own requests only
- Staff/Admin see statistics for all requests

---

## Response Examples

### Successful Create Request

**Request**:
```http
POST /api/requests/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "document_type": "transcript",
  "copies": 2,
  "purpose": "employment",
  "delivery_method": "pickup",
  "notes": "Need for job application"
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "request_id": "REQ-2026-0001",
  "status": "pending",
  "document_type_display": "Official Transcript",
  "created_at": "2026-03-11T10:54:57.744672Z"
}
```

---

### Staff Updates Status

**Request**:
```http
PATCH /api/requests/1/update_status/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "status": "completed",
  "notes": "Document ready for pickup"
}
```

**Response** (200 OK):
```json
{
  "status": "completed",
  "processed_by": 3,
  "notes": "Document ready for pickup",
  "completed_at": "2026-03-15T14:30:00.000000Z"
}
```

---

### Invalid Authentication

**Request**:
```http
GET /api/requests/
Authorization: Bearer invalid_token_here
```

**Response** (401 Unauthorized):
```json
{
  "detail": "Given token not valid for any token type",
  "code": "token_not_valid",
  "messages": [
    {
      "token_class": "AccessToken",
      "token_type": "access",
      "message": "Token is invalid or expired"
    }
  ]
}
```

---

### Permission Denied

**Request** (Student trying to update status):
```http
PATCH /api/requests/1/update_status/
Authorization: Bearer <student_token>
```

**Response** (403 Forbidden):
```json
{
  "detail": "You do not have permission to perform this action."
}
```

---

## Data Models

### Document Types

| Value | Display Name |
|-------|--------------|
| `transcript` | Official Transcript |
| `certificate` | Certificate of Completion |
| `enrollment` | Enrollment Verification |
| `diploma` | Diploma Copy |
| `recommendation` | Recommendation Letter |
| `other` | Other Document |

### Request Status

| Value | Display Name | Description |
|-------|--------------|-------------|
| `pending` | Pending | Newly submitted, awaiting review |
| `under_review` | Under Review | Staff is reviewing the request |
| `processing` | Processing | Document is being prepared |
| `ready` | Ready for Pickup | Document is ready |
| `completed` | Completed | Request fulfilled |
| `rejected` | Rejected | Request was rejected |
| `cancelled` | Cancelled | User cancelled the request |

### Purpose

| Value | Display Name |
|-------|--------------|
| `employment` | Employment |
| `further_study` | Further Education |
| `scholarship` | Scholarship Application |
| `personal` | Personal Record |
| `transfer` | School Transfer |
| `other` | Other |

### Delivery Method

| Value | Display Name |
|-------|--------------|
| `pickup` | Pickup at Registrar Office |
| `email` | Email (Digital Copy) |
| `mail` | Mail to Address |

---

## Rate Limiting

**Current**: No rate limiting implemented

**Planned**: 
- Anonymous: 100 requests/hour
- Authenticated: 1000 requests/hour

---

## Pagination

All list endpoints support pagination.

**Default**: 10 items per page

**Query Parameters**:
- `page` - Page number (starts at 1)
- `page_size` - Items per page (max: 100)

**Example**:
```
GET /api/requests/?page=2&page_size=20
```

---

## Testing

### Using curl

```bash
# Login
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"john_student","password":"testpass123"}'

# Create request
curl -X POST http://localhost:8000/api/requests/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"document_type":"transcript","copies":2,"purpose":"employment","delivery_method":"pickup"}'
```

### Using Postman

See the exported Postman collection in `/docs/SmartDoc_API.postman_collection.json`

---

## Changelog

### Version 1.0.0 (March 11, 2026)

**Initial Release**
- Authentication with JWT
- Document request CRUD operations
- Role-based permissions (Student, Staff, Admin)
- Status tracking with history
- Auto-generated request IDs
- Filtering and search
- Statistics endpoint

---

## Support

For API issues or questions:
- Check this documentation
- Review error messages in response
- Contact: your.email@example.com

---

**Last Updated**: March 11, 2026
