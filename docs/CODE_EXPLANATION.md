# Gmail SMTP Project — Python Code Explanation

This document explains the three Python files in the `email\_playground` project:

1. `connection\_test.py`
2. `auth\_test.py`
3. `email\_sender.py`

The purpose is to explain what each line does, what the Python terms mean, and how the scripts fit together.

\---

# 1\. Python concepts used in all three files

## Imports

An import makes code from another Python module available to your program.

```python
import smtplib
import os
```

* `smtplib` is Python's built-in library for communicating with email servers using SMTP.
* `os` provides functions for interacting with the operating system, including reading environment variables.

These imports:

```python
from email.message import EmailMessage
from email.utils import formataddr
```

make specific tools available directly:

* `EmailMessage` creates and structures an email message.
* `formataddr` formats a display name and email address into a sender field.

## Variables

A variable is a name that refers to a value.

```python
sender\_email = "example@gmail.com"
```

Here, `sender\_email` is the variable name and the text on the right is its value.

## Strings

A string is text. In Python, strings are commonly written inside single or double quotation marks:

```python
subject = "My first Python email!"
```

## Methods and functions

A **function** is reusable code that performs a task. A **method** is a function associated with an object.

For example:

```python
len("Python")
```

`len()` is a built-in function.

```python
email.set\_content("Hello")
```

`set\_content()` is a method called on the `email` object.

## Comments

Python ignores comments when running the program. Comments explain the code to people reading it.

```python
# This is a comment.
```

## `try` and `except`

`try` tells Python to attempt a block of code. If an exception occurs, an appropriate `except` block can handle it.

```python
try:
    print("Trying something")
except Exception as error:
    print(f"An error occurred: {error}")
```

`Exception` is a general category of many Python errors. `error` is the variable that receives information about the exception.

## F-strings

An f-string inserts variable values into text:

```python
name = "Python"
print(f"Hello, {name}!")
```

Output:

```text
Hello, Python!
```

\---

# 2\. Environment variables and credentials

The project reads the Gmail address and App Password from environment variables rather than writing the credentials directly into the source code.

```python
sender\_email = os.environ\["GMAIL\_ADDRESS"].strip()

app\_password = "".join(
    os.environ\["GMAIL\_APP\_PASSWORD"].split()
)
```

### `os.environ`

`os.environ` is a mapping of environment-variable names to their values.

```python
os.environ\["GMAIL\_ADDRESS"]
```

This asks the operating system for the value stored under the key `GMAIL\_ADDRESS`.

The text inside the square brackets must be the **variable name**, not the actual email address.

### `.strip()`

```python
sender\_email = os.environ\["GMAIL\_ADDRESS"].strip()
```

`strip()` returns a string with whitespace removed from the beginning and end.

### `.split()`

```python
os.environ\["GMAIL\_APP\_PASSWORD"].split()
```

`split()` separates a string into pieces wherever whitespace occurs by default.

For example:

```python
"abcd efgh".split()
```

produces:

```python
\["abcd", "efgh"]
```

### `"".join()`

```python
"".join(\["abcd", "efgh"])
```

`join()` combines the pieces using the string before the dot as the separator. Here the separator is an empty string, so the result is:

```text
abcdefgh
```

The full expression removes spaces from the App Password before passing it to Gmail.

### Why check the password length?

```python
len(app\_password)
```

`len()` counts the number of characters. A Google App Password is normally 16 characters after whitespace is removed.

Do not print the password itself.

\---

# 3\. File one — `connection\_test.py`

## Purpose

This script tests only the SMTP connection and TLS encryption. It does not read credentials, authenticate, or send an email.

## Code with comments

```python
import smtplib
# Import smtplib so Python can communicate with an SMTP server.

try:
    # Try to run the connection steps below.
    # If an exception occurs, the except block handles it.
    print("Connecting to Gmail...")

    # Open a connection to Gmail's SMTP server.
    # "smtp.gmail.com" is the server hostname.
    # 587 is the port used with STARTTLS.
    # timeout=30 sets the maximum wait for a response in seconds.

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        # "with" manages the connection.
        # The connection is closed automatically when this block ends.
        print("Connection established!")

        # EHLO means Extended Hello.
        # It introduces this client to the SMTP server and asks
        # the server to advertise its supported capabilities.
        smtp.ehlo()

        print("Server identification successful!")

        # STARTTLS asks the server to upgrade the SMTP connection
        # to an encrypted TLS connection.
        smtp.starttls()

        print("Encrypted TLS connection established!")

        # Identify the client again after TLS has been established.
        # The SMTP conversation now takes place over the encrypted connection.
        smtp.ehlo()

        print("TLS server identification successful!")

except Exception as error:
    # If any step above raises an exception, display its details.
    print(f"Connection failed: {error}")
```

