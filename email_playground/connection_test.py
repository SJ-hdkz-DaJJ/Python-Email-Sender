import smtplib

# Attempt to establish a connection with Gmail's outgoing mail server.
# The try/except structure allows us to handle connection errors gracefully.
try:

    print("Connecting to Gmail...")

    # Create an SMTP connection to Gmail.
    # smtp.gmail.com is Gmail's outgoing mail server.
    # Port 587 supports STARTTLS, which upgrades the connection to encryption.
    # timeout=30 prevents the program from waiting indefinitely for a response.
    # The 'with' statement automatically closes the connection when finished.
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        print("Connection established!")

        # EHLO (Extended Hello) identifies the client to the SMTP server.
        # It also requests information about the server's supported capabilities.
        smtp.ehlo()

        print("Server identification successful!")

        # Upgrade the existing SMTP connection to use TLS encryption.
        # This helps protect information exchanged between Python and Gmail.
        smtp.starttls()

        print("Encrypted TLS connection established!")

        # Re-identify the client after encryption is enabled.
        # This allows the server to communicate its capabilities over TLS.
        smtp.ehlo()

        print("TLS server identification successful!")

# Catch exceptions raised during the connection or TLS negotiation process.
except Exception as error:

    # Display the error message to help identify and troubleshoot the issue.
    print(f"Connection failed: {error}")