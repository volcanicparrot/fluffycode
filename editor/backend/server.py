"""Loopback HTTP shell for local development. Do not expose the Docker socket to a web app."""

import argparse
import hmac
import json
import mimetypes
import re
import secrets
import threading
import time
import uuid
from dataclasses import asdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import unquote, urlsplit

from .contracts import MAX_REQUEST_BYTES, Submission, result
from .runner import docker_images, execute
from .runtimes import RUNTIMES


ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT.parent / "curriculum" / "data" / "catalog.json"


class EditorServer(ThreadingHTTPServer):
    daemon_threads = True

    def __init__(self, port):
        catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
        self.language_ids = {course["id"] for course in catalog["courses"]}
        if self.language_ids != set(RUNTIMES):
            raise ValueError("Editor runtime registry must match the curriculum catalog.")
        self.token = secrets.token_urlsafe(32)
        self.jobs = {}
        self.jobs_lock = threading.Lock()
        self.capacity = threading.BoundedSemaphore(2)
        self.http_slots = threading.BoundedSemaphore(16)
        super().__init__(("127.0.0.1", port), Handler)
        actual_port = self.server_address[1]
        self.hosts = {f"127.0.0.1:{actual_port}", f"localhost:{actual_port}"}
        self.origins = {f"http://{host}:{value}" for host in ("127.0.0.1", "localhost") for value in (actual_port, 5173, 4173)}

    def process_request(self, request, client_address):
        if not self.http_slots.acquire(blocking=False):
            self.shutdown_request(request)
            return
        try:
            super().process_request(request, client_address)
        except BaseException:
            self.http_slots.release()
            raise

    def process_request_thread(self, request, address):
        try:
            super().process_request_thread(request, address)
        finally:
            self.http_slots.release()

    def work(self, job_id, submission):
        try:
            with self.jobs_lock:
                job = self.jobs[job_id]
            try:
                outcome = execute(submission, job["cancel"], "fluffycode-editor-" + job_id)
            except Exception:
                outcome = result("unavailable", "The compiler service encountered an internal provider error. Check its local configuration.")
            if job["cancel"].is_set():
                outcome = result("cancelled", "Execution stopped.", phases=outcome["phases"], duration_ms=outcome["durationMs"])
            with self.jobs_lock:
                job["result"] = outcome
                job["finished"] = time.monotonic()
        finally:
            self.capacity.release()


