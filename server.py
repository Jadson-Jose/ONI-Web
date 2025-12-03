import mimetypes
import os
import socket

HOST = "127.0.0.1"
PORT = 8000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))

server.listen()

print(f"ONI-Web rodando em http://{HOST}:{PORT}")


def load_html(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "<h1>404 - Página não encontrada</h1>"


def static_file(path):
    if not os.path.exists(path):
        return None, None

    type_mime, _ = mimetypes.guess_type(path)

    with open(path, "rb") as f:
        return f.read(), type_mime or "application/octet-stream"


while True:
    client, address = server.accept()
    request = client.recv(1024).decode()

    # Extrair caminho requisitado
    line = request.split("\n")[0]
    path = line.split(" ")[1]

    # Se for arquivo estático (CSS, JS, IMG)
    if path.startswith("/static/"):
        real_path = path.lstrip("/")
        content, type = static_file(real_path)

        if content:
            header = f"HTTP/1.1 200 OK\nContent-Type: {type}\n\n"
            client.sendall(header.encode() + content)
        else:
            client.sendall(b"HTTP/1.1 404 Not Found\n\nArquivo nao encontrado")

        client.close()
        continue

    # Caso seja a página principal
    html = load_html("templates/index.html")

    # content_html = load_html("templates/index.html")

    response = f"HTTP/1.1 200 OK\nContent-Type: text/html; charset=utf-8\n\n{html}"

    client.sendall(response.encode())

    client.close()
