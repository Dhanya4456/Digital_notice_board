# Admin Panel - User Management Guide

## 🎯 Overview

The Digital Notice Board Admin Panel now includes comprehensive user management capabilities for both Students and Admins.

---

## 📋 Navigation Menu

After logging in as an admin, you'll see the following navigation:

### **Dashboard**
- Overview of all system statistics
- Pending student approvals alert
- Recent pending registrations table
- Quick approve actions

### **Drives** (Dropdown)
- **Manage Drives** - View, edit, delete placement drives
- **Add New Drive** - Create new placement opportunities

### **User Management** (Dropdown)
- **Manage Students** - Complete student management interface
- **Manage Admins** - Admin user management system
- **Profile Requests** - Review student profile change requests

---

## 👨‍🎓 Student Management Features

### **Access:** `/admin-panel/students/`

### **Key Features:**

#### 1. **Statistics Dashboard**
- Total Students count
- Pending Approvals (highlighted in red)
- Approved Students count
- Active This Month

#### 2. **Advanced Filters**
- Search by name, roll number, or email
- Filter by approval status (Pending/Approved)
- Filter by department
- Filter by academic year
- Reset filters button

#### 3. **Student List Table**
Shows for each student:
- Avatar with name initial
- Full name and roll number
- Username
- Department badge
- Academic year badge
- CGPA with color coding (green ≥8.0, yellow ≥6.0, red <6.0)
- Email address
- Approval status badge
- Approval date (if approved)

#### 4. **Actions Available**
For **Pending Students**:
- 👁️ **View Details** - See complete profile
- ✅ **Approve** - Activate student account (sends approval email)
- ❌ **Reject** - Reject registration with reason (sends rejection email)

For **Approved Students**:
- 👁️ **View Details** - See complete profile and activity

#### 5. **Student Detail Page**
- Complete profile information
- Contact details
- Academic information with CGPA progress bar
- Approval details (who approved, when)
- Drive response history table
- Profile change requests (if any)
- Quick approve/reject buttons for pending students

#### 6. **Email Notifications**
**Approval Email Includes:**
- Welcome message with congratulations
- Complete account details table
- Login button
- Next steps guide
- Professional HTML design

**Rejection Email Includes:**
- Professional rejection notice
- Clear reason for rejection
- Guidance on next steps
- Contact information

---

## 👨‍💼 Admin Management Features

### **Access:** `/admin-panel/admins/`

### **Key Features:**

#### 1. **Statistics Dashboard**
- Total Admins count
- Active Admins count
- Super Admins count

#### 2. **Admin List Table**
Shows for each admin:
- Avatar with username initial
- Username
- Super Admin badge (if applicable)
- Email address
- Department
- Employee ID
- Phone number
- Active/Inactive status badge

#### 3. **Actions Available**

**Add New Admin:**
- Click "Add New Admin" button
- Fill in details:
  - Username (required)
  - Email (required)
  - Password (required, min 8 characters)
  - Department (optional)
  - Employee ID (optional)
  - Phone (optional)
  - Make Super Admin checkbox
- Creates admin account instantly

**Edit Admin:**
- Update email, department, employee ID, phone
- Username cannot be changed
- Updates profile information

**View Details:**
- Complete admin information modal
- Shows all profile details
- Last login information
- Date joined

**Toggle Status:**
- Activate/Deactivate admin accounts
- Cannot deactivate yourself
- Cannot deactivate super admins
- Deactivated admins cannot login

#### 4. **Security Features**
- Cannot delete your own account
- Cannot deactivate super admins
- Role-based access control
- Audit trail of admin actions

---

## 📝 Profile Change Request Management

### **Access:** `/admin-panel/profile-requests/`

### **Features:**
- View all student profile change requests
- Filter by status (Pending/Approved/Rejected)
- Search by student name
- See current vs requested changes (JSON diff)
- Approve with notes
- Reject with reason
- Email notifications sent automatically

---

## 🎨 UI/UX Features

### **Modern Design Elements:**
- ✅ Gradient color schemes
- ✅ Shadow effects on cards
- ✅ Hover animations
- ✅ Color-coded status badges
- ✅ Responsive design for all devices
- ✅ Professional typography
- ✅ Icon-based navigation
- ✅ Smooth transitions

### **User Experience:**
- Clear visual hierarchy
- Intuitive navigation
- Quick action buttons
- Confirmation dialogs for destructive actions
- Success/error messages with auto-dismiss
- Loading states for async operations
- Breadcrumb navigation

---

## 📧 Email System

All emails use beautiful HTML templates with:
- Professional gradient design
- Responsive layout
- Clear call-to-action buttons
- Information tables
- Color-coded alert boxes
- Plain text fallback
- Branded footer

