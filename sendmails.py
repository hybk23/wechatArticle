import smtplib
from email.mime.text import MIMEText
from config import SMTP_HOST, SMTP_PORT, SMTP_USER, SMTP_PASS, MAIL_SENDER

def send_email(subject: str, html_body: str, recipients: list[str]):
    msg = MIMEText(html_body, "html", "utf-8")
    msg["Subject"] = subject
    msg["From"] = MAIL_SENDER
    msg["To"] = ", ".join(recipients)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.login(SMTP_USER, SMTP_PASS)
        smtp.sendmail(MAIL_SENDER, recipients, msg.as_string())