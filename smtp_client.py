import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 2525

def receive_reply(client_file):
    response = client_file.readline()
    print("SERVER:", response.strip())
    return response

def send_command(client, client_file, command):
    print("CLIENT:", command)
    client.sendall((command + "\r\n").encode())
    return receive_reply(client_file)

def main():
    sender = input("From: ")
    recipient = input("To: ")
    subject = input("Subject: ")
    message = input("Message: ")

    client = None

    try:
        print("\nConnecting to SMTP server...")

        client = socket.create_connection(
            (SERVER_HOST, SERVER_PORT), timeout=10
        )

        client_file = client.makefile("r", encoding="utf-8")

        receive_reply(client_file)

        send_command(client, client_file, "EHLO localhost")
        send_command(client, client_file, f"MAIL FROM:<{sender}>")
        send_command(client, client_file, f"RCPT TO:<{recipient}>")
        send_command(client, client_file, "DATA")

        email_content = (
            f"From: {sender}\r\n"
            f"To: {recipient}\r\n"
            f"Subject: {subject}\r\n"
            "\r\n"
            f"{message}\r\n"
            ".\r\n"
        )

        print("CLIENT: Sending email content")
        client.sendall(email_content.encode())

        receive_reply(client_file)

        send_command(client, client_file, "QUIT")

        print("\nSUCCESS: Email sent to SMTP server!")

        client_file.close()

    except Exception as error:
        print("\nFAILED:", error)

    finally:
        if client:
            client.close()

if __name__ == "__main__":
    main()
