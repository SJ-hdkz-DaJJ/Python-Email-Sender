# Gmail SMTP Project — Setup \& Troubleshooting Guide

**Project:** `email\_playground`  
**Python:** 3.11  
**Mail provider:** Gmail  
**Connection:** SMTP on port 587 using STARTTLS

This guide records the setup and the exact troubleshooting sequence used to get the Python project connecting to Gmail, authenticating, and sending email.

\---

## 1\. Understand the stages

The email process has several separate stages. Test them in order so you can identify exactly where a failure occurs.

1. **Environment variables:** Python can read the Gmail address and App Password.
2. **Internet and DNS:** Windows can reach the internet and resolve Gmail's server name.
3. **TCP connection:** Windows can reach Gmail on SMTP port 587.
4. **SMTP and TLS:** Python can connect to Gmail and upgrade the connection to encrypted TLS.
5. **Authentication:** Gmail accepts the address and App Password.
6. **Sending:** Python submits the message to Gmail.

A successful test at one stage does not automatically prove the next stage works.

\---

## 2\. One-time Gmail setup

1. Sign in to the Google Account that will send the email.
2. Enable 2-Step Verification if it is not already enabled.
3. Open Google's App Passwords page: [https://myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords)
4. Create an App Password and give it a recognisable name, such as `Python Email Project`.
5. Use that App Password in your environment variable, not your normal Google password.

Google normally displays an App Password in groups with spaces. The password itself is normally **16 characters**.

If App Passwords are unavailable, the account may be subject to restrictions. Do not try to work around an organisation's security policy; use an approved authentication method.

\---

## 3\. Set environment variables in PowerShell

Open the PyCharm terminal. Make sure the terminal is PowerShell.

Enter the two assignments separately:

```powershell
$env:GMAIL\_ADDRESS="your\_email@gmail.com"
```

Press Enter, then:

```powershell
$env:GMAIL\_APP\_PASSWORD="your\_app\_password"
```

These commands set environment variables for the **current PowerShell session**. They are available to Python programs launched from that terminal. They disappear when that session is closed.

### Check that the variables are present

Check the address without needing to paste it into chat:

```powershell
Test-Path Env:GMAIL\_ADDRESS
```

Expected: `True`

Check that the App Password variable exists:

```powershell
Test-Path Env:GMAIL\_APP\_PASSWORD
```

Expected: `True`

Check its length without displaying the password:

```powershell
$env:GMAIL\_APP\_PASSWORD.Length
```

This counts spaces as characters.

Check the length after removing whitespace:

```powershell
($env:GMAIL\_APP\_PASSWORD -replace '\\s','').Length
```

Expected for a normal Google App Password: `16`

**Do not use `echo $env:GMAIL\_APP\_PASSWORD` or otherwise print the password.**

### Why the two commands must be separated

This causes a PowerShell parser error because the assignments are not separated:

```powershell
$env:GMAIL\_ADDRESS="your\_email@gmail.com" $env:GMAIL\_APP\_PASSWORD="your\_app\_password"
```

Use two lines, or separate them with a semicolon:

```powershell
$env:GMAIL\_ADDRESS="your\_email@gmail.com"; $env:GMAIL\_APP\_PASSWORD="your\_app\_password"
```

### If you change a variable in Windows Settings

If you edit permanent Windows environment variables through System Properties, restart the PyCharm terminal (and, if necessary, PyCharm) so the new process receives the updated values.

\---

## 4\. Troubleshooting sequence — run these in order

Run each command in PowerShell and compare your output with the expected result.

### Test 1 — Check general internet connectivity

```powershell
ping google.com
```

**What it does:** Sends network echo requests to `google.com`. Replies suggest that your computer can reach that host.

**What to look for:** Replies and ideally `0% loss`.

**If it fails:** Check that Wi-Fi or Ethernet is connected. Note that some servers or networks block ping, so a failed ping alone does not prove the internet is down. Continue with the DNS and TCP tests.

### Test 2 — Check DNS resolution for Gmail

```powershell
nslookup smtp.gmail.com
```

**What it does:** Asks your configured DNS resolver to find the IP address associated with `smtp.gmail.com`.

**What to look for:** A response containing one or more IP addresses.

**If it fails:** Check the network connection and DNS configuration. You can retry after reconnecting to the network. Do not replace Gmail's hostname with a copied IP address; Gmail's server addresses can change.

### Test 3 — Check whether SMTP port 587 is reachable

```powershell
Test-NetConnection smtp.gmail.com -Port 587
```

**What it does:** Tests whether Windows can establish a TCP connection to Gmail's SMTP server on port 587.

**What to look for:**

```text
TcpTestSucceeded : True
```

**If it is `False`:** The server name may resolve correctly, but the network connection to that port is failing. Check firewall, antivirus, router, VPN, or network restrictions. If you are on a school or work network, the administrator may restrict SMTP traffic.

**Important:** The output should show remote port `587`. If it shows another port, check the command you entered.

### Test 4 — Run the Python connection test

From the project folder:

```powershell
python connection\_test.py
```

Expected output:

```text
Connecting to Gmail...
Connection established!
Server identification successful!
Encrypted TLS connection established!
TLS server identification successful!
```

**What this proves:** Python can open the SMTP connection, identify itself to Gmail, and successfully start TLS encryption.

**What it does not prove:** It does not test your email address, App Password, authentication, or message delivery.

