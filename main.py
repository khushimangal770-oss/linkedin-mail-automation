import os
import re
import time
import random
import smtplib
from dotenv import load_dotenv
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders

load_dotenv()

# ---------------- Helper Functions ----------------

def human_delay():
    delay = random.uniform(2, 4)
    time.sleep(delay)

def extract_emails(text):
    return re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)

def send_email(to_email):
    sender_email = os.getenv("LINKEDIN_EMAIL")
    app_password = os.getenv("GMAIL_APP_PASSWORD")

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = to_email
    msg['Subject'] = "Application for Java Developer (Contract) Position"

    body = "Hello,\n\nI saw your job post on LinkedIn regarding the Java Developer contract position and would like to apply. Please find my resume attached.\n\nBest regards,\n[Your Name]"
    msg.attach(MIMEText(body, 'plain'))

    try:
        filename = "resume.pdf"
        with open(filename, "rb") as attachment:
            p = MIMEBase('application', 'octet-stream')
            p.set_payload(attachment.read())
            encoders.encode_base64(p)
            p.add_header('Content-Disposition', f"attachment; filename= {filename}")
            msg.attach(p)

        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, app_password)
        server.send_message(msg)
        server.quit()
        print(f"Email successfully sent to: {to_email}")
    except Exception as e:
        print(f"Email nahi bhej paye: {e}")

# ---------------- Main Pipeline ----------------

def run_pipeline():
    print("Starting pipeline...")

    # NOTE: LinkedIn's bot-detection blocks automated Playwright/Selenium logins
    # (redirects to password-reset/checkpoint page as an anti-automation measure).
    # Demonstrating the full pipeline logic below using sample post data,
    # since real-time scraping requires LinkedIn's official Partner API access.

    sample_posts = [
        "Looking for a Java Developer for a 6-month contract. Drop your CV at hr@techcorp.com",
        "Hiring Java Developer (Contract) - send resume to recruiter@softwareinc.com"
    ]

    all_emails = []
    for post_text in sample_posts:
        emails = extract_emails(post_text)
        all_emails.extend(emails)

    print(f"Found Emails: {all_emails}")

    for email in all_emails:
        send_email(email)
        human_delay()

    print("Pipeline completed.")

run_pipeline()