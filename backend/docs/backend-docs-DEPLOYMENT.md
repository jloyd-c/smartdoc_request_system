# Deployment Guide

Production deployment guide for SmartDoc Request System backend on Render.

---

## 📋 Table of Contents

- [Deployment Platform](#deployment-platform)
- [Pre-Deployment Checklist](#pre-deployment-checklist)
- [Render Deployment](#render-deployment)
- [Environment Variables](#environment-variables)
- [Database Setup](#database-setup)
- [Post-Deployment](#post-deployment)
- [Monitoring](#monitoring)
- [Troubleshooting](#troubleshooting)

---

## Deployment Platform

**Platform**: [Render](https://render.com)  
**Tier**: Free  
**Cost**: $0/month

### Why Render?

✅ **Free PostgreSQL database** (100 GB bandwidth/month)  
✅ **Free web service** (sleeps after 15 min inactivity)  
✅ **Automatic deploys** from GitHub  
✅ **HTTPS included**  
✅ **Easy to use**

### Limitations (Free Tier)

⚠️ **Sleeps after 15 minutes** of inactivity (wakes in ~30 seconds)  
⚠️ **512 MB RAM**  
⚠️ **Limited to 100 GB bandwidth/month**  
⚠️ **Shared CPU**

Perfect for academic projects and MVPs!

---

## Pre-Deployment Checklist

### ✅ Step 1: Prepare Code for Production

#### Update `requirements.txt`

Add production dependencies:
```bash
pip install gunicorn whitenoise dj-database-url
pip freeze > requirements.txt
```

Your `requirements.txt` should include:
```
asgiref==3.11.1
dj-database-url==2.1.0
Django==6.0.3
django-cors-headers==4.9.0
django-filter==24.x
djangorestframework==3.16.1
djangorestframework-simplejwt==5.5.1
gunicorn==21.2.0
psycopg2==2.9.11
PyJWT==2.11.0
python-dotenv==1.2.2
sqlparse==0.5.5
tzdata==2025.3
whitenoise==6.6.0
```

---

#### Create `build.sh` (Build Script)

Create `backend/build.sh`:
```bash
#!/usr/bin/env bash
# exit on error
set -o errexit

pip install -r requirements.txt

python manage.py collectstatic --no-input
python manage.py migrate
```

Make it executable:
```bash
chmod +x build.sh
```

---

#### Update Production Settings

Ensure `config/settings/production.py` is configured:
```python
import os
import dj_database_url
from .base import *

DEBUG = False

SECRET_KEY = os.environ.get('SECRET_KEY')

ALLOWED_HOSTS = os.environ.get('ALLOWED_HOSTS', '').split(',')

# Database
DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL'),
        conn_max_age=600,
        conn_health_checks=True,
        ssl_require=True,
    )
}

# CORS
CORS_ALLOWED_ORIGINS = os.environ.get('CORS_ALLOWED_ORIGINS', '').split(',')
CORS_ALLOW_CREDENTIALS = True

# Static files
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATIC_URL = '/static/'
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Security
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

---

### ✅ Step 2: Push to GitHub

```bash
git add .
git commit -m "Prepare for production deployment"
git push origin main
```

Make sure your repository is:
- ✅ Pushed to GitHub
- ✅ Public or Private (both work)
- ✅ Up to date with latest changes

---

## Render Deployment

### Step 1: Create Render Account

1. Go to https://render.com
2. Click **"Get Started"**
3. Sign up with **GitHub**
4. Authorize Render to access your repositories

---

### Step 2: Create PostgreSQL Database

1. Click **"New +"** → **"PostgreSQL"**
2. Configure:
   - **Name**: `smartdoc-db`
   - **Database**: `smartdoc`
   - **User**: `smartdoc_user`
   - **Region**: Choose closest to you
   - **PostgreSQL Version**: 15 (or latest)
   - **Plan**: Free
3. Click **"Create Database"**
4. **Wait** ~2 minutes for database to provision
5. **Copy the Internal Database URL** (you'll need this later)

Example Internal URL:
```
postgresql://smartdoc_user:password@dpg-xyz/smartdoc
```

---

### Step 3: Create Web Service

1. Click **"New +"** → **"Web Service"**
2. Click **"Build and deploy from a Git repository"**
3. Connect your GitHub repository
4. Select **"smartdoc-request-system"** repository

---

### Step 4: Configure Web Service

**Basic Settings**:
- **Name**: `smartdoc-api`
- **Region**: Same as database
- **Branch**: `main`
- **Root Directory**: `backend`
- **Runtime**: Python 3
- **Build Command**: `./build.sh`
- **Start Command**: `gunicorn config.wsgi:application`

**Advanced Settings**:
- **Plan**: Free
- **Auto-Deploy**: Yes (deploys on every push to main)

---

### Step 5: Add Environment Variables

Click **"Environment"** tab and add:

```env
PYTHON_VERSION=3.13.2
DJANGO_SETTINGS_MODULE=config.settings.production
SECRET_KEY=<generate-strong-secret-key>
DEBUG=False
ALLOWED_HOSTS=.onrender.com
DATABASE_URL=<paste-internal-database-url>
CORS_ALLOWED_ORIGINS=https://your-frontend.vercel.app
```

**Generate SECRET_KEY**:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

**Important Variables**:

| Variable | Value | Description |
|----------|-------|-------------|
| `PYTHON_VERSION` | `3.13.2` | Python version |
| `DJANGO_SETTINGS_MODULE` | `config.settings.production` | Use production settings |
| `SECRET_KEY` | `<random-string>` | Django secret key |
| `DEBUG` | `False` | Disable debug mode |
| `ALLOWED_HOSTS` | `.onrender.com` | Allow Render hosts |
| `DATABASE_URL` | `postgresql://...` | Database connection |
| `CORS_ALLOWED_ORIGINS` | `https://...` | Frontend URL |

---

### Step 6: Deploy

1. Click **"Create Web Service"**
2. **Wait** for deployment (~5-10 minutes)
3. Watch the build logs

**Expected logs**:
```
==> Building...
Installing dependencies from requirements.txt
...
Collecting static files...
Running migrations...
...
==> Build successful!
==> Starting service...
Listening on 0.0.0.0:10000
```

---

### Step 7: Get Your URL

After deployment succeeds:
```
https://smartdoc-api.onrender.com
```

This is your **production API URL**!

---

## Environment Variables

### Required Variables

```env
# Python & Django
PYTHON_VERSION=3.13.2
DJANGO_SETTINGS_MODULE=config.settings.production

# Security
SECRET_KEY=your-secret-key-here
DEBUG=False

# Hosts
ALLOWED_HOSTS=.onrender.com

# Database
DATABASE_URL=postgresql://user:pass@host:5432/db

# CORS
CORS_ALLOWED_ORIGINS=https://your-frontend.vercel.app
```

### Optional Variables

```env
# Email (if using email notifications)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@smartdoc.com
```

---

## Database Setup

### Step 1: Run Migrations

Migrations run automatically during deployment via `build.sh`.

To manually run migrations:

1. Go to your web service dashboard
2. Click **"Shell"** tab
3. Run:
```bash
python manage.py migrate
```

---

### Step 2: Create Superuser

1. Open **Shell** in Render dashboard
2. Run:
```bash
python manage.py createsuperuser
```

3. Follow prompts:
```
Username: admin
Email: admin@school.com
Password: ********
Password (again): ********
Role: admin
```

---

### Step 3: Verify Database

In Shell:
```bash
python manage.py shell
```

```python
from apps.users.models import User
User.objects.count()  # Should show 1 (superuser)
```

---

## Post-Deployment

### Step 1: Test API Endpoints

**Test in browser**:
```
https://smartdoc-api.onrender.com/admin
https://smartdoc-api.onrender.com/api/requests/
```

**Test with curl**:
```bash
curl https://smartdoc-api.onrender.com/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"your-password"}'
```

---

### Step 2: Create Test Data

In Render Shell:
```bash
python manage.py shell
```

```python
from apps.users.models import User

# Create student
student = User.objects.create_user(
    username='demo_student',
    email='demo@student.com',
    password='demo123',
    role='student',
    first_name='Demo',
    last_name='Student',
    student_id='2024-99999'
)

# Create staff
staff = User.objects.create_user(
    username='demo_staff',
    email='demo@staff.com',
    password='demo123',
    role='staff',
    first_name='Demo',
    last_name='Staff'
)

print("Test users created!")
```

---

### Step 3: Update Frontend

Update frontend `.env` to point to production API:
```env
VITE_API_URL=https://smartdoc-api.onrender.com/api
```

---

## Monitoring

### Render Dashboard

**Metrics tab** shows:
- CPU usage
- Memory usage
- Request count
- Response times

**Logs tab** shows:
- Application logs
- Error messages
- Request logs

---

### View Logs

1. Go to web service dashboard
2. Click **"Logs"** tab
3. See real-time logs

**Filter logs**:
- Show only errors
- Search for specific text
- Download logs

---

### Check Service Status

**Service Health**:
```bash
curl https://smartdoc-api.onrender.com/api/requests/
```

Should return 401 (authentication required) or 200 (if no auth required).

---

## Troubleshooting

### Issue 1: Build Failed

**Check build logs** for errors:
- Missing dependencies?
- Syntax errors?
- Migration issues?

**Common fixes**:
```bash
# Update requirements.txt
pip freeze > requirements.txt

# Push changes
git add requirements.txt
git commit -m "Update dependencies"
git push origin main
```

Render will auto-deploy on push.

---

### Issue 2: Application Error (500)

**Check logs** in Render dashboard.

**Common causes**:
- `SECRET_KEY` not set
- `DATABASE_URL` incorrect
- Missing migrations
- Static files not collected

**Fix**:
1. Verify all environment variables
2. Check `ALLOWED_HOSTS` includes `.onrender.com`
3. Run migrations manually in Shell

---

### Issue 3: Database Connection Failed

**Check**:
- Is `DATABASE_URL` correct?
- Is database running?
- Network issues?

**Fix**:
1. Go to database dashboard
2. Copy **Internal Database URL** (not External)
3. Update `DATABASE_URL` in web service environment
4. Redeploy

---

### Issue 4: CORS Errors

**Symptom**: Frontend can't connect to backend

**Fix**:
1. Check `CORS_ALLOWED_ORIGINS` in environment variables
2. Must include frontend URL: `https://your-app.vercel.app`
3. No trailing slash!
4. Redeploy after changing

---

### Issue 5: Service Sleeps

**Symptom**: First request takes 30 seconds

**Cause**: Free tier sleeps after 15 min inactivity

**Solutions**:
- **Accept it** (it's free!)
- **Upgrade** to paid plan ($7/month, no sleeping)
- **Keep-alive service** (external pinger)

---

## Updating the Application

### Make Changes Locally

```bash
# Make your changes
git add .
git commit -m "Add new feature"
git push origin main
```

**Render automatically deploys** on every push to `main`!

---

### Manual Deployment

1. Go to web service dashboard
2. Click **"Manual Deploy"**
3. Select branch
4. Click **"Deploy"**

---

### Rollback

1. Go to **"Events"** tab
2. Find successful deployment
3. Click **"Rollback to this version"**

---

## Production Checklist

### Before Going Live

- [ ] `DEBUG=False`
- [ ] Strong `SECRET_KEY` set
- [ ] `ALLOWED_HOSTS` configured
- [ ] Database backed up
- [ ] HTTPS enabled (automatic on Render)
- [ ] CORS configured for frontend
- [ ] Static files collected
- [ ] Migrations applied
- [ ] Superuser created
- [ ] Test all endpoints
- [ ] Error logging configured
- [ ] Environment variables secured

---

### Security Best Practices

✅ **Never commit secrets** to Git  
✅ **Use environment variables** for sensitive data  
✅ **Keep dependencies updated**  
✅ **Use HTTPS only**  
✅ **Set strong passwords**  
✅ **Enable CSRF protection**  
✅ **Validate all inputs**

---

## Cost Breakdown

### Free Tier (Current)

| Service | Cost |
|---------|------|
| Web Service (Free) | $0 |
| PostgreSQL (Free) | $0 |
| **Total** | **$0/month** |

**Limitations**:
- Service sleeps after 15 min
- 512 MB RAM
- 100 GB bandwidth/month

---

### Paid Tier (If Needed)

| Service | Cost |
|---------|------|
| Starter Web Service | $7/month |
| Starter PostgreSQL | $7/month |
| **Total** | **$14/month** |

**Benefits**:
- No sleeping
- 512 MB RAM
- Faster response
- More bandwidth

---

## Backup & Recovery

### Database Backup

**Automatic backups** are included with PostgreSQL on Render.

**Manual backup**:
1. Go to database dashboard
2. Click **"Backups"** tab
3. Click **"Create Backup"**

**Download backup**:
```bash
pg_dump DATABASE_URL > backup.sql
```

---

### Restore from Backup

```bash
psql DATABASE_URL < backup.sql
```

---

## Custom Domain (Optional)

### Add Custom Domain

1. Go to web service dashboard
2. Click **"Settings"**
3. Scroll to **"Custom Domains"**
4. Click **"Add Custom Domain"**
5. Enter: `api.yourdomain.com`
6. Add CNAME record in your DNS:
   ```
   CNAME: api
   Value: smartdoc-api.onrender.com
   ```

**Free SSL** is automatically provisioned!

---

## Monitoring & Alerts

### Set Up Alerts

1. Go to web service dashboard
2. Click **"Notifications"**
3. Add email or Slack webhook
4. Configure alerts for:
   - Deployment success/failure
   - Service down
   - High error rate

---

## Performance Optimization

### Tips for Free Tier

1. **Optimize queries** - Use `select_related()` and `prefetch_related()`
2. **Add database indexes** - On frequently queried fields
3. **Cache responses** - Use Django caching
4. **Compress responses** - Enable gzip
5. **Limit page size** - Don't return 1000s of records

---

## Next Steps

After deployment:

1. ✅ Test all API endpoints
2. ✅ Create test data
3. ✅ Update frontend to use production API
4. ✅ Deploy frontend to Vercel
5. ✅ Test end-to-end flow
6. ✅ Monitor logs and metrics

---

## Support

**Render Documentation**: https://render.com/docs  
**Django Deployment Guide**: https://docs.djangoproject.com/en/stable/howto/deployment/

**Issues?**
- Check Render status: https://status.render.com/
- Review logs in dashboard
- Check environment variables
- Contact: your.email@example.com

---

**Last Updated**: March 11, 2026
