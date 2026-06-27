"""
Standalone script to send drive response reminders
Can be scheduled using Windows Task Scheduler
"""

import os
import sys
import django
from datetime import datetime

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_notice_board.settings')
django.setup()

from django.utils import timezone
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
from admin_app.models import Drive, DriveResponse
from student_app.models import StudentProfile
import logging

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('reminder_emails.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)


def send_reminder_email(student_profile, drive):
    """Send reminder email to a student for a specific drive"""
    try:
        subject = f"⏰ Reminder: Response Pending for {drive.company_name} Placement Drive"
        
        # Context for HTML template
        context = {
            'student_name': student_profile.name,
            'company_name': drive.company_name,
            'drive_title': drive.title,
            'position': drive.title,
            'package': f"₹{drive.package}" if hasattr(drive, 'package') else "As per company norms",
            'deadline': drive.last_date.strftime('%B %d, %Y at %I:%M %p'),
            'eligibility': f"{student_profile.get_department_display()} - {student_profile.get_year_display()} - CGPA: {student_profile.cgpa}",
            'drive_url': f"{settings.SITE_URL}/student/home/",
        }
        
        # Render HTML email
        html_content = render_to_string('emails/drive_reminder.html', context)
        
        # Plain text fallback
        text_content = f"""
Dear {student_profile.name},

You have not yet responded to the {drive.company_name} placement drive.

Company: {drive.company_name}
Position: {drive.title}
Deadline: {drive.last_date.strftime('%B %d, %Y at %I:%M %p')}

Please log in and submit your response: {settings.SITE_URL}/student/home/

Best regards,
Placement Cell Team
Digital Notice Board
"""
        
        # Send email with HTML
        email = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[student_profile.email]
        )
        email.attach_alternative(html_content, "text/html")
        email.send(fail_silently=False)
        
        logger.info(f"✅ Sent reminder to {student_profile.email} for drive: {drive.title}")
        return True
        
    except Exception as e:
        logger.error(f"❌ Error sending reminder to {student_profile.email}: {str(e)}")
        return False


def send_all_reminders():
    """Find all students with pending responses and send reminders"""
    logger.info("="*60)
    logger.info("Starting Drive Response Reminder Job")
    logger.info(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    logger.info("="*60)
    
    # Get all active drives
    active_drives = Drive.objects.filter(
        status='Active',
        last_date__gt=timezone.now()
    )
    
    if not active_drives.exists():
        logger.info("No active drives found. Exiting.")
        return
    
    logger.info(f"Found {active_drives.count()} active drive(s)")
    
    reminder_count = 0
    error_count = 0
    
    for drive in active_drives:
        logger.info(f"\nProcessing drive: {drive.company_name} - {drive.title}")
        
        # Get all eligible students for this drive
        all_students = StudentProfile.objects.filter(is_approved=True)
        eligible_count = 0
        
        for student_profile in all_students:
            # Check if student is eligible
            if not student_profile.is_eligible_for_drive(drive):
                continue
            
            eligible_count += 1
            
            # Check if student has already responded
            has_responded = DriveResponse.objects.filter(
                student=student_profile.user,
                drive=drive
            ).exists()
            
            if has_responded:
                continue
            
            # Send reminder email
            if send_reminder_email(student_profile, drive):
                reminder_count += 1
            else:
                error_count += 1
        
        logger.info(f"  Eligible students: {eligible_count}")
    
    logger.info("\n" + "="*60)
    logger.info(f"Reminder Job Complete")
    logger.info(f"✅ Reminders sent: {reminder_count}")
    logger.info(f"❌ Errors: {error_count}")
    logger.info("="*60)


if __name__ == '__main__':
    try:
        send_all_reminders()
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        sys.exit(1)
