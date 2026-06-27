# Digital Notice Board System

A comprehensive Django-based web application for managing placement drive notifications in educational institutions. The system ensures students receive automatic notifications for eligible drives and cannot ignore them until they respond.

## 🚀 Features

### Admin Features
- **Secure Dashboard**: Analytics and statistics overview
- **Drive Management**: Full CRUD operations for placement drives
- **Eligibility Configuration**: Set department, CGPA, and year requirements
- **Response Monitoring**: View and analyze student responses
- **Real-time Analytics**: Track opt-in/opt-out statistics

### Student Features
- **Automatic Notifications**: Popup modals for eligible drives
- **Persistent Alerts**: Notifications continue until response is given
- **Eligibility Verification**: Only see relevant opportunities
- **Response Tracking**: View personal response history
- **Profile Management**: Update academic information

### System Features
- **Role-based Authentication**: Separate admin and student access
- **PostgreSQL Database**: Robust data storage
- **Bootstrap 5 UI**: Modern, responsive design
- **Security**: CSRF protection, input validation, password hashing
- **Real-time Updates**: AJAX-powered interactions

## 🛠 Technology Stack

- **Backend**: Django 4.2.10, Python 3.12
- **Database**: PostgreSQL
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript (jQuery)
- **Security**: Django Authentication, CSRF Protection
- **Forms**: Django Crispy Forms with Bootstrap 5

## 📋 Prerequisites

- Python 3.12 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)
- Virtual environment (recommended)

## ⚙️ Installation & Setup

### 1. Clone the Repository
```bash
git clone <repository-url>
cd "NOTICE BOARD APP"
```

### 2. Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup

#### PostgreSQL Configuration
1. Install PostgreSQL and create a database:
```sql
CREATE DATABASE digital_notice_board;
CREATE USER postgres WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE digital_notice_board TO postgres;
```

2. Create a `.env` file in the project root:
```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=digital_notice_board
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432
```

### 5. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser
```bash
python manage.py createsuperuser
```

### 7. Collect Static Files
```bash
python manage.py collectstatic
```

### 8. Run Development Server
```bash
python manage.py runserver
```

The application will be available at `http://127.0.0.1:8000/`

## 📊 Database Schema

### Models Overview

#### AdminProfile
- Extends Django User model
- Stores admin-specific information

#### StudentProfile
- Extends Django User model
- Contains academic information (department, CGPA, year)
- Eligibility verification methods

#### Drive
- Placement drive information
- Eligibility criteria (departments, CGPA, year)
- Status tracking (Active/Closed)

#### DriveResponse
- Student responses to drives
- Prevents duplicate responses
- Tracks response timestamps

## 🔐 User Management

### Creating Admin Users
1. Access Django admin: `http://127.0.0.1:8000/admin/`
2. Create User with admin privileges
3. Create corresponding AdminProfile

### Creating Student Users
1. Use the student registration form (if implemented)
2. Or create via Django admin with StudentProfile

## 🎯 Usage Guide

### For Administrators

1. **Login**: Access the admin panel
2. **Dashboard**: View system statistics and analytics
3. **Add Drive**: Create new placement opportunities
   - Set company details and job description
   - Configure eligibility criteria
   - Set application deadline
4. **Manage Drives**: Edit, delete, or change drive status
5. **View Responses**: Monitor student responses and statistics

### For Students

1. **Login**: Access student portal
2. **Home Dashboard**: View statistics and recent drives
3. **Automatic Notifications**: Respond to popup notifications
   - Notifications appear for eligible drives
   - Must select Opt-In or Opt-Out
   - Notifications persist until response
4. **Browse Notices**: View all available drives
5. **Response History**: Track personal responses

## 🔧 Configuration

### Environment Variables
```env
SECRET_KEY=your-django-secret-key
DEBUG=True/False
DB_NAME=database_name
DB_USER=database_user
DB_PASSWORD=database_password
DB_HOST=database_host
DB_PORT=database_port
```

### Settings Customization
- Modify `digital_notice_board/settings.py` for custom configurations
- Update `ALLOWED_HOSTS` for production deployment
- Configure email settings for notifications (if needed)

## 🚀 Deployment

### Production Checklist
1. Set `DEBUG=False` in settings
2. Configure proper `ALLOWED_HOSTS`
3. Use environment variables for sensitive data
4. Set up proper database with connection pooling
5. Configure static files serving
6. Set up HTTPS
7. Configure logging

### Sample Production Settings
```python
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com', 'www.yourdomain.com']
SECURE_SSL_REDIRECT = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
```

## 🧪 Testing

### Run Tests
```bash
python manage.py test
```

### Test Coverage
- Model validation and methods
- View permissions and functionality
- Form validation
- API endpoints

## 📁 Project Structure

```
digital_notice_board/
├── manage.py
├── requirements.txt
├── README.md
├── digital_notice_board/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── admin_app/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── student_app/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   └── admin.py
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── admin/
│   └── student/
└── static/
    ├── css/
    ├── js/
    └── images/
```

## 🔒 Security Features

- **Authentication**: Django's built-in user authentication
- **Authorization**: Role-based access control
- **CSRF Protection**: All forms protected against CSRF attacks
- **Input Validation**: Server-side validation for all inputs
- **SQL Injection Prevention**: Django ORM prevents SQL injection
- **Password Security**: Secure password hashing
- **Session Security**: Secure session management

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Check PostgreSQL service is running
   - Verify database credentials in `.env`
   - Ensure database exists

2. **Static Files Not Loading**
   - Run `python manage.py collectstatic`
   - Check `STATIC_URL` and `STATIC_ROOT` settings

3. **Permission Denied**
   - Verify user roles and permissions
   - Check view decorators and mixins

4. **Notification Modals Not Appearing**
   - Check JavaScript console for errors
   - Verify CSRF token configuration
   - Ensure jQuery is loaded

## 📈 Performance Optimization

- Use database indexing for frequently queried fields
- Implement caching for static data
- Optimize database queries with `select_related` and `prefetch_related`
- Use pagination for large datasets
- Compress static files in production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 📞 Support

For support and questions:
- Create an issue in the repository
- Contact the development team
- Check the documentation

## 🔄 Version History

- **v1.0.0**: Initial release with core functionality
  - User authentication and role management
  - Drive management system
  - Automatic notification system
  - Response tracking and analytics

---

**Note**: This system ensures no eligible student misses placement opportunities by providing persistent notifications until they respond. The robust architecture supports scalability and maintains data integrity throughout the process.
