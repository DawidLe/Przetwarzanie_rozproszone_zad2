import json
from http.server import BaseHTTPRequestHandler
from urllib.parse import urlsplit


class JsonHandler(BaseHTTPRequestHandler):
    def respond(self, status, data):
        body = json.dumps(data, ensure_ascii=False).encode('utf-8')
        self.send_response(status)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def get_id(self, resource):
        parts = urlsplit(self.path).path.strip('/').split('/')
        if len(parts) == 2 and parts[0] == resource and parts[1].isdigit():
            return int(parts[1])
        return None

    def log_message(self, fmt, *args):
        print(f'[{self.log_date_time_string()}] {fmt % args}', flush=True)
