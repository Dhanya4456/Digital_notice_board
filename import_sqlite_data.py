"""
Import data from JSON export into PostgreSQL database
Run this AFTER migrating to PostgreSQL
"""

import os
import sys
import django
import json
from datetime import datetime

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_notice_board.settings')
django.setup()

from django.contrib.auth.models import User
from admin_app.models import AdminProfile, Drive, DriveResponse, StudentProfileChangeRequest
from student_app.models import StudentProfile
from django.utils import timezone


def import_data():
    """Import data from JSON file into PostgreSQL"""
    print("\n" + "="*60)
    print("IMPORTING DATA TO PostgreSQL")
    print("="*60 + "\n")
    
    # Load JSON data
    input_file = 'sqlite_data_export.json'
    if not os.path.exists(input_file):
        print(f"❌ Error: {input_file} not found!")
        print("Please run export_sqlite_data.py first.")
        return
    
    with open(input_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    print(f"Loaded data from {input_file}\n")
    
    # Import Users
    print("Importing Users...")
    user_map = {}
    for user_data in data['users']:
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
                'is_staff': user_data['is_staff'],
                'is_active': user_data['is_active'],
                'is_superuser': user_data['is_superuser'],
                'password': user_data['password'],  # Already hashed
            }
        )
        user_map[user_data['id']] = user
        if created:
            print(f"  ✅ Created user: {user.username}")
        else:
            print(f"  ⚠️  User already exists: {user.username}")
    
    # Import Admin Profiles
    print("\nImporting Admin Profiles...")
    for admin_data in data['admin_profiles']:
        user = user_map[admin_data['user_id']]
        admin, created = AdminProfile.objects.get_or_create(
            user=user,
            defaults={
                'name': admin_data['name'],
                'email': admin_data['email'],
                'department': admin_data['department'],
                'employee_id': admin_data['employee_id'],
                'phone': admin_data['phone'],
            }
        )
        if created:
            print(f"  ✅ Created admin profile: {admin.name}")
        else:
            print(f"  ⚠️  Admin profile already exists: {admin.name}")
    
    # Import Student Profiles
    print("\nImporting Student Profiles...")
    student_map = {}
    for student_data in data['student_profiles']:
        user = user_map[student_data['user_id']]
        approved_by = user_map.get(student_data['approved_by_id']) if student_data['approved_by_id'] else None
        
        student, created = StudentProfile.objects.get_or_create(
            user=user,
            defaults={
                'name': student_data['name'],
                'email': student_data['email'],
                'roll_number': student_data['roll_number'],
                'department': student_data['department'],
                'year': student_data['year'],
                'cgpa': student_data['cgpa'],
                'phone': student_data['phone'],
                'is_approved': student_data['is_approved'],
                'approved_by': approved_by,
            }
        )
        student_map[student_data['id']] = student
        if created:
            print(f"  ✅ Created student profile: {student.name}")
        else:
            print(f"  ⚠️  Student profile already exists: {student.name}")
    
    # Import Drives
    print("\nImporting Placement Drives...")
    drive_map = {}
    for drive_data in data['drives']:
        created_by = user_map[drive_data['created_by_id']]
        
        drive, created = Drive.objects.get_or_create(
            title=drive_data['title'],
            company_name=drive_data['company_name'],
            defaults={
                'description': drive_data['description'],
                'eligible_departments': drive_data['eligible_departments'],
                'eligible_year': drive_data['eligible_year'],
                'min_cgpa': drive_data['min_cgpa'],
                'last_date': datetime.fromisoformat(drive_data['last_date']),
                'status': drive_data['status'],
                'created_by': created_by,
            }
        )
        drive_map[drive_data['id']] = drive
        if created:
            print(f"  ✅ Created drive: {drive.company_name} - {drive.title}")
        else:
            print(f"  ⚠️  Drive already exists: {drive.company_name} - {drive.title}")
    
    # Import Drive Responses
    print("\nImporting Drive Responses...")
    for response_data in data['drive_responses']:
        student_user = user_map[response_data['student_id']]
        drive = drive_map[response_data['drive_id']]
        
        response, created = DriveResponse.objects.get_or_create(
            student=student_user,
            drive=drive,
            defaults={
                'response': response_data['response'],
            }
        )
        if created:
            print(f"  ✅ Created response: {student_user.username} -> {drive.title}")
        else:
            print(f"  ⚠️  Response already exists: {student_user.username} -> {drive.title}")
    
    # Import Profile Change Requests
    print("\nImporting Profile Change Requests...")
    for request_data in data['profile_change_requests']:
        student = student_map[request_data['student_id']]
        reviewed_by = user_map.get(request_data['reviewed_by_id']) if request_data['reviewed_by_id'] else None
        
        change_request, created = StudentProfileChangeRequest.objects.get_or_create(
            student=student,
            status=request_data['status'],
            defaults={
                'requested_changes': request_data['requested_changes'],
                'admin_notes': request_data['admin_notes'],
                'reviewed_by': reviewed_by,
            }
        )
        if created:
            print(f"  ✅ Created profile change request for: {student.name}")
        else:
            print(f"  ⚠️  Profile change request already exists for: {student.name}")
    
    print("\n" + "="*60)
    print("IMPORT COMPLETE!")
    print("="*60)
    print("\nSummary:")
    print(f"  Users: {User.objects.count()}")
    print(f"  Admin Profiles: {AdminProfile.objects.count()}")
    print(f"  Student Profiles: {StudentProfile.objects.count()}")
    print(f"  Drives: {Drive.objects.count()}")
    print(f"  Drive Responses: {DriveResponse.objects.count()}")
    print(f"  Profile Change Requests: {StudentProfileChangeRequest.objects.count()}")
    print("\n✅ All data imported successfully!")
    print("="*60 + "\n")


if __name__ == '__main__':
    try:
        import_data()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
