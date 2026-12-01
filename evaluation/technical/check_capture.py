"""Exercise the in-memory MediaPipe backend with synthetic blank video."""
import base64
import json
from time import perf_counter
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import cv2
import numpy as np

ROOT = "http://localhost:8765"


def read(request):
    try:
        with urlopen(request, timeout=25) as response:
            return response.status, json.load(response)
    except HTTPError as error:
        return error.code, json.load(error)


def post(suffix, payload):
    return read(Request(ROOT + suffix, method="POST", data=json.dumps(payload).encode(),
                        headers={"Content-Type": "application/json"}))


status, state = read(ROOT + "/api/state")
assert status == 200 and state["ready"] and len(state["words"]) == 40
status, replay = post("/api/replay", {})
assert status == 200 and replay["source"] == "replay" and replay["word"] in state["words"]
status, short = post("/api/capture", {"frames": []})
assert status == 422 and "60" in short["message"]
ready, jpg = cv2.imencode(".jpg", np.zeros((480, 640, 3), dtype=np.uint8))
assert ready
blank = base64.b64encode(jpg).decode("ascii")
start = perf_counter()
status, failure = post("/api/capture", {"frames": [blank] * 60})
assert status == 422 and "No hands" in failure["message"], failure
print("PASS: configured vocabulary, held-out replay, malformed count, MediaPipe and no hands.")
print(f"Blank capture backend duration: {perf_counter() - start:.2f} seconds.")
print("Synthetic frames only. This check does not measure real camera or participant performance.")
