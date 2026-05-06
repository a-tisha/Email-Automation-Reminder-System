import aiosmtplib
from email.message import EmailMessage

async def send_email(to_email, subject, body, config):
    message = EmailMessage()
    message["From"] = config['sender_email']
    message["To"] = to_email
    message["Subject"] = subject
    message.set_content(body)

    # In a real scenario, use actual SMTP logic here
    print(f"DEBUG: Sending email to {to_email}...")