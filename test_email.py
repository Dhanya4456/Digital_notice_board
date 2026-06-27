"""
Email Configuration Test Script
Run this to diagnose email sending issues
"""

import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'digital_notice_board.settings')
django.setup()

from django.core.mail import send_mail, EmailMultiAlternatives
from django.conf import settings
import socket
import smtplib

def test_network_connection():
    """Test basic network connectivity to Gmail SMTP"""
    print("\n" + "="*60)
    print("TEST 1: Network Connection to Gmail SMTP")
    print("="*60)
    
    try:
        print(f"Attempting to connect to {settings.EMAIL_HOST}:{settings.EMAIL_PORT}...")
        socket.setdefaulttimeout(10)
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        result = sock.connect_ex((settings.EMAIL_HOST, settings.EMAIL_PORT))
        sock.close()
        
        if result == 0:
            print("✅ SUCCESS: Can reach Gmail SMTP server")
            return True
        else:
            print(f"❌ FAILED: Cannot connect to Gmail SMTP (Error code: {result})")
            print("\nPossible causes:")
            print("  - Firewall blocking port 587")
            print("  - Antivirus blocking SMTP")
            print("  - Corporate network restrictions")
            print("  - VPN interference")
            return False
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        return False

def test_smtp_authentication():
    """Test SMTP authentication with Gmail"""
    print("\n" + "="*60)
    print("TEST 2: SMTP Authentication")
    print("="*60)
    
    try:
        print(f"Connecting to {settings.EMAIL_HOST}:{settings.EMAIL_PORT}...")
        server = smtplib.SMTP(settings.EMAIL_HOST, settings.EMAIL_PORT, timeout=10)
        server.set_debuglevel(1)  # Show detailed SMTP conversation
        
        print("\nStarting TLS encryption...")
        server.starttls()
        
        print(f"\nAuthenticating as {settings.EMAIL_HOST_USER}...")
        server.login(settings.EMAIL_HOST_USER, settings.EMAIL_HOST_PASSWORD)
        
        print("\n✅ SUCCESS: SMTP authentication successful!")
        server.quit()
        return True
        
    except smtplib.SMTPAuthenticationError as e:
        print(f"\n❌ AUTHENTICATION FAILED: {str(e)}")
        print("\nPossible causes:")
        print("  - Incorrect app password")
        print("  - 2FA not enabled on Gmail")
        print("  - App password not generated")
        print("  - Wrong Gmail account")
        return False
    except socket.timeout:
        print("\n❌ TIMEOUT: Connection timed out")
        print("\nPossible causes:")
        print("  - Firewall blocking connection")
        print("  - Network restrictions")
        print("  - Antivirus interference")
        return False
    except Exception as e:
        print(f"\n❌ ERROR: {str(e)}")
        return False

def test_simple_email():
    """Test sending a simple text email"""
    print("\n" + "="*60)
    print("TEST 3: Send Simple Text Email")
    print("="*60)
    
    try:
        print(f"Sending test email to {settings.EMAIL_HOST_USER}...")
        
        send_mail(
            subject='Test Email - Digital Notice Board',
            message='This is a test email. If you receive this, email configuration is working!',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )
        
        print(f"\n✅ SUCCESS: Email sent to {settings.EMAIL_HOST_USER}")
        print("Check your inbox (and spam folder)")
        return True
        
    except Exception as e:
        print(f"\n❌ FAILED: {str(e)}")
        return False

