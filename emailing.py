import smtplib
from email.message import EmailMessage
import imghdr
from dotenv import load_dotenv
import os
load_dotenv()

sender = os.getenv("SENDER")
password = os.getenv("PASSWORD")
receiver = os.getenv("RECEIVER")


def send_email(image_path):
	print("send_email function started")

	email_message = EmailMessage()
	email_message["Subject"] = "New Customer showed up"
	email_message.set_content("We just saw a new customer showed up")

	with open(image_path, 'rb') as file:
		content = file.read()
	email_message.add_attachment(content, maintype="image", subtype=imghdr.what(None, content))

	gmail = smtplib.SMTP("smtp.gmail.com",587)
	gmail.ehlo()
	gmail.starttls()
	gmail.login(sender,password)
	gmail.sendmail(sender,receiver,email_message.as_string())
	gmail.quit()
	print("send_email function finished")

if __name__ == "__main__":
	send_email("images/14.png")