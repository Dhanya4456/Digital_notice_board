# Digital Notice Board - Enhancement Setup Guide

## Overview
This guide covers the setup and configuration for the newly implemented enhancements:
1. Student self-registration with admin approval
2. Email notifications and password reset functionality
3. Automated hourly email reminders for pending drive responses
4. Enhanced UI/UX improvements

## Prerequisites

### Required Software
- Python 3.12+
- PostgreSQL or SQLite
- SMTP Email Server access (Gmail, SendGrid, etc.)

**Note:** Redis is NOT required - Celery uses Django's database as the message broker.

## Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and update the following settings:

```env
# Email Configuration (REQUIRED)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
DEFAULT_FROM_EMAIL=noreply@digitalnoticeboard.com

# Site Configuration
SITE_URL=http://localhost:8000
```

**For Gmail:**
1. Enable 2-Factor Authentication
2. Generate an App Password: https://myaccount.google.com/apppasswords
3. Use the App Password in `EMAIL_HOST_PASSWORD`

### 3. No Additional Services Required

Celery now uses Django's database as the message broker, so **no Redis installation is needed**.

### 4. Run Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

**Important:** The new migrations will add the following fields:
- `StudentProfile`: email, phone, roll_number, is_approved, approved_by, approved_at
- `AdminProfile`: email
- New model: `DriveResponseReminder`

### 5. Update Existing Data (If Applicable)

If you have existing student/admin profiles without email addresses, you'll need to update them:

```bash
python manage.py shell
```

```python
from student_app.models import StudentProfile
from admin_app.models import AdminProfile

# Update student emails
for student in StudentProfile.objects.filter(email__isnull=True):
    student.email = f"{student.user.username}@example.com"
    student.roll_number = f"ROLL{student.id:04d}"
    student.is_approved = True  # Approve existing students
    student.save()

# Update admin emails
for admin in AdminProfile.objects.filter(email__isnull=True):
    admin.email = f"{admin.user.username}@admin.com"
    admin.save()
```

### 6. Start Django and Celery Services

Open **three separate terminals** (no Redis needed):

**Terminal 1 - Django Server:**
```bash
python manage.py runserver
```

**Terminal 2 - Celery Worker:**
```bash
celery -A digital_notice_board worker --loglevel=info --pool=solo
```

**Terminal 3 - Celery Beat (Scheduler):**
```bash
celery -A digital_notice_board beat --loglevel=info
```

## New Features Usage

### 1. Student Self-Registration

**URL:** `http://localhost:8000/student/register/`

**Process:**
1. Student fills registration form with:
   - Username, Email, Password
   - Name, Phone, Roll Number
   - Department, Year, CGPA
2. Account is created but **inactive** (cannot login)
3. Student receives confirmation message
4. Admin receives notification of pending registration

**Admin Approval:**
1. Admin logs in and navigates to "Manage Students"
2. Filter by "Pending Approval"
3. Click on student to view details
4. Click "Approve" or "Reject" with reason
5. Student receives email notification of decision
6. If approved, student can now login

### 2. Password Reset

**URL:** `http://localhost:8000/password-reset/`

**Process:**
1. User enters their email address
2. System sends password reset link via email
3. User clicks link and sets new password
4. User can login with new password

**Note:** Email must be configured for this to work.

### 3. Automated Email Reminders

**How it Works:**
- Celery Beat runs hourly (at minute 0)
- Checks for students with pending drive responses
- Sends reminder emails to eligible students who haven't responded
- Tracks reminder count in `DriveResponseReminder` model
- Stops sending when student responds (Opt-In or Opt-Out)

**To Test:**
1. Create an active drive
2. Ensure student is eligible but hasn't responded
3. Wait for the hourly task or manually trigger:
   ```bash
   python manage.py shell
   ```
   ```python
   from admin_app.tasks import send_drive_response_reminders
   send_drive_response_reminders()
   ```

### 4. Admin Student Management

**Features:**
- View all students with search and filters
- Filter by approval status (Pending/Approved)
- View student details and response history
- Approve/Reject registrations
- Edit student profiles
- Track approval history

**URLs:**
- Manage Students: `/admin-panel/students/`
- Student Detail: `/admin-panel/students/<id>/`
- Approve: `/admin-panel/students/<id>/approve/`
- Reject: `/admin-panel/students/<id>/reject/`

## Email Templates

The system sends the following automated emails:

### 1. Registration Approval
- **Subject:** "Registration Approved - Digital Notice Board"
- **Content:** Welcome message with login credentials
- **Trigger:** Admin approves student registration

### 2. Registration Rejection
- **Subject:** "Registration Status - Digital Notice Board"
- **Content:** Rejection reason and contact information
- **Trigger:** Admin rejects student registration