If this fails, note the exact error and use the error reference below.

### Test 5 — Run the Python authentication test

First confirm that the environment variables are set in the same PowerShell terminal. Then run:

```powershell
python auth\_test.py
```

Expected output:

```text
Email address loaded: True
App password length: 16
TLS connection successful.
Attempting authentication...
Gmail authentication successful!
```

**What this proves:** Python loaded the credentials, established TLS, and Gmail accepted the login.

If the password length is not 16, check the environment variable carefully. Do not add a random character. If the generated App Password was copied incorrectly, generate a new one and update the variable.

### Test 6 — Send a test email

Once the connection and authentication tests pass, run:

```powershell
python email\_sender.py
```

Make sure the `To` field in `email\_sender.py` contains an email address you are authorised to send a test message to.

Expected output:

```text
Email sent successfully!
```

This means Gmail accepted the message for submission. Check the recipient's inbox and spam folder. A successful SMTP submission does not guarantee that the message appears in the inbox; delivery can be affected by filtering or recipient-server rules.

\---

## 5\. Error reference

### `KeyError: 'GMAIL\_ADDRESS'` or `KeyError: 'GMAIL\_APP\_PASSWORD'`

**Meaning:** Python cannot find the named environment variable.

**Check:**

```powershell
Test-Path Env:GMAIL\_ADDRESS
Test-Path Env:GMAIL\_APP\_PASSWORD
```

If either returns `False`, set that variable in the current terminal:

```powershell
$env:GMAIL\_ADDRESS="your\_email@gmail.com"
$env:GMAIL\_APP\_PASSWORD="your\_app\_password"
```

In Python, use the variable names as the keys:

```python
sender\_email = os.environ\["GMAIL\_ADDRESS"]
app\_password = os.environ\["GMAIL\_APP\_PASSWORD"]
```

Do not put your actual email address or password inside the square brackets.

### PowerShell: `Unexpected token '$env:GMAIL\_APP\_PASSWORD'`

**Meaning:** PowerShell could not parse two assignments entered as one command without a separator.

**Fix:** Enter each assignment on its own line, or put a semicolon between them.

### App Password length is 15 instead of 16

**Meaning:** The value Python reads contains only 15 non-whitespace characters.

Check:

```powershell
$env:GMAIL\_APP\_PASSWORD.Length
($env:GMAIL\_APP\_PASSWORD -replace '\\s','').Length
```

The first command counts spaces. The second removes whitespace before counting.

**Fix:** Copy the complete generated App Password again. If necessary, generate a new one and update the environment variable. Do not guess or append a random character.

### `socket.gaierror: \[Errno 11001] getaddrinfo failed`

**Meaning:** Python could not resolve the server hostname to an IP address. This is usually a DNS or network-resolution problem.

Run, in order:

```powershell
ping google.com
nslookup smtp.gmail.com
Test-NetConnection smtp.gmail.com -Port 587
```

Use the results to distinguish general connectivity, DNS resolution, and TCP port access.

### `smtplib.SMTPServerDisconnected: Connection unexpectedly closed`

**Meaning:** The SMTP connection was closed unexpectedly. The stage at which it happened matters.

* If `connection\_test.py` fails, investigate network access, SMTP connectivity, and TLS.
* If `connection\_test.py` succeeds but `auth\_test.py` fails, investigate authentication, account restrictions, and the App Password.
* If authentication succeeds but sending fails, inspect the message, recipient, and the specific SMTP error.

This error by itself does **not** prove that the password is wrong.

### `smtplib.SMTPAuthenticationError`

**Meaning:** The server returned an authentication rejection.

Check that:

* The Gmail address belongs to the account that generated the App Password.
* You are using the Google-generated App Password, not the normal Google password.
* The password is complete and has not been revoked.
* The account allows this authentication method.

If needed, generate a new App Password and update the environment variable.

### `TcpTestSucceeded : False`

**Meaning:** Windows could not establish a TCP connection to the SMTP server on port 587.

Check the network, VPN, firewall, antivirus, router, or network administrator's restrictions. DNS can work while the TCP connection is blocked.

\---

## 6\. Quick decision tree

|Result|Next action|
|-|-|
|Environment variable check is `False`|Set the missing variable in this PowerShell session.|
|Password length is not 16|Correct the stored App Password; do not guess characters.|
|`ping` fails|Check connectivity; remember ping can be blocked.|
|`nslookup` fails|Investigate DNS or network configuration.|
|`Test-NetConnection` is `False`|Investigate access to TCP port 587.|
|PowerShell network tests pass, Python connection test fails|Investigate Python, local security software, or the SMTP/TLS connection.|
|Connection test passes, authentication test fails|Investigate credentials and Google account restrictions.|
|Authentication passes, sending fails|Investigate message details and the returned SMTP error.|

\---

## 7\. Important reminders

* Run the tests in order; do not change several things at once.
* Run the scripts from the project folder and from the same PowerShell session where you set the environment variables.
* The `$env:` assignments are temporary and disappear when the terminal session closes.
* Never commit credentials to GitHub.
* Never paste a real App Password into source code, screenshots, chat, or logs.
* If a real App Password is exposed, revoke it in your Google Account and generate a replacement.
* Keep the exact error text. The error type and the line where it occurs help identify the failing stage.

\---

Use `connection\_test.py` for network/TLS checks, `auth\_test.py` for login checks, and `email\_sender.py` to send the actual message.

