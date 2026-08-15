#!/usr/bin/env python

#!/usr/bin/env python

import socket
import ssl
import base64
import os

print("======================================================")
print("                    SMTP MAIL CLIENT")
print("======================================================")

print("Client starting up...\n")

# ------------------------------------------------------------------
# Choose a mail server - GMX email service is also a good option: smtp.gmx.com
mailserver = "smtp.gmail.com"

# ------------------------------------------------------------------
# Credentials
#
# NEVER hardcode a real password/app-password directly in this file.
# Generate a Gmail "App Password" (Google Account -> Security -> App
# Passwords) and set it as an environment variable before running:
#
#   export EEE3093S_SMTP_USER="your.address@gmail.com"
#   export EEE3093S_SMTP_APP_PW="your 16 char app password"
#
EMAIL = "matamelanemalili@gmail.com"
PASS = "wadxmqooeeyvqadg"
if not EMAIL or not PASS:
    raise SystemExit(
        "Set EEE3093S_SMTP_USER and EEE3093S_SMTP_APP_PW environment "
        "variables before running this script."
    )

# ------------------------------------------------------------------
# Message content
SUBJECT = "EEE3093S Demo: Sending Email with SMTP"

HTML_BODY = """\
<html>
  <body style="font-family: Arial, sans-serif; color: #222;">
    <h2 style="color: #003366;">Hello from EEE3093S!</h2>
    <p>This message was sent using a <b>raw socket SMTP client</b> written
    in Python, without any mail-sending library.</p>
    <ul>
      <li>Connected directly to <code>smtp.gmail.com</code> on port 587</li>
      <li>Issued <code>EHLO</code>, <code>STARTTLS</code>, and <code>AUTH PLAIN</code> by hand</li>
      <li>Sent this message body as MIME <i>text/html</i></li>
    </ul>
    <p style="color: #777; font-size: 0.9em;">Sent as a demonstration for
    the EEE3093S "Introduction to Networking" course.</p>
  </body>
</html>
"""

# A plain-text fallback is good practice: some mail clients can't render
# HTML, so we send both parts inside a multipart/alternative MIME message.
PLAIN_BODY = (
    "Hello from EEE3093S!\n\n"
    "This message was sent using a raw socket SMTP client written in "
    "Python, without any mail-sending library.\n"
    "- Connected directly to smtp.gmail.com on port 587\n"
    "- Issued EHLO, STARTTLS, and AUTH PLAIN by hand\n"
    "- Sent this message body as MIME text/html (with this plain-text fallback)\n"
)

endmsg = b'\r\n.\r\n'

print("\nEstablishing connection...\n")

# Create socket and establish a TCP connection with mailserver.
PORT = 587
#Fill in start
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((mailserver, PORT))
#Fill in end

print("\nConnected to", mailserver, "on port", PORT)

recv = s.recv(1024).decode("utf-8")
print(recv)

if recv[:3] != '220':
  print('220 reply not received from server.')

# Send EHLO command and print server response.
print("\nSending EHLO...")
#Fill in start
heloCommand = b'EHLO localhost\r\n'
s.send(heloCommand)
#Fill in end
recv = s.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '250':
  print('250 reply not received from server.')

# Ask the server to upgrade the connection to TLS.
print("\nStarting authentication process...")
#Fill in start
authCommand = b'STARTTLS\r\n'
s.send(authCommand)
#Fill in end
recv = s.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '220':
  print('220 reply not received from server.')

# Restart connection over SSL/TLS.
# Fill in: wrap the existing plaintext socket `s` in a TLS context so
# that everything sent from here on is encrypted.
print("\nRestarting connection (with SSL)...")
#Fill in start
context = ssl.create_default_context()
ssl_socket = context.wrap_socket(s, server_hostname=mailserver)
#Fill in end

heloCommand = b'EHLO gmail.com\r\n'
ssl_socket.send(heloCommand)
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '250':
  print('250 reply not received from server.')

# Authenticate using AUTH PLAIN.
# Fill in: build the "\0username\0password" string, base64-encode it,
# and send it as: AUTH PLAIN <encoded credentials>\r\n
print("\nProviding credentials...")
#Fill in start
combined = f"\0{EMAIL}\0{PASS}".encode("utf-8")
encodedCredentials = base64.b64encode(combined)
ssl_socket.send(b'AUTH PLAIN ')
ssl_socket.send(encodedCredentials)
ssl_socket.send(b'\r\n')
#Fill in end
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '235':
  print('235 reply not received from server.')

# MAIL FROM command.
# Fill in: tell the server who the message is from, in the form
# MAIL FROM:<address>\r\n
print("\nSending MAIL FROM...")
#Fill in start
ssl_socket.send(f"MAIL FROM:<{EMAIL}>\r\n".encode("utf-8"))
#Fill in end
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '250':
  print('250 reply not received from server.')

receipient = input("Enter email to send to: ")

# RCPT TO command.
# Fill in: tell the server who the message is going to, in the form
# RCPT TO:<address>\r\n
#Fill in start
rcptTo = f"RCPT TO:<{receipient}>\r\n"
#Fill in end
print("\nSending RCPT TO...")
ssl_socket.send(rcptTo.encode())
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '250':
  print('250 reply not received from server.')

# DATA command.
print("\nSending DATA...")
ssl_socket.send(b'DATA\r\n')
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv, end="")
if recv[:3] != '354':
  print('354 reply not received from server.')

# ------------------------------------------------------------------
# Build the actual message the DATA command carries.
#
# Everything before the first blank line is HEADERS (From, To, Subject,
# MIME-Version, Content-Type). Everything after is the BODY. Because we
# want both plain text and HTML, we use a multipart/alternative body with
# a boundary string that separates the two parts.
boundary = "EEE3093S_BOUNDARY_42"

# Fill in: construct the header block. It must include From, To, Subject,
# MIME-Version, and a Content-Type that references `boundary` as a
# multipart/alternative message. Each header line must end in \r\n.
#Fill in start
headers = (
    f"From: {EMAIL}\r\n"
    f"To: {receipient}\r\n"
    f"Subject: {SUBJECT}\r\n"
    "MIME-Version: 1.0\r\n"
    f'Content-Type: multipart/alternative; boundary="{boundary}"\r\n'
    "\r\n"
)
#Fill in end

# Fill in: construct the body. It must contain two parts separated by
# "--{boundary}" -- a text/plain part using PLAIN_BODY, and a text/html
# part using HTML_BODY -- and end with the closing boundary
# "--{boundary}--".
#Fill in start
body = (
    f"--{boundary}\r\n"
    "Content-Type: text/plain; charset=utf-8\r\n"
    "Content-Transfer-Encoding: 7bit\r\n"
    "\r\n"
    f"{PLAIN_BODY}\r\n"
    f"--{boundary}\r\n"
    "Content-Type: text/html; charset=utf-8\r\n"
    "Content-Transfer-Encoding: 7bit\r\n"
    "\r\n"
    f"{HTML_BODY}\r\n"
    f"--{boundary}--\r\n"
)
#Fill in end

message = (headers + body).encode("utf-8")

ssl_socket.send(message)
ssl_socket.send(endmsg)
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '250':
  print('250 reply not received from server.')

# QUIT command.
print("\nClosing connection...")
ssl_socket.send(b'QUIT\r\n')
recv = ssl_socket.recv(1024).decode("utf-8")
print(recv)
if recv[:3] != '221':
  print('221 reply not received from server.')