import smtplib
from email.message import EmailMessage

# Your email
SENDER = "X@gmail.com"
# Your email app password
PASSWORD = "xxxx xxxx xxxx xxxx"
RECEIVER = "X@gmail.com"

def send_email(image_path):
    print("sending email start")
    email_message = EmailMessage()
    email_message["subject"] = "Its new client"
    email_message.set_content("we just saw a new customer")

    with open(image_path, "rb") as file:
        content = file.read()
    email_message.add_attachment(content, maintype="image", subtype="png")
    gmail = smtplib.SMTP("smtp.gmail.com", 587)
    gmail.ehlo()
    gmail.starttls()
    gmail.login(SENDER, PASSWORD)
    gmail.sendmail(SENDER, RECEIVER, email_message.as_string())
    gmail.quit()
    print("sending email end")

if __name__ == "__main__":
    send_email(image_path="images/61.png")
