import socket

HOST = "127.0.0.1"
PORT = 2525
OUTPUT_FILE = "received_emails.txt"


def handle_client(conn, address):
    print("Client connected:", address)

    sender = ""
    recipients = []
    email_data = []
    receiving_data = False

    client_file = conn.makefile("r", encoding="utf-8")

    def send_reply(message):
        conn.sendall((message + "\r\n").encode())

    try:
        send_reply("220 Local SMTP Server Ready")

        while True:
            line = client_file.readline()

            if not line:
                break

            command = line.strip()
            print("CLIENT:", command)

            if receiving_data:
                if command == ".":
                    receiving_data = False

                    with open(OUTPUT_FILE, "a") as file:
                        file.write("\n--- NEW EMAIL ---\n")
                        file.write("From: " + sender + "\n")
                        file.write("To: " + ", ".join(recipients) + "\n")
                        file.write("\n".join(email_data))
                        file.write("\n" + "-" * 40 + "\n")

                    send_reply("250 Message accepted")
                    print("Email saved successfully!")

                else:
                    email_data.append(command)

                continue

            upper_command = command.upper()

            if upper_command.startswith("EHLO") or upper_command.startswith("HELO"):
                send_reply("250 Hello Client")

            elif upper_command.startswith("MAIL FROM:"):
                sender = command[10:].strip()
                send_reply("250 Sender accepted")

            elif upper_command.startswith("RCPT TO:"):
                recipients.append(command[8:].strip())
                send_reply("250 Recipient accepted")

            elif upper_command == "DATA":
                receiving_data = True
                email_data = []
                send_reply("354 Enter message, end with a single dot")

            elif upper_command == "RSET":
                sender = ""
                recipients = []
                email_data = []
                send_reply("250 Reset successful")

            elif upper_command == "NOOP":
                send_reply("250 OK")

            elif upper_command == "QUIT":
                send_reply("221 Goodbye")
                break

            else:
                send_reply("500 Command not recognized")

    except Exception as error:
        print("Server error:", error)

    finally:
        client_file.close()
        conn.close()
        print("Client disconnected:", address)


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen(5)

    print("SMTP SERVER STARTED")
    print("Listening on", HOST, "port", PORT)
    print("Waiting for clients...")

    try:
        while True:
            conn, address = server.accept()
            handle_client(conn, address)

    except KeyboardInterrupt:
        print("\nSMTP server shutting down.")

    finally:
        server.close()


if __name__ == "__main__":
    main()
