# Interaction design

## User flow

Open → read the single-word scope and vocabulary → choose Enable camera → allow permission → frame the needed hand or hands → capture one sign → read the result → accept, correct, or retry → optionally speak confirmed text → stop camera.

If permission is denied or a camera is unavailable, show an actionable message and leave retry available. If capture lacks frames or hand data, give a framing action. If the score is low or two candidate scores are close, keep the suggestion stable and ask for retry or correction. If inference times out or the model is unavailable, explain how to return to capture. Exit from any camera state stops the stream and cancels any pending screen update.

## State transition network

| State | Event | Visible or assistive feedback | Next state |
|---|---|---|---|
| S0 Scope and camera off | Enable camera | Explain request, wait for browser decision | S1 |
| S1 Permission pending | Allow | Preview and framing instruction | S2 |
| S1 Permission pending | Denied / absent / insecure context | State cause and recovery in text | S8 |
| S2 Preview | Capture | Progress and cancel controls | S3 |
| S3 Capture | Whole sequence obtained | Recognizing status | S4 |
| S3 Capture | Not enough frames / no usable stream | Retry with lighting/framing/device guidance | S8 |
| S3/S4 | Cancel | Clear pending result, return focus to Capture | S2 |
| S4 Inference | Single prediction | Word and model-score qualification | S5 |
| S4 Inference | Low score or close scores | “Not sure” and retry or correct actions | S5 |
| S4 Inference | Missing hands, unusable frames, service unavailable, timeout | Action-specific message | S8 |
| S5 Result | Accept available word | Confirmed text and optional Speak | S7 |
| S5 Result | Correct | Labelled field and Save correction / Cancel | S6 |
| S5/S8 | Retry if camera remains active | Clear old suggestion and show preview | S2 |
| S6 Correction | Confirm a nonempty word / Cancel | Show confirmed edit / restore previous result | S7 / S5 |
| S7 Confirmed | Speak | Speech if browser supports it. Text stays available | S7 |
| S7 Confirmed | Undo | Remove confirmed output and return to the previous suggestion | S5 |
| S7 Confirmed | Next sign | Clear the old result | S2 |
| Any camera state | Stop, leave, track ended | Release tracks and abort pending work | S0 or S8 |
| S0 Scope | Choose sample replay if enabled | Clearly label held-out recorded landmarks | S4, then S5 |

## Provisional to-be journey

1. Read scope and sample vocabulary. Choice remains with the signer.
2. Enable camera and frame both hands when the sign requires them. Visible feedback indicates readiness.
3. Complete one capture. Progress and cancel reduce uncertainty during the wait.
4. See one suggestion and decide whether to use it. Retry and correction are visible beside the word.
5. Show confirmed text, optionally speak it, then stop or continue with another isolated sign.

The preferred wording, desired pacing and perceived usefulness require participant feedback. This flow comes from the to-be task model and the provisional personas, not prototype reviews.
