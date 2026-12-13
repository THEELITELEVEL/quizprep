"""Local HTTP server and progress persistence API for Telecom Quiz Master."""

import argparse
import json
import os
import threading
import webbrowser
from http import HTTPStatus
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent
WEB_DIR = ROOT_DIR / "web"
DATA_DIR = ROOT_DIR / "data"
PROGRESS_FILE = DATA_DIR / "user_progress.json"
PROGRESS_LOCK = threading.Lock()


def default_progress() -> dict:
    """Return initial empty progress state."""
    return {
        "srs": {},
        "quiz_history": [],
        "masked_domains": {},
        "streak": {"count": 0, "last_date": None},
        "total_xp": 0,
    }


def load_progress() -> dict:
    """Read persisted progress JSON from disk safely."""
    with PROGRESS_LOCK:
        if not PROGRESS_FILE.exists():
            return default_progress()
        try:
            data = json.loads(PROGRESS_FILE.read_text(encoding="utf-8"))
            base = default_progress()
            base.update({k: v for k, v in data.items() if k in base})
            return base
        except (OSError, json.JSONDecodeError):
            return default_progress()


def save_progress(payload: dict) -> dict:
    """Atomically persist progress JSON to disk."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    clean = default_progress()
    for key in clean:
        if key in payload:
            clean[key] = payload[key]
    tmp_path = PROGRESS_FILE.with_suffix(".tmp")
    with PROGRESS_LOCK:
        tmp_path.write_text(json.dumps(clean, ensure_ascii=False, indent=2), encoding="utf-8")
        os.replace(tmp_path, PROGRESS_FILE)
    return clean


class QuizRequestHandler(SimpleHTTPRequestHandler):
    """Serve static web assets and JSON progress API."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(WEB_DIR), **kwargs)

    def log_message(self, format: str, *args) -> None:
        """Suppress noisy per-asset access logs unless debugging."""
        return

    def _send_json(self, status: int, body: dict) -> None:
        raw = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:
        if self.path == "/api/health":
            self._send_json(HTTPStatus.OK, {"status": "ok"})
            return
        if self.path == "/api/progress":
            self._send_json(HTTPStatus.OK, load_progress())
            return
        super().do_GET()

    def do_POST(self) -> None:
        if self.path == "/api/progress":
            try:
                length = int(self.headers.get("Content-Length", "0"))
                raw = self.rfile.read(length)
                payload = json.loads(raw.decode("utf-8"))
                if not isinstance(payload, dict):
                    raise ValueError("Payload must be a JSON object")
                saved = save_progress(payload)
                self._send_json(HTTPStatus.OK, {"ok": True, "progress": saved})
            except Exception as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"ok": False, "error": str(exc)})
            return
        if self.path == "/api/progress/reset":
            saved = save_progress(default_progress())
            self._send_json(HTTPStatus.OK, {"ok": True, "progress": saved})
            return
        self._send_json(HTTPStatus.NOT_FOUND, {"error": "Endpoint not found"})


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Telecom Quiz Master local server.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind host (default: 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765, help="Port to listen on (default: 8765)")
    parser.add_argument("--no-browser", action="store_true", help="Do not auto-open browser")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), QuizRequestHandler)
    url = f"http://{args.host}:{args.port}/"
    print(f"Telecom Quiz Master running at {url}")
    print(f"Progress file: {PROGRESS_FILE}")
    print("Press Ctrl+C to stop.")

    if not args.no_browser:
        threading.Timer(0.6, lambda: webbrowser.open(url)).start()

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
