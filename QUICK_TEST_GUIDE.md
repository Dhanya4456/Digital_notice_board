# Quick Test - 1 Minute Reminders

## 🧪 Test Setup (Every 1 Minute)

### **Step 1: Open Task Scheduler**
```
Win + R → taskschd.msc → Enter
```

### **Step 2: Create Test Task**

1. Click **"Create Task"**
2. **General Tab:**
   - Name: `Digital Notice Board - Test Reminders (1min)`
   - Check: "Run with highest privileges"

3. **Triggers Tab:**
   - Click "New"
   - Begin: "On a schedule"
   - Daily, starting today
   - **Repeat every: 1 minute**
   - Duration: 1 hour (will auto-stop after 1 hour)
   - Click OK

4. **Actions Tab:**
   - Program: `python`
   - Arguments: `send_reminders.py`
   - Start in: `C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP`
   - Click OK

5. **Conditions Tab:**
   - Uncheck: "Start only if on AC power"

6. Click OK

### **Step 3: Run Test**

Right-click task → **"Run"**

### **Step 4: Monitor**

Watch the log file update every minute:
```bash
type reminder_emails.log
```

Or keep it open in notepad:
```bash
notepad reminder_emails.log
```

---

## 🔄 Change to 30 Minutes Later

### **Method 1: Edit Existing Task**

1. Task Scheduler → Find your task
2. Right-click → **"Properties"**
3. **Triggers Tab** → Double-click the trigger
4. Change: **Repeat every: 30 minutes**
5. Change: Duration: **Indefinitely**
6. Click OK → OK

### **Method 2: Create New Task**

1. Delete test task (1 minute)
2. Create new task with 30-minute schedule
3. Follow same steps but use "30 minutes" in Triggers

---

## 📊 What to Expect

Every 1 minute you'll see in log:
```
2026-03-04 02:50:00 - INFO - Starting Drive Response Reminder Job
2026-03-04 02:50:05 - INFO - ✅ Reminders sent: 3
2026-03-04 02:51:00 - INFO - Starting Drive Response Reminder Job
2026-03-04 02:51:05 - INFO - ✅ Reminders sent: 3
```

**Note:** Students will receive emails every minute during test!

---

## ⚠️ Important

- Test for short duration only (5-10 minutes)
- Students will get multiple emails during test
- Change to 30 minutes after testing
- Or disable task when not testing

---

## 🛑 Stop Test Task

**Disable:**
- Right-click task → **"Disable"**

**Delete:**
- Right-click task → **"Delete"**
