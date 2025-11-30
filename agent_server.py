import os
import http.server
import socketserver

def main():
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("AGENT_PORT", "8000"))

    print(f"Starting simple agent HTTP server on {host}:{port}")

    # Serve the current directory (where .well-known/agent-card.json lives)
    handler = http.server.SimpleHTTPRequestHandler

    with socketserver.TCPServer((host, port), handler) as httpd:
        print("Serving files from current directory")
        httpd.serve_forever()

if __name__ == "__main__":
    main()
