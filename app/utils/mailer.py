import os
import smtplib
from email.message import EmailMessage

def send_reset_email(to_email, link):
      msg = EmailMessage()
      msg["Subject"] = "Reset your password"
      msg["From"] = os.getenv("SMTP_FROM", "no-reply@cooknology.com")
      msg["To"] = to_email
      msg.set_content(f"Click here to reset:\n{link}")

      host = os.getenv("SMTP_HOST", "localhost")
      port = int(os.getenv("SMTP_PORT", "25"))
      user = os.getenv("SMTP_USER")
      password = os.getenv("SMTP_PASS")
      use_tls = os.getenv("SMTP_USE_TLS", "false").lower() in ("1", "true", "yes")
      use_ssl = os.getenv("SMTP_USE_SSL", "false").lower() in ("1", "true", "yes")

      try:
            if use_ssl:
                  server = smtplib.SMTP_SSL(host, port, timeout=10)
            else:
                  server = smtplib.SMTP(host, port, timeout=10)

            with server:
                  server.ehlo()
                  if use_tls and not use_ssl:
                        server.starttls()
                        server.ehlo()
                  if user and password:
                        server.login(user, password)
                  server.send_message(msg)
      except Exception as exc:
            # Don't fail the request in dev if SMTP isn't set up.
            print(f"[mailer] Failed to send reset email to {to_email}: {exc}")
            print(f"[mailer] Reset link: {link}")