### 3. Drive Response Reminder
- **Subject:** "Reminder: Response Pending for [Company] Placement Drive"
- **Content:** Drive details, eligibility info, reminder count
- **Trigger:** Hourly Celery task for unanswered drives

### 4. New Drive Notification
- **Subject:** "New Placement Drive: [Company]"
- **Content:** Drive details and eligibility criteria
- **Trigger:** Admin creates new active drive (optional)

## Troubleshooting

### Email Not Sending

**Check:**
1. Email configuration in `.env`
2. SMTP server credentials
3. Firewall/antivirus blocking port 587
4. Check Django logs for errors

**Test Email:**
```bash
python manage.py shell
```
```python
from django.core.mail import send_mail
send_mail(
    'Test Subject',
    'Test message',
    'from@example.com',
    ['to@example.com'],
    fail_silently=False,
)
```

### Celery Not Running

**Check:**
1. Database migrations are complete: `python manage.py migrate`
2. Celery worker is running
3. Celery beat is running
4. Check Celery logs for errors

**View Scheduled Tasks:**
```bash
python manage.py shell
```
```python
from django_celery_beat.models import PeriodicTask
for task in PeriodicTask.objects.all():
    print(f"{task.name}: {task.enabled}")
```

### Migration Errors

**If you get unique constraint errors:**
```bash
# Drop and recreate database (DEVELOPMENT ONLY)
python manage.py flush
python manage.py migrate
python manage.py createsuperuser
```

**Or manually fix:**
```bash
python manage.py shell
```
```python
from student_app.models import StudentProfile
# Add unique emails/roll numbers to existing records
```

### Celery Connection Issues

**If Celery worker fails to start:**
1. Ensure migrations are run: `python manage.py migrate`
2. Check that `django_celery_beat` and `django_celery_results` are in `INSTALLED_APPS`
3. Restart the Celery worker

## Production Deployment

### Additional Steps for Production:

1. **Use PostgreSQL instead of SQLite**
2. **Set DEBUG=False in settings**
3. **Use environment variables for all secrets**
4. **Configure proper email service (SendGrid, AWS SES, etc.)**
5. **Use supervisor or systemd for Celery**
6. **Set up proper logging**
7. **Use HTTPS (SSL certificates)**
8. **Configure ALLOWED_HOSTS**

### Celery in Production (systemd example):

**celery-worker.service:**
```ini
[Unit]
Description=Celery Worker
After=network.target

[Service]
Type=forking
User=www-data
Group=www-data
WorkingDirectory=/path/to/project
ExecStart=/path/to/venv/bin/celery -A digital_notice_board worker --loglevel=info

[Install]
WantedBy=multi-user.target
```

**celery-beat.service:**
```ini
[Unit]
Description=Celery Beat
After=network.target

[Service]
Type=simple
User=www-data
Group=www-data
WorkingDirectory=/path/to/project
ExecStart=/path/to/venv/bin/celery -A digital_notice_board beat --loglevel=info

[Install]
WantedBy=multi-user.target
```

## Testing Checklist

- [ ] Student can register successfully
- [ ] Registration creates inactive user account
- [ ] Admin can see pending registrations
- [ ] Admin can approve student registration
- [ ] Student receives approval email
- [ ] Approved student can login
- [ ] Admin can reject registration with reason
- [ ] Rejected student receives email
- [ ] Password reset link works
- [ ] Password reset email is sent
- [ ] Celery worker is running
- [ ] Celery beat is running
- [ ] Hourly reminder emails are sent
- [ ] Reminders stop after student responds
- [ ] Email tracking works correctly

## Support

For issues or questions:
1. Check Django logs: `python manage.py runserver` output
2. Check Celery logs: Celery worker/beat terminal output
3. Check Redis: `redis-cli monitor`
4. Review email server logs

## Summary of Changes

### Models Updated:
- `StudentProfile`: Added email, phone, roll_number, approval fields
- `AdminProfile`: Added email field
- `DriveResponseReminder`: New model for tracking email reminders

### New Views:
- `student_register`: Student self-registration
- `approve_student`: Admin approves registration
- `reject_student`: Admin rejects registration
- Password reset views (Django built-in)

### New URLs:
- `/student/register/`: Student registration
- `/password-reset/`: Password reset flow
- `/admin-panel/students/`: Student management
- `/admin-panel/students/<id>/approve/`: Approve student
- `/admin-panel/students/<id>/reject/`: Reject student

### New Celery Tasks:
- `send_drive_response_reminders`: Hourly reminder task
- `send_drive_reminder_email`: Individual reminder email
- `send_registration_approval_email`: Approval notification
- `send_registration_rejection_email`: Rejection notification
- `send_new_drive_notification`: New drive notification

### Configuration Files:
- `digital_notice_board/celery.py`: Celery configuration
- `admin_app/tasks.py`: Celery tasks
- `.env.example`: Updated with email and Celery settings