## Important parts explained

### `smtplib.SMTP()`

Creates an SMTP client connection.

```python
smtplib.SMTP("smtp.gmail.com", 587, timeout=30)
```

* `"smtp.gmail.com"` is the server hostname.
* `587` is the TCP port.
* `timeout=30` sets a 30-second timeout.

### `with`

The `with` statement uses a context manager. It makes sure the SMTP connection is closed when the block finishes, including when an error occurs inside the block.

### `smtp.ehlo()`

EHLO means Extended Hello. It introduces the client to the SMTP server and requests the server's supported capabilities.

### `smtp.starttls()`

STARTTLS upgrades the existing SMTP connection to use TLS encryption.

### Expected output

```text
Connecting to Gmail...
Connection established!
Server identification successful!
Encrypted TLS connection established!
TLS server identification successful!
```

A successful result confirms the basic SMTP connection and TLS handshake. It does not confirm that the login details work.

\---

# 4\. File two — `auth\_test.py`

## Purpose

This script tests whether Gmail accepts the account credentials.

It:

1. Reads the environment variables.
2. Removes whitespace from the App Password.
3. Prints safe checks about the values.
4. Connects to Gmail.
5. Starts TLS.
6. Attempts authentication.
7. Displays the result or an error.

It does not send an email.

## Code with comments

```python
import smtplib
import os

# smtplib handles SMTP communication.
# os lets Python read environment variables.

# Read the Gmail address from the environment.
# strip() removes whitespace at the start and end.

sender\_email = os.environ\["GMAIL\_ADDRESS"].strip()

# Read the App Password from the environment.
# split() separates the string at whitespace.
# "".join() combines the pieces without spaces.

app\_password = "".join(
    os.environ\["GMAIL\_APP\_PASSWORD"].split()
)

# bool() converts the email address into True or False.
# This checks that a non-empty value was loaded without printing it.

print("Email address loaded:", bool(sender\_email))

# len() counts the characters in the cleaned App Password.
# A Google App Password is normally 16 characters.

print("App password length:", len(app\_password))

try:
    # Connect to Gmail's SMTP server using port 587.
    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        # Introduce the client to the server.
        smtp.ehlo()

        # Upgrade the connection to encrypted TLS.
        smtp.starttls()

        # Identify the client again over the encrypted connection.
        smtp.ehlo()

        print("TLS connection successful.")
        print("Attempting authentication...")

        # Send the Gmail address and App Password for authentication.
        smtp.login(sender\_email, app\_password)

        # This line runs only if the login succeeds.
        print("Gmail authentication successful!")

except smtplib.SMTPAuthenticationError as error:
    # This specific exception means the server rejected authentication.
    print("Authentication rejected:", error)

except smtplib.SMTPServerDisconnected as error:
    # This exception means the SMTP connection was closed unexpectedly.
    print("Server disconnected:", error)

except Exception as error:
    # Catch other exceptions that were not handled above.
    print("Other error:", error)
```

## Important parts explained

### `bool(sender\_email)`

`bool()` converts a value to `True` or `False`.

* A non-empty string returns `True`.
* An empty string returns `False`.

This lets the script confirm that an address was loaded without displaying it.

### `smtp.login()`

```python
smtp.login(sender\_email, app\_password)
```

This attempts to authenticate with the SMTP server using the email address and App Password.

If Gmail accepts the credentials, the method completes without raising an authentication exception.

### Specific exception handling

```python
except smtplib.SMTPAuthenticationError as error:
```

Handles an authentication rejection.

```python
except smtplib.SMTPServerDisconnected as error:
```

Handles an unexpected server disconnection.

```python
except Exception as error:
```

Handles other exceptions.

The more specific exceptions come before the general `Exception` handler so that the script can report more useful information.

### Expected successful output

```text
Email address loaded: True
App password length: 16
TLS connection successful.
Attempting authentication...
Gmail authentication successful!
```

A successful result confirms that the credentials were accepted.

\---

# 5\. File three — `email\_sender.py`

## Purpose

This is the main application. It creates an email, connects to Gmail, authenticates, and submits the message for sending.

## Code with comments

