import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

SENDER_EMAIL = "kolekaraniket778@gmail.com"
SENDER_PASSWORD = "iudn gymu oxxc bhzi"  # App Password
RECEIVER_EMAIL = "vishalghuge1926@gmail.com"


def send_email(image_path):
    """Send an email with the given image as an attachment."""
    try:
        subject = "Motion Detected"
        body = "This is a test email with an image attached."

        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = RECEIVER_EMAIL
        msg["Subject"] = subject
        msg.attach(MIMEText(body, "plain"))

        # Attach image if it exists
        if os.path.exists(image_path):
            with open(image_path, "rb") as attachment:
                part = MIMEBase("application", "octet-stream")
                part.set_payload(attachment.read())

            encoders.encode_base64(part)
            part.add_header(
                "Content-Disposition",
                f"attachment; filename={os.path.basename(image_path)}",
            )
            msg.attach(part)
            print(f"📸 Attached: {image_path}")
        else:
            print(f"⚠ Image not found at: {image_path}")

        # Send the email
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, RECEIVER_EMAIL, msg.as_string())
            print("✅ Email with image sent!")

    except Exception as e:
        print(f"❌ Error: {e}")


# 🔹 Example usage
if __name__ == "__main__":
    send_email("images/motion_46_1758870957.png")