### **Email Types:**
1. **Student Approval** - Welcome email with account details
2. **Student Rejection** - Professional rejection with reason
3. **Drive Reminders** - Hourly reminders for pending responses
4. **Password Reset** - Secure reset link with instructions
5. **Profile Change Approved** - Confirmation of profile updates
6. **Profile Change Rejected** - Rejection with reason and guidance

---

## 🔐 Security Features

### **Access Control:**
- Admin-only access to all management pages
- Role-based permissions
- Cannot modify your own admin status
- Super admin protection

### **Audit Trail:**
- Track who approved/rejected students
- Track approval dates
- Profile change history
- Admin action logging

### **Data Protection:**
- CSRF protection on all forms
- Input validation
- SQL injection prevention
- XSS protection
- Secure password handling

---

## 🚀 Quick Start Guide

### **For Student Management:**

1. **Login as Admin** → Navigate to "User Management" → "Manage Students"
2. **View Pending Approvals** → Click red "Pending Approvals" card or filter by "Pending"
3. **Review Student** → Click eye icon to view details
4. **Approve Student** → Click green checkmark → Confirm → Student receives email
5. **Reject Student** → Click red X → Enter reason → Confirm → Student receives email

### **For Admin Management:**

1. **Login as Admin** → Navigate to "User Management" → "Manage Admins"
2. **Add New Admin** → Click "Add New Admin" button → Fill form → Submit
3. **Edit Admin** → Click edit icon → Update details → Save
4. **View Admin** → Click eye icon → See complete information
5. **Deactivate Admin** → Click toggle icon → Confirm

---

## 📊 Dashboard Features

The admin dashboard shows:
- **Pending Approvals Alert** - Prominent warning if students are waiting
- **Statistics Cards** - Total drives, active drives, students, pending approvals
- **Recent Pending Students Table** - Last 5 pending registrations with quick approve
- **Response Statistics** - Opt-in vs opt-out charts
- **Drive Statistics** - Response rates per drive

---

## 🎯 Best Practices

### **Student Approval:**
1. Review student details carefully before approving
2. Verify email addresses are correct
3. Check CGPA and academic information
4. Provide clear reasons when rejecting
5. Respond to pending approvals promptly

### **Admin Management:**
1. Use strong passwords for new admins
2. Assign appropriate departments
3. Only make trusted users super admins
4. Regularly review active admin accounts
5. Deactivate accounts for inactive admins

### **Profile Requests:**
1. Review requested changes vs current data
2. Verify authenticity of changes
3. Provide feedback in admin notes
4. Approve legitimate updates promptly
5. Reject suspicious changes with clear reasons

---

## 🔗 URL Structure

| Feature | URL | Description |
|---------|-----|-------------|
| Dashboard | `/admin-panel/` | Main admin dashboard |
| Manage Students | `/admin-panel/students/` | Student management |
| Student Detail | `/admin-panel/students/<id>/` | Individual student page |
| Approve Student | `/admin-panel/students/<id>/approve/` | Approve registration |
| Reject Student | `/admin-panel/students/<id>/reject/` | Reject registration |
| Manage Admins | `/admin-panel/admins/` | Admin management |
| Add Admin | `/admin-panel/admins/add/` | Create new admin |
| Edit Admin | `/admin-panel/admins/<id>/edit/` | Update admin profile |
| View Admin | `/admin-panel/admins/<id>/view/` | View admin details |
| Toggle Admin Status | `/admin-panel/admins/<id>/toggle-status/` | Activate/deactivate |
| Profile Requests | `/admin-panel/profile-requests/` | Review change requests |

---

## 📱 Mobile Responsive

All admin pages are fully responsive and work on:
- Desktop computers
- Tablets
- Mobile phones
- Different screen sizes

---

## ✅ System Status

**Fully Implemented Features:**
- ✅ Student Management with approval workflow
- ✅ Admin User Management
- ✅ Profile Change Request System
- ✅ Email Notifications (HTML templates)
- ✅ Dashboard with statistics
- ✅ Search and filtering
- ✅ Responsive UI/UX
- ✅ Security and access control
- ✅ Audit trails
- ✅ Navigation menu

**Email Configuration:**
- ✅ Gmail SMTP configured
- ✅ HTML email templates
- ✅ Plain text fallback
- ✅ Professional design

---

## 🆘 Support

For issues or questions:
1. Check this guide first
2. Review error messages carefully
3. Check Django logs for detailed errors
4. Verify email configuration in `.env`
5. Ensure all migrations are applied

---

**Last Updated:** March 4, 2026  
**Version:** 2.0  
**Status:** Production Ready ✅
