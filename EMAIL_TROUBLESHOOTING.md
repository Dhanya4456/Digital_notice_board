# Email Timeout Error - Troubleshooting Guide

## 🔴 Error: "timed out"

This error means your computer cannot connect to Gmail's SMTP server, usually due to firewall or network restrictions.

---

## 🚀 Quick Fix - Run Diagnostic Tool

```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
python test_email.py
```

This will test:
1. Network connection to Gmail
2. SMTP authentication
3. Sending simple email
4. Sending HTML email

---

## 🔧 Common Solutions

### **Solution 1: Disable Windows Firewall (Temporarily)**

1. Press `Win + I` to open Settings
2. Go to **Privacy & Security** → **Windows Security**
3. Click **Firewall & network protection**
4. Click on **Private network** (or your active network)
5. Turn **Microsoft Defender Firewall** to **OFF**
6. Test email again
7. Turn firewall back ON after testing

### **Solution 2: Disable Antivirus (Temporarily)**

Many antivirus programs block SMTP connections:
- **McAfee**: Disable Email Protection
- **Norton**: Disable Email Scanning
- **Avast**: Disable Mail Shield
- **Windows Defender**: Already handled by firewall

### **Solution 3: Add Firewall Exception**

Instead of disabling firewall, add exception:

1. Open **Windows Defender Firewall**
2. Click **Advanced settings**
3. Click **Outbound Rules** → **New Rule**
4. Select **Port** → Next
5. Select **TCP** → Specific remote ports: **587**
6. Select **Allow the connection**
7. Check all profiles → Next
8. Name: "Gmail SMTP" → Finish

### **Solution 4: Try Alternative Port (465 with SSL)**

Update `.env` file:

```env
EMAIL_PORT=465
EMAIL_USE_TLS=False
EMAIL_USE_SSL=True
```

Then restart Django server.

### **Solution 5: Use Mobile Hotspot**

If on corporate network:
1. Enable mobile hotspot on your phone
2. Connect computer to hotspot
3. Test email again
4. This confirms if corporate network is blocking

### **Solution 6: Check Network Proxy**

If behind corporate proxy:

1. Check proxy settings: `Win + R` → `inetcpl.cpl` → **Connections** → **LAN settings**
2. If proxy is enabled, you may need to configure Django to use it

---

## 🔑 Verify Gmail Configuration

### **Step 1: Check 2FA is Enabled**

1. Go to: https://myaccount.google.com/security
2. Scroll to **"2-Step Verification"**
3. Should show **"On"** - if not, enable it

### **Step 2: Generate New App Password**

1. Go to: https://myaccount.google.com/apppasswords
2. Sign in if prompted
3. Select **"Mail"** for app
4. Select **"Other (Custom name)"** for device
5. Type: **"Digital Notice Board"**
6. Click **"Generate"**
7. Copy the 16-digit password (remove spaces)
8. Update `.env` file:

```env
EMAIL_HOST_USER=mailforcharlieaura@gmail.com
EMAIL_HOST_PASSWORD=abcdefghijklmnop
```

### **Step 3: Restart Django Server**

```bash
# Stop server (Ctrl+C)
python manage.py runserver
```

---

## 🧪 Manual Test Commands

### **Test 1: Basic Connection**

```bash
python manage.py shell
```

```python
import socket
socket.setdefaulttimeout(10)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
result = sock.connect_ex(('smtp.gmail.com', 587))
print(f"Connection result: {result}")  # 0 = success
sock.close()
```

### **Test 2: SMTP Authentication**

```python
import smtplib
server = smtplib.SMTP('smtp.gmail.com', 587, timeout=10)
server.starttls()
server.login('mailforcharlieaura@gmail.com', 'xhwbfavhaedztgul')
print("Authentication successful!")
server.quit()
```

### **Test 3: Send Test Email**

```python
from django.core.mail import send_mail
send_mail(
    'Test Email',
    'This is a test.',
    'mailforcharlieaura@gmail.com',
    ['mailforcharlieaura@gmail.com'],
    fail_silently=False,
)
print("Email sent!")
```

---

## 📋 Current Configuration

Your `.env` file should have:

```env
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=mailforcharlieaura@gmail.com
EMAIL_HOST_PASSWORD=xhwbfavhaedztgul
DEFAULT_FROM_EMAIL=Digital Notice Board <mailforcharlieaura@gmail.com>
SITE_URL=http://localhost:8000
```

---

## 🎯 Step-by-Step Resolution

### **If test_email.py shows "Network Connection FAILED":**

→ **Firewall/Antivirus blocking** - Try Solutions 1, 2, or 3 above

### **If test_email.py shows "SMTP Authentication FAILED":**

→ **Wrong credentials** - Regenerate app password (Solution 6)

### **If test_email.py shows "All tests passed":**

→ **Configuration is correct!** - Emails should work now

---

## 🔍 Check Email Logs

View Django console for detailed errors:

```bash
python manage.py runserver
```

When approving a student, watch for:
- `✅ Sent HTML approval email to ...` = Success
- `❌ Error sending approval email: ...` = Check error message

---

## 🌐 Alternative: Use Console Backend (Testing Only)

If you just want to test without sending real emails:

Update `.env`:

```env
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

Emails will print to console instead of sending.

**Remember to change back to SMTP for production!**

---

## 📞 Still Not Working?

1. **Run diagnostic tool:**
   ```bash
   python test_email.py
   ```

2. **Check the output** - it will tell you exactly what's wrong

3. **Common issues:**
   - Port 587 blocked → Try port 465
   - Corporate network → Use mobile hotspot
   - Wrong password → Regenerate app password
   - Firewall → Add exception or disable temporarily

---

## ✅ Success Indicators

When working correctly, you'll see:

**In Console:**
```
Sent HTML approval email to student@email.com
```

**In Gmail:**
- Email appears in Sent folder
- Student receives formatted HTML email
- No timeout errors

---

**Last Updated:** March 4, 2026  
**Status:** Troubleshooting timeout errors
