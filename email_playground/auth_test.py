import smtplib
import os

# Retrieve the Gmail address from the system's environment variables.
# Keeping credentials outside the source code reduces the risk of
# accidentally exposing sensitive information when sharing the project.
# strip() removes any leading or trailing whitespace.
sender_email = os.environ["GMAIL_ADDRESS"].strip()

# Retrieve and clean the Gmail App Password.
# split() separates the password wherever whitespace occurs.
# join() combines the pieces without spaces.
# This is useful because Gmail App Passwords are sometimes displayed
# with spaces for readability, but authentication requires the actual password.
app_password = "".join(
    os.environ["GMAIL_APP_PASSWORD"].split()
)

# Perform basic checks without exposing sensitive credentials.
# bool() converts the email address into True or False depending on
# whether it contains a value.
print("Email address loaded:", bool(sender_email))

# len() returns the number of characters in the App Password.
# This helps confirm that a value was loaded without revealing the password.
print("App password length:", len(app_password))

# Attempt to establish a secure connection and authenticate with Gmail.
# Specific exceptions are handled separately below to make troubleshooting easier.
try:

    # Establish an SMTP connection using Gmail's outgoing mail server.
    # Port 587 supports STARTTLS encryption.
    # timeout=30 limits how long the program waits for a server response.
    # The context manager automatically closes the connection when finished.
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        # Introduce the client to Gmail and request its supported capabilities.
        smtp.ehlo()

        # Upgrade the connection to an encrypted TLS session.
        # This protects authentication credentials while they travel across the network.
        smtp.starttls()

        # Re-introduce the client after encryption is established.
        # The server can now communicate its capabilities over the encrypted connection.
        smtp.ehlo()

        print("TLS connection successful.")

        # Begin the authentication process using the stored credentials.
        print("Attempting authentication...")

        # Submit the Gmail address and App Password for authentication.
        # Gmail verifies these credentials before granting access to the SMTP service.
        smtp.login(sender_email, app_password)

        # Reaching this point means Gmail accepted the authentication.
        print("Gmail authentication successful!")

# Handle errors specifically related to authentication.
# This may occur when Gmail rejects the supplied credentials.
except smtplib.SMTPAuthenticationError as error:

    print("Authentication rejected:", error)

# Handle unexpected disconnections from the SMTP server.
# This can happen if the server closes the connection during communication.
except smtplib.SMTPServerDisconnected as error:

    print("Server disconnected:", error)

# Catch other unexpected errors that were not handled above.
# Keeping a general exception handler ensures that other failures
# still produce useful diagnostic information.
except Exception as error:

    print("Other error:", error)