# Admin User Management Guide

## 🔐 How to Add Additional Admins

There are 4 ways to create admin users:

---

## ✅ **Method 1: Interactive Script (Easiest)**

### **Run the Script:**
```bash
cd "C:\Users\AL56034\OneDrive - Elevance Health\Documents\NOTICE BOARD APP"
python create_admin.py
```

### **Follow the Prompts:**
```
1. Create new admin user
2. List existing admin users
3. Exit

Enter your choice: 1

Enter username: john_admin
Enter email: john@example.com
Enter full name: John Smith
Enter password: ******
Confirm password: ******
Enter department (optional): IT
Enter employee ID (optional): EMP001
Enter phone number (optional): +91 9876543210

✅ ADMIN USER CREATED SUCCESSFULLY!
```

---

## 🌐 **Method 2: Django Admin Panel**

### **Step 1: Create Superuser (if not exists)**
```bash
python manage.py createsuperuser
```

### **Step 2: Access Django Admin**
1. Go to: http://localhost:8000/admin/
2. Login with superuser credentials

### **Step 3: Create Admin User**
1. Click **"Users"** → **"Add User"**
2. Enter username and password → Save
3. Edit user: Add email, first name, last name
4. Scroll to **"Admin profiles"** section
5. Click **"Add another Admin profile"**
6. Fill in: Name, Email, Department, Employee ID, Phone
7. Save

---

## 💻 **Method 3: Django Shell**

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
from admin_app.models import AdminProfile

# Create user
user = User.objects.create_user(
    username='janz_admin',
    email='jane@example.com',
    password='securepassword123',
    first_name='Jane',
    last_name='Doe'
)

# Create admin profile
admin_profile = AdminProfile.objects.create(
    user=user,
    name='Jane Doe',
    email='jane@example.com',
    department='HR',
    employee_id='EMP002',
    phone='+91 9876543211'
)

print(f"✅ Admin created: {admin_profile.name}")
```

---

## 📋 **Method 4: Management Command**

Create file: `admin_app/management/commands/create_admin.py`

```python
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from admin_app.models import AdminProfile

class Command(BaseCommand):
    help = 'Create a new admin user'

    def add_arguments(self, parser):
        parser.add_argument('username', type=str)
        parser.add_argument('email', type=str)
        parser.add_argument('password', type=str)
        parser.add_argument('name', type=str)

    def handle(self, *args, **options):
        user = User.objects.create_user(
            username=options['username'],
            email=options['email'],
            password=options['password']
        )
        AdminProfile.objects.create(
            user=user,
            name=options['name'],
            email=options['email']
        )
        self.stdout.write(self.style.SUCCESS(f'Admin created: {options["name"]}'))
```

Then run:
```bash
python manage.py create_admin john_admin john@example.com password123 "John Smith"
```

---

## 👥 **View All Admins**

### **Using Script:**
```bash
python create_admin.py
# Choose option 2
```

### **Using Django Shell:**
```python
from admin_app.models import AdminProfile

for admin in AdminProfile.objects.all():
    print(f"{admin.name} - {admin.email} - {admin.user.username}")
```

### **Using Django Admin:**
- Go to: http://localhost:8000/admin/admin_app/adminprofile/

---

## 🔑 **Admin Login**

After creating admin:
1. Go to: http://localhost:8000/admin-login/
2. Enter username and password
3. Access admin dashboard: http://localhost:8000/admin-panel/

---

## ✏️ **Edit Admin Details**

### **Via Admin Panel:**
1. Login as admin
2. Go to: http://localhost:8000/admin-panel/profile/
3. Update details and save

### **Via Django Admin:**
1. Go to: http://localhost:8000/admin/admin_app/adminprofile/
2. Click on admin to edit
3. Update and save

---

## 🗑️ **Delete Admin**

### **Via Django Admin:**
1. Go to: http://localhost:8000/admin/admin_app/adminprofile/
2. Select admin(s) to delete
3. Action: "Delete selected admin profiles"
4. Confirm deletion

### **Via Django Shell:**
```python
from admin_app.models import AdminProfile

admin = AdminProfile.objects.get(user__username='john_admin')
admin.user.delete()  # This will also delete the profile
```

---

## 🔐 **Reset Admin Password**

### **Via Django Shell:**
```python
from django.contrib.auth.models import User

user = User.objects.get(username='john_admin')
user.set_password('newpassword123')
user.save()
print("✅ Password updated")
```

### **Via Management Command:**
```bash
python manage.py changepassword john_admin
```

---

## 📊 **Admin Permissions**

All admins have access to:
- ✅ Dashboard with analytics
- ✅ Create/Edit/Delete placement drives
- ✅ View all student responses
- ✅ Approve/Reject student registrations
- ✅ Manage student profiles
- ✅ View and approve profile change requests
- ✅ Send emails to students

---

## 🎯 **Best Practices**

1. **Strong Passwords:** Use at least 8 characters with mix of letters, numbers, symbols
2. **Unique Emails:** Each admin should have unique email
3. **Employee IDs:** Use for tracking and accountability
4. **Department:** Helps organize admin responsibilities
5. **Regular Audits:** Review admin list periodically

---

## 🔍 **Troubleshooting**

### **"Username already exists"**
- Choose a different username
- Or delete the existing user first

### **"Email already exists"**
- Each admin needs unique email
- Update existing admin's email first

### **Admin can't login**
- Verify username and password
- Check if user is active: `user.is_active = True`
- Ensure AdminProfile exists for the user

### **Admin has no permissions**
- Check if AdminProfile is linked to User
- Verify user has `is_staff = True` for Django admin access

---

## 📝 **Quick Reference**

| Task | Command |
|------|---------|
| Create admin | `python create_admin.py` |
| List admins | `python create_admin.py` (option 2) |
| Create superuser | `python manage.py createsuperuser` |
| Change password | `python manage.py changepassword username` |
| Django admin | http://localhost:8000/admin/ |
| Admin login | http://localhost:8000/admin-login/ |
| Admin dashboard | http://localhost:8000/admin-panel/ |

---

**Last Updated:** March 4, 2026  
**Status:** Production Ready ✅