```python
import smtplib
import os

# smtplib provides SMTP email-server communication.
# os provides access to environment variables.
from email.message import EmailMessage

# EmailMessage is used to create and structure an email.
from email.utils import formataddr

# formataddr formats a display name and email address together.


# --------------------------------------------------
# 1. RETRIEVE THE CREDENTIALS
# --------------------------------------------------

# Retrieve the Gmail address from the environment variables.
# strip() removes whitespace from the beginning and end.

sender\_email = os.environ\["GMAIL\_ADDRESS"].strip()

# Retrieve the App Password.
# split() separates the text at whitespace.
# join() combines the pieces without spaces.

app\_password = "".join(
    os.environ\["GMAIL\_APP\_PASSWORD"].split()
)


# --------------------------------------------------
# 2. CREATE THE EMAIL MESSAGE
# --------------------------------------------------

# Create a new EmailMessage object.
# This object will hold the email's headers and body.
email = EmailMessage()

# Set the sender's display name and email address.
# formataddr() combines "Python Master" with sender\_email.
email\["From"] = formataddr(("Python Master", sender\_email))

# Set the recipient's email address.
email\["To"] = "recipient@example.com"

# Set the email subject.
email\["Subject"] = "My first Python email!"

# Set the plain-text body of the email.
email.set\_content("I am a Python Master!")


# --------------------------------------------------
# 3. CONNECT, AUTHENTICATE, AND SEND
# --------------------------------------------------

try:
    # Connect to Gmail's SMTP server.
    # Port 587 is used with STARTTLS.
    # timeout=30 sets a 30-second timeout.

    with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as smtp:

        # Introduce the client to Gmail.
        smtp.ehlo()

        # Upgrade the connection to encrypted TLS.
        smtp.starttls()

        # Identify the client again over TLS.
        smtp.ehlo()

        # Authenticate using the Gmail address and App Password.
        smtp.login(sender\_email, app\_password)


        # Submit the completed email message to Gmail.
        smtp.send\_message(email)

        # Print this only if send\_message() completes successfully.
        print("Email sent successfully!")

except Exception as error:
    # Display information about an error if one occurs.

    print(f"Something went wrong: {error}")
```

Replace `recipient@example.com` with the intended recipient's email address before running the script.

## Email components explained

### `EmailMessage()`

Creates an email message object. The object holds information such as the sender, recipient, subject, and message body.

### `email\["From"]`

Sets the sender header.

### `formataddr()`

```python
formataddr(("Python Master", sender\_email))
```

Combines a display name and email address into a correctly formatted sender value.

### `email\["To"]`

Sets the recipient header.

### `email\["Subject"]`

Sets the subject line.

### `email.set\_content()`

Sets the plain-text body of the email.

### `smtp.send\_message()`

Submits the completed message through the SMTP connection.

A successful return means Gmail accepted the message for submission. It does not guarantee that the recipient's inbox will display it; check the inbox and spam folder.

\---

# 6\. How the three scripts work together

The scripts test progressively more of the email process.

|Script|Tests|Does it send an email?|
|-|-|-|
|`connection\_test.py`|SMTP connection and TLS|No|
|`auth\_test.py`|Connection, TLS, and Gmail login|No|
|`email\_sender.py`|Connection, TLS, login, and message submission|Yes|

Recommended order:

```text
connection\_test.py
        |
        v
auth\_test.py
        |
        v
email\_sender.py
```

If the connection test fails, fix the connection before moving on.

If the connection test succeeds but authentication fails, focus on credentials or account authentication.

If authentication succeeds but sending fails, investigate the email message and the specific sending error.

\---

# 7\. SMTP terminology

|Term|Meaning|
|-|-|
|SMTP|Simple Mail Transfer Protocol; used to send email.|
|Server|A computer or service that provides functionality to clients.|
|Hostname|A readable network name, such as `smtp.gmail.com`.|
|Port|A numbered endpoint used by network services.|
|TCP|Transmission Control Protocol; provides a reliable network connection.|
|DNS|Domain Name System; translates hostnames into IP addresses.|
|TLS|Transport Layer Security; encrypts network communication.|
|STARTTLS|A command that upgrades an existing connection to TLS.|
|EHLO|Extended Hello; identifies the SMTP client and requests server capabilities.|
|Authentication|Verifying the identity of an account or user.|
|App Password|A Google-generated password for an application or device.|

\---

# 8\. Python terminology quick reference

|Term|Meaning|
|-|-|
|Library|Reusable code that provides functionality.|
|Module|A Python file containing code.|
|Import|Makes a module or selected functionality available.|
|Variable|A name that refers to a value.|
|String|A sequence of text characters.|
|Object|An instance of a class.|
|Class|A definition used to create objects.|
|Function|A reusable block of code.|
|Method|A function associated with an object.|
|Parameter|A named input in a function or method definition.|
|Argument|A value supplied when calling a function or method.|
|Return value|The result a function or method gives back.|
|Exception|An event representing an error or unexpected condition.|
|`try`|Starts a block of code where exceptions may be handled.|
|`except`|Defines what to do when a matching exception occurs.|
|`with`|Uses a context manager to manage a resource's lifecycle.|
|`len()`|Counts the number of items or characters.|
|`bool()`|Converts a value to `True` or `False`.|
|`print()`|Displays information in the terminal.|



