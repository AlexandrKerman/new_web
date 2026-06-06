from http.server import BaseHTTPRequestHandler, HTTPServer
import time

from adodbapi import connect

hostName = "localhost"
serverPort = 8080

class MyServer(BaseHTTPRequestHandler):
    """
        Специальный класс, который отвечает за
        обработку входящих запросов от клиентов
    """
    def do_GET(self):
        """ Метод для обработки входящих GET-запросов """
        if self.path == '/assets/styles/main.css':
            self.send_response(200)
            self.send_header("Content-type", "text/css")
            self.end_headers()
            content = self.read_file('assets/styles/main.css')
            self.wfile.write(bytes(content, 'utf-8'))

        elif self.path == '/':
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            content = self.read_file('templates/index.html')
            self.wfile.write(bytes(content, "utf-8"))

        else:
            self.send_response(404)
            self.end_headers()
            self.wfile.write(bytes("Page not found", 'utf-8'))

    @staticmethod
    def read_file(file_name: str):
        with open(file_name, mode='r', encoding='utf-8') as template:
            file_content = template.read()
        return file_content


if __name__ == "__main__":
    webServer = HTTPServer((hostName, serverPort), MyServer)
    print("Server started http://%s:%s" % (hostName, serverPort))

    try:
        webServer.serve_forever()
    except KeyboardInterrupt:
        pass

    webServer.server_close()
    print("Server stopped.")