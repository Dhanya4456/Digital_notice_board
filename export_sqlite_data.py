"""
Export data from SQLite database to JSON format
This data can then be imported into PostgreSQL
"""

import os
import sys
import django
import json
from datetime import datetime

# Setup Django with SQLite
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_notice_board.settings')

# Temporarily force SQLite
import digital_notice_board.settings as settings
settings.DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': settings.BASE_DIR / 'db.sqlite3',
    }
}

django.setup()

from django.contrib.auth.models import User
from admin_app.models import AdminProfile, Drive, DriveResponse, StudentProfileChangeRequest
from student_app.models import StudentProfile


def serialize_datetime(obj):
    """JSON serializer for datetime objects"""
    if isinstance(obj, datetime):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")


def export_data():
    """Export all data from SQLite to JSON files"""
    print("\n" + "="*60)
    print("EXPORTING DATA FROM SQLite")
    print("="*60 + "\n")
    
    data = {
        'users': [],
        'admin_profiles': [],
        'student_profiles': [],
        'drives': [],
        'drive_responses': [],
        'profile_change_requests': []
    }
    
    # Export Users
    print("Exporting Users...")
    for user in User.objects.all():
        data['users'].append({
            'id': user.id,
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_staff': user.is_staff,
            'is_active': user.is_active,
            'is_superuser': user.is_superuser,
            'date_joined': user.date_joined.isoformat(),
            'last_login': user.last_login.isoformat() if user.last_login else None,
            'password': user.password,  # Hashed password
        })
    print(f"  ✅ Exported {len(data['users'])} users")
    
    # Export Admin Profiles
    print("Exporting Admin Profiles...")
    for admin in AdminProfile.objects.all():
        data['admin_profiles'].append({
            'id': admin.id,
            'user_id': admin.user.id,
            'name': admin.name,
            'email': admin.email,
            'department': admin.department,
            'employee_id': admin.employee_id,
            'phone': admin.phone,
            'created_at': admin.created_at.isoformat(),
            'updated_at': admin.updated_at.isoformat(),
        })
    print(f"  ✅ Exported {len(data['admin_profiles'])} admin profiles")
    
    # Export Student Profiles
    print("Exporting Student Profiles...")
    for student in StudentProfile.objects.all():
        data['student_profiles'].append({
            'id': student.id,
            'user_id': student.user.id,
            'name': student.name,
            'email': student.email,
            'roll_number': student.roll_number,
            'department': student.department,
            'year': student.year,
            'cgpa': float(student.cgpa),
            'phone': student.phone,
            'is_approved': student.is_approved,
            'approved_at': student.approved_at.isoformat() if student.approved_at else None,
            'approved_by_id': student.approved_by.id if student.approved_by else None,
            'created_at': student.created_at.isoformat(),
            'updated_at': student.updated_at.isoformat(),
        })
    print(f"  ✅ Exported {len(data['student_profiles'])} student profiles")
    
    # Export Drives
    print("Exporting Placement Drives...")
    for drive in Drive.objects.all():
        data['drives'].append({
            'id': drive.id,
            'title': drive.title,
            'company_name': drive.company_name,
            'description': drive.description,
            'eligible_departments': drive.eligible_departments,
            'eligible_year': drive.eligible_year,
            'min_cgpa': float(drive.min_cgpa),
            'last_date': drive.last_date.isoformat(),
            'status': drive.status,
            'created_by_id': drive.created_by.id,
            'created_at': drive.created_at.isoformat(),
            'updated_at': drive.updated_at.isoformat(),
        })
    print(f"  ✅ Exported {len(data['drives'])} drives")
    
    # Export Drive Responses
    print("Exporting Drive Responses...")
    for response in DriveResponse.objects.all():
        data['drive_responses'].append({
            'id': response.id,
            'student_id': response.student.id,
            'drive_id': response.drive.id,
            'response': response.response,
            'responded_at': response.responded_at.isoformat(),
        })
    print(f"  ✅ Exported {len(data['drive_responses'])} responses")
    
    # Export Profile Change Requests
    print("Exporting Profile Change Requests...")
    for request in StudentProfileChangeRequest.objects.all():
        data['profile_change_requests'].append({
            'id': request.id,
            'student_id': request.student.id,
            'requested_changes': request.requested_changes,
            'status': request.status,
            'admin_notes': request.admin_notes,
            'reviewed_by_id': request.reviewed_by.id if request.reviewed_by else None,
            'created_at': request.created_at.isoformat(),
            'reviewed_at': request.reviewed_at.isoformat() if request.reviewed_at else None,
        })
    print(f"  ✅ Exported {len(data['profile_change_requests'])} profile change requests")
    
    # Save to JSON file
    output_file = 'sqlite_data_export.json'
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print("\n" + "="*60)
    print("EXPORT COMPLETE!")
    print("="*60)
    print(f"Data saved to: {output_file}")
    print("\nSummary:")
    print(f"  Users: {len(data['users'])}")
    print(f"  Admin Profiles: {len(data['admin_profiles'])}")
    print(f"  Student Profiles: {len(data['student_profiles'])}")
    print(f"  Drives: {len(data['drives'])}")
    print(f"  Drive Responses: {len(data['drive_responses'])}")
    print(f"  Profile Change Requests: {len(data['profile_change_requests'])}")
    print("\nNext steps:")
    print("1. Update settings.py to use PostgreSQL")
    print("2. Run: python manage.py migrate")
    print("3. Run: python import_sqlite_data.py")
    print("="*60 + "\n")


if __name__ == '__main__':
    try:
        export_data()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
