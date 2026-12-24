A beginner Python project that demonstrates how to send HTML-formatted emails through Gmail using SMTP.

The project explores Python's built-in email and networking libraries, environment variables, secure connections, and error handling.

Features

    Connects to Gmail's SMTP server.
    Uses STARTTLS encryption for secure communication.
    Authenticates using Gmail App Passwords.
    Sends HTML-formatted emails.
    Uses an external HTML template with dynamic content.
    Stores credentials in environment variables rather than hardcoding them.
    Includes error handling for connection and authentication issues.

Technologies Used

    Python 3
    smtplib – Handles SMTP connections and email delivery.
    email.message – Creates and structures email messages.
    email.utils – Formats email addresses.
    string.Template – Inserts dynamic content into HTML templates.
    pathlib – Reads the external HTML template.
    os – Retrieves environment variables.
    HTML – Defines the email layout and content.
