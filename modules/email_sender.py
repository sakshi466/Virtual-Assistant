# modules/email_sender.py
import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def send_email(to_address: str, content: str):
    """
    Sends a plain text email using SMTP (Gmail).
    Make sure EMAIL_USER and EMAIL_PASS are set as environment variables.
    EMAIL_PASS must be a Gmail App Password (not your normal password).
    """
    user = os.getenv("EMAIL_USER")
    password = os.getenv("EMAIL_PASS")

    if not user or not password:
        raise Exception("EMAIL_USER or EMAIL_PASS environment variables not set. Use setx EMAIL_USER and setx EMAIL_PASS in PowerShell.")

    try:
        # Create message
        msg = MIMEMultipart()
        msg['From'] = user
        msg['To'] = to_address
        msg['Subject'] = "Message from your AI Assistant"
        msg.attach(MIMEText(content, 'plain'))

        # Connect to Gmail's SMTP server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.ehlo()
        server.starttls()
        server.login(user, password)

        # Send email
        server.send_message(msg)
        server.quit()

        print(f"✅ Email successfully sent to {to_address}")
    except smtplib.SMTPAuthenticationError:
        print("❌ Authentication failed. Please use a Gmail App Password instead of your normal password.")
    except Exception as e:
        print(f"❌ Error sending email: {e}")
