"""Local preview server. Run: python serve.py [--port 8000]."""
import argparse
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent / "dist"
CSP = ("default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self'; "
       "font-src 'self'; connect-src 'none'; object-src 'none'; base-uri 'none'; "
       "form-action 'none'; frame-ancestors 'none'")


class Handler(BaseHTTPRequestHandler):
    server_version = "PortfolioPreview"
    sys_version = ""

    def end_headers(self):
        self.send_header("Content-Security-Policy", CSP)
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()")
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def do_HEAD(self):
        self.respond(send_body=False)

    def do_GET(self):
        self.respond(send_body=True)

    def respond(self, send_body):
        try:
            route = unquote(urlsplit(self.path).path)
            relative = route.lstrip("/") or "index.html"
            parts = relative.replace("\\", "/").split("/")
            if any(part.startswith(".") or part == "_headers" for part in parts):
                self.send_error(404)
                return
            target = (ROOT / relative).resolve()
            if not target.is_file() and not target.suffix:
                html_candidate = (ROOT / f"{relative}.html").resolve()
                if html_candidate.is_relative_to(ROOT.resolve()) and html_candidate.is_file():
                    target = html_candidate
            if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
                self.send_error(404)
                return
            if target.suffix.lower() not in {".html", ".css", ".js", ".svg", ".png", ".webp", ".jpg", ".pdf", ".ico", ".json", ".txt", ".xml"}:
                self.send_error(404)
                return
            body = target.read_bytes()
            mime = {".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml"}.get(target.suffix.lower())
            mime = mime or mimetypes.guess_type(target.name)[0] or "application/octet-stream"
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            if send_body:
                self.wfile.write(body)
        except (ValueError, OSError):
            self.send_error(404)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Portfolio preview: http://127.0.0.1:{args.port}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
