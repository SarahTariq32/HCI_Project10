"""Local HTTP interface for one in-memory capture batch at a time."""
import base64
import binascii
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from threading import Lock

import numpy as np

from model.classifier import Classifier
from model.features import MIN_VISIBLE, vectors, visible_frames

ROOT = Path(__file__).resolve().parent
ARTIFACTS = ROOT.parent / "model" / "artifacts"
PORT = 8765
ORIGINS = {f"http://localhost:{PORT}", f"http://127.0.0.1:{PORT}"}


class InputError(ValueError):
    pass


def read_landmarks(frames):
    import cv2
    import mediapipe as mp

    sequence = []
    with mp.solutions.holistic.Holistic(min_detection_confidence=.4, min_tracking_confidence=.4) as detector:
        for encoded in frames:
            if not isinstance(encoded, str) or len(encoded) > 120_000:
                raise InputError("A captured frame was invalid. Try again.")
            try:
                image = np.frombuffer(base64.b64decode(encoded, validate=True), dtype=np.uint8)
                frame = cv2.imdecode(image, cv2.IMREAD_COLOR)
            except (binascii.Error, cv2.error) as error:
                raise InputError("A captured frame could not be read. Try again.") from error
            if frame is None or frame.shape[0] > 480 or frame.shape[1] > 640:
                raise InputError("A frame was unreadable or too large. Try again.")
            result = detector.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            sequence.append(vectors(result.left_hand_landmarks, result.right_hand_landmarks))
    return np.stack(sequence)


class Connection(BaseHTTPRequestHandler):
    model = None
    capture_lock = Lock()
    assets = {
        "/": ("index.html", "text/html; charset=utf-8"),
        "/app.js": ("app.js", "text/javascript; charset=utf-8"),
        "/styles.css": ("styles.css", "text/css; charset=utf-8"),
    }

    def send_content(self, status, content_type, content):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; media-src 'self' blob:; img-src 'self' data:; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(content)

    def send_json(self, status, data):
        self.send_content(status, "application/json; charset=utf-8", json.dumps(data).encode("utf-8"))

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/api/state":
            self.send_json(200, {"ready": self.model is not None, "words": self.model.labels if self.model else []})
        elif path in self.assets:
            name, content_type = self.assets[path]
            self.send_content(200, content_type, (ROOT / "static" / name).read_bytes())
        else:
            self.send_json(404, {"message": "That page is unavailable."})

    def do_POST(self):
        if self.path not in {"/api/replay", "/api/capture"}:
            return self.send_json(404, {"message": "That action is unavailable."})
        origin = self.headers.get("Origin")
        if origin is not None and origin not in ORIGINS:
            return self.send_json(403, {"message": "Open the application from localhost."})
        if not self.model:
            return self.send_json(503, {"message": "The recognition model is unavailable. Check the launch instructions."})
        if self.path == "/api/replay":
            return self.send_json(200, {**self.model.predict(self.model.replay),
                                       "source": "replay", "expected": self.model.replay_label})
        if not self.capture_lock.acquire(blocking=False):
            return self.send_json(429, {"message": "A sign is already being checked. Try again in a moment."})

        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size < 8_000_000 or self.headers.get_content_type() != "application/json":
                raise InputError("The capture was incomplete or too large. Please retry.")
            body = json.loads(self.rfile.read(size))
            frames = body.get("frames") if isinstance(body, dict) else None
            if not isinstance(frames, list) or len(frames) != 60:
                raise InputError("Capture all 60 frames before recognizing a sign.")
            sequence = read_landmarks(frames)
            count = visible_frames(sequence)
            if count == 0:
                raise InputError("No hands were detected. Center your hands and try again.")
            if count < MIN_VISIBLE:
                raise InputError("Only part of the sign was tracked. Keep the signing hands in frame and try again.")
            answer = {**self.model.predict(sequence), "source": "camera"}
        except (InputError, ValueError) as error:
            self.send_json(422, {"message": str(error) if isinstance(error, InputError) else "The capture was unreadable. Please try again."})
        except Exception as error:
            self.log_error("Recognition failed (%s)", type(error).__name__)
            self.send_json(503, {"message": "Recognition is temporarily unavailable. Please try again."})
        else:
            self.send_json(200, answer)
        finally:
            self.capture_lock.release()


def main():
    try:
        Connection.model = Classifier(ARTIFACTS)
    except (OSError, ValueError, KeyError):
        print("Model files are unavailable. Run the training instructions before live use.", flush=True)
    with ThreadingHTTPServer(("127.0.0.1", PORT), Connection) as server:
        print(f"Listening on http://localhost:{PORT}/", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