class Handler(BaseHTTPRequestHandler):
    server_version = "FluffyCodeEditor/0.1"

    def setup(self):
        self.request.settimeout(6)
        super().setup()

    def log_message(self, *_):
        pass

    def send(self, status, body, content_type="application/json; charset=utf-8"):
        data = json.dumps(body, ensure_ascii=True, allow_nan=False).encode("utf-8") if not isinstance(body, bytes) else body
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        if content_type.startswith("text/html"):
            self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval' blob:; style-src 'self' 'unsafe-inline'; worker-src 'self' blob:; frame-src 'self' blob:; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'; form-action 'none'")
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def guard(self, authenticate=True):
        if self.headers.get("Host") not in self.server.hosts:
            self.send(403, {"error": "This service accepts loopback hosts only."})
            return False
        origin = self.headers.get("Origin")
        if origin and origin not in self.server.origins:
            self.send(403, {"error": "This request origin is not allowed."})
            return False
        if self.headers.get("Sec-Fetch-Site") == "cross-site":
            self.send(403, {"error": "Cross-site requests are not allowed."})
            return False
        expected = "Bearer " + self.server.token
        if authenticate and not hmac.compare_digest(self.headers.get("Authorization", "").encode("utf-8"), expected.encode("utf-8")):
            self.send(401, {"error": "Reconnect the compiler service to refresh its session."})
            return False
        return True

    def do_GET(self):
        if not self.guard(authenticate=self.path.startswith("/api/") and self.path != "/api/session"):
            return
        if self.path == "/api/session":
            self.send(200, {"token": self.server.token})
        elif self.path == "/api/capabilities":
            docker, installed = docker_images()
            self.send(200, {"docker": docker, "runtimes": [
                {"id": key, **{k: v for k, v in asdict(value).items() if k != "memory"}, "installed": value.image in installed}
                for key, value in RUNTIMES.items()]})
        elif re.fullmatch(r"/api/jobs/[a-f0-9]{32}", self.path):
            with self.server.jobs_lock:
                job = self.server.jobs.get(self.path.rsplit("/", 1)[1])
                payload = {"state": "finished" if job and job["result"] else "running", "result": job["result"]} if job else None
            self.send(200, payload) if payload else self.send(404, {"error": "This run expired or does not exist."})
        elif self.path.startswith("/api/"):
            self.send(404, {"error": "Unknown API route."})
        else:
            self.serve_static()

    def serve_static(self):
        base = ROOT / "dist"
        path = unquote(urlsplit(self.path).path)
        target = (base / ("index.html" if path == "/" else path.lstrip("/"))).resolve()
        if not target.is_relative_to(base.resolve()) or not target.is_file():
            self.send(404, {"error": "Build the frontend with npm run build in editor/, or start npm run dev."})
            return
        mime = mimetypes.guess_type(target)[0] or "application/octet-stream"
        if target.suffix in (".js", ".mjs"):
            mime = "text/javascript"
        self.send(200, target.read_bytes(), mime)

    def do_POST(self):
        if not self.guard():
            return
        if self.path != "/api/jobs":
            self.send(404, {"error": "Unknown API route."})
            return
        if self.headers.get_content_type() != "application/json":
            self.send(415, {"error": "Use application/json."})
            return
        try:
            if self.headers.get("Transfer-Encoding"):
                raise ValueError("Chunked requests are not supported.")
            length = int(self.headers.get("Content-Length", "0"))
            if not 0 < length <= MAX_REQUEST_BYTES:
                self.send(413, {"error": "The submission request exceeds its size limit."})
                return
            data = self.rfile.read(length)
            if len(data) != length:
                raise ValueError("The request body is incomplete.")
            submission = Submission.parse(json.loads(data), self.server.language_ids)
        except (ValueError, UnicodeError, RecursionError) as error:
            self.send(400, {"error": str(error)[:1000]})
            return
        except TimeoutError:
            self.send(408, {"error": "The request body timed out."})
            return
        if not self.server.capacity.acquire(blocking=False):
            self.send(429, {"error": "Two jobs are already active. Stop one or wait for it to finish."})
            return
        job_id = uuid.uuid4().hex
        with self.server.jobs_lock:
            now = time.monotonic()
            self.server.jobs = {key: job for key, job in self.server.jobs.items() if job["finished"] is None or now - job["finished"] < 120}
            for key in list(self.server.jobs):
                if len(self.server.jobs) < 100:
                    break
                if self.server.jobs[key]["finished"] is not None:
                    del self.server.jobs[key]
            self.server.jobs[job_id] = {"cancel": threading.Event(), "result": None, "finished": None}
        threading.Thread(target=self.server.work, args=(job_id, submission), daemon=True).start()
        self.send(202, {"id": job_id, "fingerprint": submission.fingerprint})

    def do_DELETE(self):
        if not self.guard():
            return
        if not re.fullmatch(r"/api/jobs/[a-f0-9]{32}", self.path):
            self.send(404, {"error": "Unknown run."})
            return
        with self.server.jobs_lock:
            job = self.server.jobs.get(self.path.rsplit("/", 1)[1])
            if job:
                job["cancel"].set()
        self.send(202, {"state": "cancelling"}) if job else self.send(404, {"error": "Unknown run."})


def main():
    parser = argparse.ArgumentParser(description="Start the FluffyCode local editor/compiler service.")
    parser.add_argument("--port", type=int, default=8787)
    args = parser.parse_args()
    server = EditorServer(args.port)
    print(f"FluffyCode editor/compiler: http://127.0.0.1:{server.server_address[1]}")
    print("Loopback development only; no images are downloaded automatically. Ctrl+C stops the service.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        with server.jobs_lock:
            for job in server.jobs.values():
                job["cancel"].set()
        server.server_close()


if __name__ == "__main__":
    main()
