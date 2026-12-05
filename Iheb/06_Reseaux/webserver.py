import socket

serveur = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
serveur.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

serveur.bind(("127.0.0.1", 8080))
serveur.listen()

print("Serveur en attente...")

if True:

    connexion, adresse = serveur.accept()

    requete = connexion.recv(2048).decode()
    print(requete)

    html = """
    <!DOCTYPE html>
    <html>
        <head>
            <title>Mon serveur NSI</title>
        </head>
        <body>
            <h1>Bonjour les élèves de NSI !</h1>
            <p>Cette page est envoyée par un serveur Python.</p>
            <footer style="font-size:8pt;">@chatgpt</footer>
        </body>
    </html>
    """

    contenu = html.encode("utf-8")

    reponse = ("HTTP/1.1 200 OK\r\n"
               "Content-Type: text/html; charset=utf-8\r\n"
               f"Content-Length: {len(contenu)}\r\n"
               "Connection: close\r\n"
               "\r\n").encode("utf-8") + contenu

    connexion.sendall(reponse)

    connexion.close()
