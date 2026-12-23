
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import urlopen
from urllib.error import URLError, HTTPError


class Proxy(BaseHTTPRequestHandler):

    def do_GET(self):
        print(f"[+] Requisicao recebida: {self.path}")

        url = "http://127.0.0.1:8000" + self.path

        try:
            with urlopen(url, timeout=5) as response:
                content = response.read().decode("utf-8")

            injected_content = """
            <div style="background: yellow; padding: 10px;">
                CONTEUDO INSERIDO PELO INTERMEDIARIO
            </div>
            """

            if "</body>" in content:
                content = content.replace(
                    "</body>",
                    injected_content + "</body>"
                )

            data = content.encode("utf-8")

            self.send_response(200)
            self.send_header(
                "Content-Type",
                "text/html; charset=utf-8"
            )
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()

            self.wfile.write(data)

            print("[+] Conteudo modificado e enviado!")

        except (URLError, HTTPError, TimeoutError) as error:
            print(f"[-] Erro ao acessar servidor original: {error}")
            self.send_error(502, "Erro no servidor original")


HTTPServer(("127.0.0.1", 8080), Proxy).serve_forever()
