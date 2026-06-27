#!/usr/bin/env python
"""
Sample data script for Digital Notice Board System
Run this script to populate the database with sample data for testing.

Usage:
python manage.py shell < sample_data.py
"""

import os
import django
from datetime import datetime, timedelta
from django.utils import timezone

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_notice_board.settings')
django.setup()

from django.contrib.auth.models import User
from admin_app.models import AdminProfile, Drive, DriveResponse
from student_app.models import StudentProfile

def create_sample_data():
    print("Creating sample data for Digital Notice Board System...")
    
    # Create Admin Users
    print("Creating admin users...")
    
    # Admin 1
    admin_user1 = User.objects.create_user(
        username='admin1',
        email='admin1@college.edu',
        password='admin123',
        first_name='John',
        last_name='Admin',
        is_staff=True
    )
    AdminProfile.objects.create(
        user=admin_user1,
        name='John Admin'
    )
    
    # Admin 2
    admin_user2 = User.objects.create_user(
        username='placement_head',
        email='placement@college.edu',
        password='admin123',
        first_name='Sarah',
        last_name='Wilson',
        is_staff=True
    )
    AdminProfile.objects.create(
        user=admin_user2,
        name='Sarah Wilson'
    )
    
    print("✓ Created 2 admin users")
    
    # Create Student Users
    print("Creating student users...")
    
    students_data = [
        {'username': 'student1', 'name': 'Alice Johnson', 'dept': 'CSE', 'year': '4', 'cgpa': 8.5},
        {'username': 'student2', 'name': 'Bob Smith', 'dept': 'ECE', 'year': '4', 'cgpa': 7.8},
        {'username': 'student3', 'name': 'Charlie Brown', 'dept': 'IT', 'year': '3', 'cgpa': 9.2},
        {'username': 'student4', 'name': 'Diana Prince', 'dept': 'CSE', 'year': '4', 'cgpa': 8.9},
        {'username': 'student5', 'name': 'Edward Norton', 'dept': 'MECH', 'year': '4', 'cgpa': 7.5},
        {'username': 'student6', 'name': 'Fiona Green', 'dept': 'EEE', 'year': '3', 'cgpa': 8.2},
        {'username': 'student7', 'name': 'George Wilson', 'dept': 'CIVIL', 'year': '4', 'cgpa': 7.9},
        {'username': 'student8', 'name': 'Helen Davis', 'dept': 'CSE', 'year': '3', 'cgpa': 8.7},
        {'username': 'student9', 'name': 'Ivan Petrov', 'dept': 'IT', 'year': '4', 'cgpa': 8.1},
        {'username': 'student10', 'name': 'Julia Roberts', 'dept': 'ECE', 'year': '4', 'cgpa': 8.4},
    ]
    
    for student_data in students_data:
        user = User.objects.create_user(
            username=student_data['username'],
            email=f"{student_data['username']}@student.college.edu",
            password='student123',
            first_name=student_data['name'].split()[0],
            last_name=student_data['name'].split()[1]
        )
        StudentProfile.objects.create(
            user=user,
            name=student_data['name'],
            department=student_data['dept'],
            year=student_data['year'],
            cgpa=student_data['cgpa']
        )
    
    print(f"✓ Created {len(students_data)} student users")
    
    # Create Sample Drives
    print("Creating sample placement drives...")
    
    drives_data = [
        {
            'title': 'Software Developer - Full Stack',
            'company_name': 'TechCorp Solutions',
            'description': 'We are looking for talented full-stack developers to join our dynamic team. You will work on cutting-edge web applications using modern technologies like React, Node.js, and Python.',
            'min_cgpa': 7.5,
            'eligible_departments': ['CSE', 'IT'],
            'eligible_year': '4',
            'days_from_now': 15,
            'status': 'Active'
        },
        {
            'title': 'Data Scientist',
            'company_name': 'DataMind Analytics',
            'description': 'Join our data science team to work on machine learning projects, data analysis, and predictive modeling. Experience with Python, R, and SQL preferred.',
            'min_cgpa': 8.0,
            'eligible_departments': ['CSE', 'IT', 'ECE'],
            'eligible_year': '4',
            'days_from_now': 20,
            'status': 'Active'
        },
        {
            'title': 'Electronics Engineer',
            'company_name': 'CircuitTech Industries',
            'description': 'Opportunity for electronics engineers to work on embedded systems, circuit design, and IoT projects. Strong foundation in electronics and programming required.',
            'min_cgpa': 7.0,
            'eligible_departments': ['ECE', 'EEE'],
            'eligible_year': '4',
            'days_from_now': 12,
            'status': 'Active'
        },
        {
            'title': 'Mechanical Design Engineer',
            'company_name': 'AutoDesign Corp',
            'description': 'Work on automotive design projects, CAD modeling, and product development. Experience with SolidWorks or AutoCAD is a plus.',
            'min_cgpa': 7.2,
            'eligible_departments': ['MECH'],
            'eligible_year': '4',
            'days_from_now': 18,
            'status': 'Active'
        },
        {
            'title': 'Civil Engineer - Infrastructure',
            'company_name': 'BuildRight Construction',
            'description': 'Join our infrastructure development team. Work on large-scale construction projects, structural design, and project management.',
            'min_cgpa': 7.0,
            'eligible_departments': ['CIVIL'],
            'eligible_year': '4',
            'days_from_now': 25,
            'status': 'Active'
        },
        {
            'title': 'Software Intern',
            'company_name': 'StartupHub',
            'description': 'Internship opportunity for 3rd year students. Work on real projects, learn new technologies, and gain industry experience.',
            'min_cgpa': 7.5,
            'eligible_departments': ['CSE', 'IT', 'ECE'],
            'eligible_year': '3',
            'days_from_now': 30,
            'status': 'Active'
        },
        {
            'title': 'Quality Assurance Engineer',
            'company_name': 'TestPro Solutions',
            'description': 'Join our QA team to ensure software quality through testing, automation, and process improvement.',
            'min_cgpa': 7.0,
            'eligible_departments': ['CSE', 'IT', 'ECE'],
            'eligible_year': '4',
            'days_from_now': -5,  # Expired drive
            'status': 'Closed'
        },
        {
            'title': 'Research & Development',
            'company_name': 'InnovateLabs',
            'description': 'R&D position for innovative minds. Work on cutting-edge research projects in AI, ML, and emerging technologies.',
            'min_cgpa': 8.5,
            'eligible_departments': ['CSE', 'IT'],
            'eligible_year': '4',
            'days_from_now': 22,
            'status': 'Active'
        }
    ]
    
    for drive_data in drives_data:
        last_date = timezone.now() + timedelta(days=drive_data['days_from_now'])
        
        Drive.objects.create(
            title=drive_data['title'],
            company_name=drive_data['company_name'],
            description=drive_data['description'],
            min_cgpa=drive_data['min_cgpa'],
            eligible_departments=drive_data['eligible_departments'],
            eligible_year=drive_data['eligible_year'],
            last_date=last_date,
            status=drive_data['status'],
            created_by=admin_user1
        )
    
    print(f"✓ Created {len(drives_data)} placement drives")
    
    # Create Sample Responses
    print("Creating sample responses...")
    
    # Get some drives and students for responses
    active_drives = Drive.objects.filter(status='Active')[:4]
    students = StudentProfile.objects.all()[:6]
    
    response_count = 0
    for i, drive in enumerate(active_drives):
        for j, student in enumerate(students):
            # Create responses for eligible students only
            if student.is_eligible_for_drive(drive):
                # Vary responses - some opt-in, some opt-out
                response_type = 'Opt-In' if (i + j) % 3 != 0 else 'Opt-Out'
                
                DriveResponse.objects.create(
                    student=student.user,
                    drive=drive,
                    response=response_type
                )
                response_count += 1
    
    print(f"✓ Created {response_count} sample responses")
    
    # Print summary
    print("\n" + "="*50)
    print("SAMPLE DATA CREATION COMPLETE!")
    print("="*50)
    print(f"Admin Users: {User.objects.filter(is_staff=True).count()}")
    print(f"Student Users: {StudentProfile.objects.count()}")
    print(f"Placement Drives: {Drive.objects.count()}")
    print(f"Active Drives: {Drive.objects.filter(status='Active').count()}")
    print(f"Student Responses: {DriveResponse.objects.count()}")
    print("\nLogin Credentials:")
    print("Admin: username='admin1', password='admin123'")
    print("Student: username='student1', password='student123'")
    print("\nAccess the application at: http://127.0.0.1:8000/")

if __name__ == '__main__':
    create_sample_data()
