#!/usr/bin/env python3
"""
Simple HTTP server for frontend development
Serves the frontend on http://localhost:3000
"""

import http.server
import socketserver
import os
import sys

PORT = 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))


class MyHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Custom handler to set proper MIME types and serve from current directory"""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        # Set CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')

        # Set proper MIME types for JavaScript modules
        if self.path.endswith('.js'):
            self.send_header('Content-Type', 'application/javascript')

        super().end_headers()

    def log_message(self, format, *args):
        """Custom log format with colors"""
        msg = format % args
        sys.stdout.write(f"\033[36m[{self.log_date_time_string()}]\033[0m {msg}\n")


def main():
    """Start the development server"""
    os.chdir(DIRECTORY)

    with socketserver.TCPServer(("", PORT), MyHTTPRequestHandler) as httpd:
        print("\n" + "=" * 60)
        print(f"\033[92m✓ Frontend server started\033[0m")
        print("=" * 60)
        print(f"\n  \033[1mLocal:\033[0m            http://localhost:{PORT}")
        print(f"  \033[1mNetwork:\033[0m          http://127.0.0.1:{PORT}")
        print(f"\n  \033[90mServing from:\033[0m     {DIRECTORY}")
        print("\n" + "=" * 60)
        print(f"\n\033[93m⚠  Make sure the API server is running on http://localhost:8000\033[0m")
        print("\n\033[90mPress Ctrl+C to stop\033[0m\n")

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n\033[91m✗ Server stopped\033[0m\n")
            sys.exit(0)


if __name__ == "__main__":
    main()
