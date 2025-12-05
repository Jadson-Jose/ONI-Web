import mimetypes
import os
import socket

HOST = "127.0.0.1"
PORT = 8000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen()

print(f"ONI-Web running at http://{HOST}:{PORT}")


def load_html(filename):
    """Load an HTML file from the templates folder."""
    path = os.path.join("templates", filename)
    if os.path.exists(path):
        with open(path, "r", encoding="utf-8") as file:
            content = file.read()
        return "HTTP/1.1 200 OK\nContent-Type: text/html; charset=utf-8\n\n" + content

    return (
        "HTTP/1.1 404 Not Found\n"
        "Content-Type: text/html; charset=utf-8\n\n"
        "<h1>404 - Page not found</h1>"
    )


def load_static(path):
    """Return static file content (CSS, JS, images)."""
    if not os.path.exists(path):
        return None, None

    mime_type, _ = mimetypes.guess_type(path)

    with open(path, "rb") as file:
        return file.read(), mime_type or "application/octet-stream"


while True:
    client, address = server.accept()
    request = client.recv(2048).decode()

    if not request:
        client.close()
        continue

    # Extract route
    request_line = request.split("\n")[0]
    route = request_line.split(" ")[1]

    # Serve static files
    if route.startswith("/static/"):
        real_path = route.lstrip("/")
        content, mime_type = load_static(real_path)

        if content:
            header = f"HTTP/1.1 200 OK\nContent-Type: {mime_type}\n\n"
            client.sendall(header.encode() + content)
        else:
            client.sendall(b"HTTP/1.1 404 Not Found\n\nFile not found")

        client.close()
        continue

    # Serve HTML pages
    if route == "/":
        response = load_html("index.html")
    elif route == "/about":
        response = load_html("about.html")
    elif route == "/lore":
        response = load_html("lore.html")
    elif route == "/projects":
        response = load_html("projects.html")
    else:
        response = (
            load_html("404.html")
            if os.path.exists("templates/404.html")
            else (
                "HTTP/1.1 404 Not Found\n"
                "Content-Type: text/html\n\n"
                "<h1>404 - Page not found</h1>"
            )
        )

    client.sendall(response.encode())
    client.close()
