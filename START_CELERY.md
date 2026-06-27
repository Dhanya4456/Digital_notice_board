# How to Enable Automated Email Reminders (Every 30 Minutes)

## 📧 Overview

The system is configured to send automated email reminders to students who haven't responded to placement drives **every 30 minutes**. To enable this, you need to run Celery worker and Celery beat.

---

## 🚀 Quick Start

### **Step 1: Open 3 Terminal Windows**

You need to run these commands in **separate terminal windows**:

#### **Terminal 1: Django Server**
```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
python manage.py runserver
```

#### **Terminal 2: Celery Worker**
```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
celery -A digital_notice_board worker -l info --pool=solo
```

#### **Terminal 3: Celery Beat (Scheduler)**
```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
celery -A digital_notice_board beat -l info
```

---

## 📋 What Each Component Does

### **Django Server**
- Runs the web application
- Handles user requests
- Serves web pages

### **Celery Worker**
- Processes background tasks
- Sends emails asynchronously
- Handles queued jobs

### **Celery Beat**
- Scheduler for periodic tasks
- Triggers reminder emails every 30 minutes
- Runs at: **:00 and :30** of every hour (e.g., 2:00, 2:30, 3:00, 3:30)

---

## ⏰ Reminder Schedule

**Current Configuration:** Every 30 minutes

The system will check for:
1. All active placement drives
2. Students eligible for each drive
3. Students who haven't responded yet
4. Send email reminders to those students

**Example Timeline:**
- 2:00 PM - Reminders sent
- 2:30 PM - Reminders sent
- 3:00 PM - Reminders sent
- 3:30 PM - Reminders sent
- And so on...

---

## 🔧 Customizing the Schedule

To change the frequency, edit `digital_notice_board/celery.py`:

### **Every 15 minutes:**
```python
'schedule': crontab(minute='*/15'),
```

### **Every hour:**
```python
'schedule': crontab(minute=0),
```

### **Every 2 hours:**
```python
'schedule': crontab(minute=0, hour='*/2'),
```

### **Specific times (e.g., 9 AM and 5 PM daily):**
```python
'schedule': crontab(minute=0, hour='9,17'),
```

---

## 📊 Monitoring

### **Check Celery Worker Status:**
Look for this in Terminal 2:
```
[tasks]
  . admin_app.tasks.send_drive_response_reminders
  . admin_app.tasks.send_drive_reminder_email
  . admin_app.tasks.send_registration_approval_email
  . admin_app.tasks.send_registration_rejection_email

[2026-03-04 02:00:00: INFO/MainProcess] celery@HOSTNAME ready.
```

### **Check Celery Beat Status:**
Look for this in Terminal 3:
```
Scheduler: Starting...
LocalTime -> 2026-03-04 02:00:00
Configuration ->
    . send-drive-response-reminders-every-30-minutes (admin_app.tasks.send_drive_response_reminders)
```

### **When Reminders Run:**
You'll see in Terminal 2:
```
[2026-03-04 02:00:00: INFO/MainProcess] Task admin_app.tasks.send_drive_response_reminders[...] received
[2026-03-04 02:00:05: INFO/ForkPoolWorker-1] Sent 15 drive response reminders
[2026-03-04 02:00:05: INFO/ForkPoolWorker-1] Task admin_app.tasks.send_drive_response_reminders[...] succeeded
```

---

## 🛠️ Troubleshooting

### **Issue: Celery worker won't start**
**Solution:** Use `--pool=solo` flag (required for Windows):
```bash
celery -A digital_notice_board worker -l info --pool=solo
```

### **Issue: "No module named 'celery'"**
**Solution:** Install Celery:
```bash
pip install celery django-celery-beat django-celery-results
```

### **Issue: Reminders not sending**
**Check:**
1. ✅ Is Celery worker running?
2. ✅ Is Celery beat running?
3. ✅ Are there active drives?
4. ✅ Are there eligible students who haven't responded?
5. ✅ Is Gmail SMTP configured in `.env`?

### **Issue: Database locked errors**
**Solution:** The system uses database-backed broker, which is fine for development. For production, consider Redis:
```bash
pip install redis
```

Then update `.env`:
```env
CELERY_BROKER_URL=redis://localhost:6379/0
```

---

## 📧 Email Configuration

Make sure your `.env` file has Gmail configured:

```env
EMAIL_HOST_USER=mailforcharlieaura@gmail.com
EMAIL_HOST_PASSWORD=xhwbfavhaedztgul
DEFAULT_FROM_EMAIL=Digital Notice Board <mailforcharlieaura@gmail.com>
```

---

## 🎯 Testing Reminders Manually

To test without waiting 30 minutes:

### **Option 1: Run Task Manually**
```bash
python manage.py shell
```

```python
from admin_app.tasks import send_drive_response_reminders
result = send_drive_response_reminders()
print(result)
```

### **Option 2: Change Schedule to 1 Minute**
Edit `celery.py`:
```python
'schedule': crontab(minute='*'),  # Every minute (for testing only!)
```

Then restart Celery beat.

**Remember to change it back after testing!**

---

## 📝 Production Deployment

For production, use a process manager like **Supervisor** or **systemd** to keep Celery running:

### **Example Supervisor Config:**
```ini
[program:celery_worker]
command=celery -A digital_notice_board worker -l info
directory=/path/to/project
user=www-data
autostart=true
autorestart=true

[program:celery_beat]
command=celery -A digital_notice_board beat -l info
directory=/path/to/project
user=www-data
autostart=true
autorestart=true
```

---

## ✅ Verification Checklist

Before going live, verify:

- [ ] Django server is running
- [ ] Celery worker is running
- [ ] Celery beat is running
- [ ] Gmail SMTP is configured
- [ ] Test email sent successfully
- [ ] At least one active drive exists
- [ ] At least one eligible student hasn't responded
- [ ] Check terminal logs for successful task execution

---

## 🔗 Useful Commands

### **Stop All Celery Processes:**
```bash
# Windows
taskkill /F /IM celery.exe

# Linux/Mac
pkill -f celery
```

### **Clear Celery Queue:**
```bash
celery -A digital_notice_board purge
```

### **View Scheduled Tasks:**
```bash
celery -A digital_notice_board inspect scheduled
```

### **View Active Tasks:**
```bash
celery -A digital_notice_board inspect active
```

---

## 📊 Current Configuration Summary

| Setting | Value |
|---------|-------|
| Reminder Frequency | Every 30 minutes |
| Email Backend | Gmail SMTP |
| Celery Broker | Django Database |
| Celery Result Backend | Django Database |
| Task Serializer | JSON |
| Timezone | Asia/Kolkata |

---

**Last Updated:** March 4, 2026  
**Status:** Configured and Ready ✅
