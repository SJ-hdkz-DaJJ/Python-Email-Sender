import os
import smtplib
from email.message import EmailMessage
from email.utils import formataddr
from string import Template
from pathlib import Path

# Load the HTML email template from an external file.
# Using a separate HTML file keeps the email's design separate from the Python logic.
# Template allows us to insert dynamic values into the HTML before sending it.
html = Template(Path('index.html').read_text())

# Retrieve the sender's Gmail address from the system's environment variables.
# Environment variables keep sensitive configuration details outside the source code.
# strip() removes any accidental whitespace.
sender_email = os.environ["GMAIL_ADDRESS"].strip()

# Retrieve and clean the Gmail App Password.
# split() separates the password at whitespace, and join() removes those spaces.
# This ensures the password is formatted correctly for Gmail authentication.
app_password = "".join(os.environ["GMAIL_APP_PASSWORD"].split())

# Create an EmailMessage object to structure the email and its contents.
email = EmailMessage()

# Set the sender's display name and email address.
# formataddr() combines both into a correctly formatted email address.
email["From"] = formataddr(("Python Student", sender_email))

# Define the recipient and subject line.
email["To"] = "your.name@gmail.com"
email["Subject"] = "My First Python Email!"

# Insert dynamic content into the HTML template.
# substitute() replaces the $name placeholder with the recipient's name.
# set_content() tells Python to treat the message body as HTML.
email.set_content(html.substitute({"name": "Andrei"}), "html")

# Handle the email-sending process while accounting for potential errors.
# If an exception occurs, the except block catches it instead of allowing
# the program to terminate without a useful error message.
try:

    # Establish a connection to Gmail's SMTP server.
    # SMTP (Simple Mail Transfer Protocol) is used to send emails.
    # Port 587 supports STARTTLS, which upgrades the connection to encryption.
    # The timeout prevents the program from waiting indefinitely for a response.
    # The with statement automatically closes the connection when finished.
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        # Introduce the client to Gmail and identify the server's capabilities.
        smtp.ehlo()

        # Upgrade the connection to an encrypted TLS session.
        # This protects authentication credentials and email data in transit.
        smtp.starttls()

        # Re-introduce the client after encryption is established.
        # This allows Gmail to communicate its supported features over TLS.
        smtp.ehlo()

        # Authenticate with Gmail using the sender's address and App Password.
        # The App Password is used instead of storing the main account password
        # directly in the source code.
        smtp.login(sender_email, app_password)

        # Submit the prepared email to Gmail for delivery.
        smtp.send_message(email)

        # Confirm that Gmail accepted the message for sending.
        print("Email sent successfully!")

# Catch errors that occur during the connection, authentication or sending process.
except Exception as error:

    # Display the error details to help identify and troubleshoot the problem.
    print(f"Something went wrong: {error}")