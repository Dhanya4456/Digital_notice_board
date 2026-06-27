# Schedule Reminder Emails - Windows Task Scheduler Guide

## 📧 Overview

This guide shows how to schedule automated reminder emails every 30 minutes using **Windows Task Scheduler** (no Celery needed).

---

## 🚀 Quick Setup (5 Steps)

### **Step 1: Test the Script**

First, verify the reminder script works:

```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
python send_reminders.py
```

You should see output like:
```
============================================================
Starting Drive Response Reminder Job
Time: 2026-03-04 02:45:00
============================================================
Found 2 active drive(s)
✅ Reminders sent: 5
❌ Errors: 0
============================================================
```

### **Step 2: Create Batch File**

The batch file `run_reminders.bat` is already created. It contains:

```batch
@echo off
cd /d "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
python send_reminders.py
```

### **Step 3: Open Task Scheduler**

1. Press `Win + R`
2. Type: `taskschd.msc`
3. Press Enter

### **Step 4: Create New Task**

1. Click **"Create Task"** (not "Create Basic Task")
2. **General Tab:**
   - Name: `Digital Notice Board - Send Reminders`
   - Description: `Send email reminders to students every 30 minutes`
   - Select: **"Run whether user is logged on or not"**
   - Check: **"Run with highest privileges"**

3. **Triggers Tab:**
   - Click **"New"**
   - Begin the task: **"On a schedule"**
   - Settings: **"Daily"**
   - Start: Today's date, 09:00:00 AM
   - Check: **"Repeat task every"** → Select **30 minutes**
   - For a duration of: **Indefinitely**
   - Check: **"Enabled"**
   - Click **"OK"**

4. **Actions Tab:**
   - Click **"New"**
   - Action: **"Start a program"**
   - Program/script: `python`
   - Add arguments: `send_reminders.py`
   - Start in: `C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP`
   - Click **"OK"**

5. **Conditions Tab:**
   - Uncheck: **"Start the task only if the computer is on AC power"**
   - Check: **"Wake the computer to run this task"** (optional)

6. **Settings Tab:**
   - Check: **"Allow task to be run on demand"**
   - Check: **"Run task as soon as possible after a scheduled start is missed"**
   - If the task fails, restart every: **5 minutes**
   - Attempt to restart up to: **3 times**

7. Click **"OK"** and enter your Windows password if prompted

### **Step 5: Test the Task**

1. In Task Scheduler, find your task
2. Right-click → **"Run"**
3. Check the log file: `reminder_emails.log`
4. Verify emails were sent

---

## 📋 Alternative Schedules

### **Every 15 Minutes**
In Triggers → Repeat task every: **15 minutes**

### **Every Hour**
In Triggers → Repeat task every: **1 hour**

### **Only During Work Hours (9 AM - 6 PM)**
In Triggers:
- Start: 09:00:00 AM
- Repeat every: 30 minutes
- For a duration of: **9 hours** (will stop at 6 PM)
- Create another trigger for next day

### **Weekdays Only**
In Triggers → Weekly:
- Check: Mon, Tue, Wed, Thu, Fri
- Repeat every: 30 minutes

---

## 📊 Monitor Reminder Emails

### **Check Log File**

View the log:
```bash
type reminder_emails.log
```

Or open in notepad:
```bash
notepad reminder_emails.log
```

### **Log Contents Show:**
- When reminders run
- How many active drives found
- Which students received emails
- Any errors that occurred
- Success/failure count

### **Example Log:**
```
2026-03-04 09:00:00 - INFO - ============================================================
2026-03-04 09:00:00 - INFO - Starting Drive Response Reminder Job
2026-03-04 09:00:00 - INFO - Found 3 active drive(s)
2026-03-04 09:00:05 - INFO - ✅ Sent reminder to student1@email.com for drive: Software Engineer
2026-03-04 09:00:08 - INFO - ✅ Sent reminder to student2@email.com for drive: Data Analyst
2026-03-04 09:00:10 - INFO - ✅ Reminders sent: 2
```

---

## 🔧 Troubleshooting

### **Task Not Running?**

1. **Check Task History:**
   - Task Scheduler → View → **Enable All Tasks History**
   - Right-click task → **Properties** → **History** tab

2. **Verify Python Path:**
   ```bash
   where python
   ```
   Use full path in Task Scheduler if needed:
   ```
   C:\Users\AL56034\AppData\Local\Programs\Python\Python312\python.exe
   ```

3. **Test Manually:**
   - Right-click task → **Run**
   - Check `reminder_emails.log` for output

### **Emails Not Sending?**

1. **Run script manually:**
   ```bash
   python send_reminders.py
   ```

2. **Check log for errors**

3. **Verify Gmail SMTP:**
   ```bash
   python test_email.py
   ```

### **Task Runs But No Emails?**

Check if there are:
- Active drives
- Eligible students
- Students who haven't responded

Run manually to see output:
```bash
python send_reminders.py
```

---

## 🎯 Manual Testing

### **Send Reminders Now:**
```bash
python send_reminders.py
```

### **Check Active Drives:**
```bash
python manage.py shell
```
```python
from admin_app.models import Drive
from django.utils import timezone

active = Drive.objects.filter(status='Active', last_date__gt=timezone.now())
print(f"Active drives: {active.count()}")
for drive in active:
    print(f"  - {drive.company_name}: {drive.title}")
```

### **Check Eligible Students:**
```python
from student_app.models import StudentProfile

students = StudentProfile.objects.filter(is_approved=True)
print(f"Approved students: {students.count()}")
```

---

## 📱 Email Notifications

Students will receive:
- Beautiful HTML email
- Company and drive details
- Deadline information
- Direct link to respond
- Professional formatting

---

## ⚙️ Advanced Options

### **Run Only When Django Server is Running**

Add condition in batch file:
```batch
@echo off
tasklist /FI "IMAGENAME eq python.exe" 2>NUL | find /I /N "python.exe">NUL
if "%ERRORLEVEL%"=="0" (
    cd /d "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
    python send_reminders.py
) else (
    echo Django server not running, skipping reminders
)
```

### **Send Summary Email to Admin**

Modify `send_reminders.py` to email admin with summary after each run.

### **Limit Reminder Frequency**

Track reminder count in database to avoid spamming students.

---

## 🔄 Disable/Enable Task

### **Disable:**
- Task Scheduler → Right-click task → **Disable**

### **Enable:**
- Task Scheduler → Right-click task → **Enable**

### **Delete:**
- Task Scheduler → Right-click task → **Delete**

---

## ✅ Advantages Over Celery

| Feature | Windows Task Scheduler | Celery |
|---------|----------------------|--------|
| Setup Complexity | ⭐ Simple | ⭐⭐⭐ Complex |
| Dependencies | None | Redis/RabbitMQ |
| Reliability | ⭐⭐⭐ High | ⭐⭐ Medium |
| Monitoring | Built-in logs | Requires setup |
| Windows Integration | ⭐⭐⭐ Native | ⭐ Limited |

---

## 📝 Summary

1. ✅ Script created: `send_reminders.py`
2. ✅ Batch file created: `run_reminders.bat`
3. ✅ Schedule in Task Scheduler (every 30 minutes)
4. ✅ Monitor via `reminder_emails.log`
5. ✅ No Celery/Redis needed!

---

**Last Updated:** March 4, 2026  
**Status:** Production Ready ✅
