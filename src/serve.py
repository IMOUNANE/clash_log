
import os
from http.server import SimpleHTTPRequestHandler
import logging
from http.server import SimpleHTTPRequestHandler, HTTPServer
class SingleFileHandler(SimpleHTTPRequestHandler):
    """HTTP server that returns a single file."""
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*') # Allow all domains
            self.send_header('Access-Control-Allow-Methods', 'GET')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type, Authorization')
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            try:
                # We fetch the merged file
                with open(os.path.join("data", "battlelogs.json"), 'rb') as f:
                    self.wfile.write(f.read())
            except FileNotFoundError:
                self.wfile.write(b'{"error": "File not found yet"}')
        else:
            self.send_error(404, "File not found")


def start_server():
    server = HTTPServer(('0.0.0.0', 8000), SingleFileHandler)
    logging.info("HTTP server started on port 8000")
    server.serve_forever()