from http.server import HTTPServer, BaseHTTPRequestHandler
import os


class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # На любой GET-запрос возвращаем страницу "Контакты"
        try:
            with open('templates/contacts.html', 'rb') as file:  # 'rb' - читаем как байты
                html_content = file.read()

            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(html_content)  # Уже байты

        except FileNotFoundError:
            self.send_response(404)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b'<h1>404 - Page not found</h1>')

    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)

        print("=" * 50)
        print("POST request received:")
        print(post_data.decode('utf-8'))
        print("=" * 50)

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b'OK')


def run_server():
    server_address = ('', 8000)
    httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
    print('Server running on http://localhost:8000')
    print('Any GET request returns contacts.html')
    httpd.serve_forever()


if __name__ == '__main__':
    run_server()