def test_html_email():
    """Test sending HTML email"""
    print("\n" + "="*60)
    print("TEST 4: Send HTML Email")
    print("="*60)
    
    try:
        print(f"Sending HTML test email to {settings.EMAIL_HOST_USER}...")
        
        html_content = """
        <html>
        <body style="font-family: Arial, sans-serif;">
            <h2 style="color: #667eea;">✅ HTML Email Test</h2>
            <p>If you can see this formatted email, HTML emails are working!</p>
            <div style="background-color: #f0f9ff; padding: 15px; border-radius: 5px;">
                <strong>Configuration:</strong><br>
                Email Host: {host}<br>
                Email Port: {port}<br>
                Use TLS: {tls}
            </div>
        </body>
        </html>
        """.format(
            host=settings.EMAIL_HOST,
            port=settings.EMAIL_PORT,
            tls=settings.EMAIL_USE_TLS
        )
        
        email = EmailMultiAlternatives(
            subject='HTML Test Email - Digital Notice Board',
            body='This is the plain text version.',
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.EMAIL_HOST_USER]
        )
        email.attach_alternative(html_content, "text/html")
        email.send(fail_silently=False)
        
        print(f"\n✅ SUCCESS: HTML email sent to {settings.EMAIL_HOST_USER}")
        print("Check your inbox for formatted email")
        return True
        
    except Exception as e:
        print(f"\n❌ FAILED: {str(e)}")
        return False

def print_configuration():
    """Print current email configuration"""
    print("\n" + "="*60)
    print("CURRENT EMAIL CONFIGURATION")
    print("="*60)
    print(f"Backend: {settings.EMAIL_BACKEND}")
    print(f"Host: {settings.EMAIL_HOST}")
    print(f"Port: {settings.EMAIL_PORT}")
    print(f"Use TLS: {settings.EMAIL_USE_TLS}")
    print(f"Username: {settings.EMAIL_HOST_USER}")
    print(f"Password: {'*' * len(settings.EMAIL_HOST_PASSWORD)} ({len(settings.EMAIL_HOST_PASSWORD)} characters)")
    print(f"From Email: {settings.DEFAULT_FROM_EMAIL}")
    print(f"Site URL: {settings.SITE_URL}")

def main():
    print("\n" + "="*60)
    print("DIGITAL NOTICE BOARD - EMAIL DIAGNOSTIC TOOL")
    print("="*60)
    
    print_configuration()
    
    # Run all tests
    results = {
        'Network Connection': test_network_connection(),
        'SMTP Authentication': False,
        'Simple Email': False,
        'HTML Email': False,
    }
    
    # Only run auth test if network is working
    if results['Network Connection']:
        results['SMTP Authentication'] = test_smtp_authentication()
        
        # Only run email tests if auth works
        if results['SMTP Authentication']:
            results['Simple Email'] = test_simple_email()
            if results['Simple Email']:
                results['HTML Email'] = test_html_email()
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    print("\n" + "="*60)
    print("TROUBLESHOOTING TIPS")
    print("="*60)
    
    if not results['Network Connection']:
        print("\n🔥 NETWORK ISSUE DETECTED")
        print("\nTry these solutions:")
        print("1. Disable Windows Firewall temporarily:")
        print("   - Open Windows Security > Firewall & network protection")
        print("   - Turn off for Private network")
        print("   - Test again")
        print("\n2. Disable Antivirus temporarily")
        print("\n3. Check if you're on corporate network:")
        print("   - Try using mobile hotspot")
        print("   - Or use alternative port 465 with SSL")
        print("\n4. Add firewall exception:")
        print("   - Allow Python.exe through firewall")
        print("   - Allow outbound connections on port 587")
    
    elif not results['SMTP Authentication']:
        print("\n🔑 AUTHENTICATION ISSUE DETECTED")
        print("\nVerify these steps:")
        print("1. Gmail 2FA is enabled:")
        print("   https://myaccount.google.com/security")
        print("\n2. Generate new App Password:")
        print("   https://myaccount.google.com/apppasswords")
        print("   - Select 'Mail' and 'Other'")
        print("   - Copy 16-digit password (remove spaces)")
        print("\n3. Update .env file with correct credentials")
        print("\n4. Restart Django server after changing .env")
    
    else:
        print("\n✅ All tests passed! Email is configured correctly.")
        print("\nIf you still have issues:")
        print("1. Check spam folder")
        print("2. Wait a few minutes for delivery")
        print("3. Check Gmail sent folder")

if __name__ == '__main__':
    main()
