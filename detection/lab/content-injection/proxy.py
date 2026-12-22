
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.request import urlopen


class Proxy(BaseHTTPRequestHandler):

    def do_GET(self):
        url = "http://127.0.0.1:8000" + self.path

        with urlopen(url) as response:
            content = response.read().decode("utf-8")

        injected_content = """
        <div style="background: yellow; padding: 10px;">
            CONTEUDO INSERIDO PELO INTERMEDIARIO
        </div>
        """

        content = content.replace(
            "</body>",
            injected_content + "</body>"
        )

        data = content.encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()

        self.wfile.write(data)


HTTPServer(("127.0.0.1", 8080), Proxy).serve_forever()
