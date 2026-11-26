# Technical verification

Developer tests on Edge 158.0.4370.33, Node 22.17.1, Windows 11, localhost port 8765. These were programmatic checks and sample replay. There were zero usability participants.

| Check | Evidence and actual outcome |
|---|---|
| Load app and class mapping | State endpoint returned exactly 40 words and a ready model. |
| Held-out replay | The browser showed expected and predicted `absolutely`, with camera off and replay explicitly labelled. |
| MediaPipe path | 60 synthetic blank frames returned an explicit no-hands message. Backend check took 6.53 s. This is not live capture latency. |
| Browser camera mechanics | An emulated Edge video device enabled and previewed. Capture called the real MediaPipe endpoint and returned no hands. Stop removed and released the stream. No physical camera or person was recorded. |
| Incomplete request | Empty frame list received a clear 60-frame message. The partial-landmark recovery screen was also checked in the simulated preview. |
| Permissions and device errors | Denial and unavailable camera passed in simulated states. OS-level physical camera permissions are pending. |
| Inference errors | Simulated timeout and model-unavailable screens were usable. Python validates missing model files and incomplete or unusable requests. |
| Uncertainty | Simulated low score showed retry and correction and disabled uncorrected acceptance. Single capture held one result. The actual one-neighbor model uses distance uncertainty. |
| Correction and navigation | Keyboard start/focus, retry, cancel, typed correction, confirmation and undo passed. |
| Optional speech | Browser interfaces were stubbed to confirm explicit Speak and Stop behavior, and no audio before confirmation. Actual voice output on the user’s device remains unchecked. |
| Text and focus | 375 px layout and 200% text resize passed without horizontal overflow after adjusting flexible columns and the simulation selector. Tested visible focus styling via keyboard. |
| Color checks | Computed CSS ratios: main text / white 15.20:1, primary white label / green 6.92:1, error text / white 7.75:1 and blue focus / white 7.70:1. These are targeted checks, not full WCAG conformance. |

Applicable WCAG 2.2 checks include 1.4.3 contrast, 1.4.4 resize text, 1.4.10 reflow, 2.1.1 keyboard, 2.4.7 focus visible, 3.3.1 error identification, 4.1.2 name/role/value and 4.1.3 status messages. See the [W3C recommendation](https://www.w3.org/TR/WCAG22/). Screen-reader trials and a complete audit remain pending.

Developer improvements retested were the small-screen overflow fix and explicit Stop speech handling. Participant finds and retests remain pending. Reproduce with the two scripts in this folder.
