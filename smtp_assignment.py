import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 25

SENDER = "izzati@gmail.com"
RECIPIENT = "miera@gmail.com"

SUBJECT = "SMTP Assignment"
MESSAGE = "Hello ! This is my SMTP assignment."

def receive_reply(client):
 response = client.makefile("r", encoding = "utf-8"). readline()
 print("SERVER:", response.strip())
 return response

def send_command(client, command):
 print("CLIENT:", command)
 client.sendall((command + "\r\n"). encode())
 return receive_reply(client)

def main():
    print("Connecting to SMTP server....")

    try:
        client = socket.create_connection(
            (SERVER_HOST, SERVER_PORT),
            timeout=10
            )

        receive_reply(client)
        send_command(client, "EHLO localhost")
        send_command(client, f"MAIL FROM:<{SENDER}>")
        send_command(client, f"RCPT TO:<{RECIPIENT}>")
        send_command(client, "DATA")

        email_content = (
            f"From: {SENDER}\r\n"
            f"To: {RECIPIENT}\r\n"
            f"Subject: {SUBJECT}\r\n"
            f"\r\n"
            f"{MESSAGE}\r\n"
            ".\r\n"
            )

        print("CLIENT: Sending email content")
        client.sendall(email_content.encode())
        receive_reply(client)

        send_command(client, "QUIT")
        client.close()
        print("\nSUCCESS: Email sent to SMTP server.")

    except Exception as error:
        print("\nFAILED: Unable to send email.")
        print("Error:", error)

if __name__=="__main__":
 main()
