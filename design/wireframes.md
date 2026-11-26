# Low fidelity wireframes

Follow the user flow and STN in [interaction design](interaction.md). Brackets identify controls, and the middle column shows content order. On a narrow screen the camera panel appears first and result panel follows. Status is visible in text and announced.

| STN state | Sketch in reading order | Focus or affordance |
|---|---|---|
| S0 | Scope + vocabulary disclosure / Camera off / [Enable camera] / [Replay sample] | Enable camera is the main action |
| S1 | Scope / Requesting camera permission / [Stop] | Preserve focus and announce status |
| S2 | Camera preview / Keep needed hands in frame / [Capture sign] [Stop] | Capture is the main action |
| S3 | Camera preview / Capturing progress / [Cancel] [Stop] | Cancel stays visible |
| S4 | Camera preview or replay label / Checking sign / [Cancel] [Stop] | One status message |
| S5 | Word / Model score with qualification / [Accept] [Correct] [Retry] | Shift focus to result heading on completion |
| S6 | Word suggestion / Labelled correction field / [Save correction] [Cancel] | Focus the field, then restore result focus on cancel |
| S7 | Confirmed word / [Speak] [Undo] [Next sign] | Voice output is a secondary action |
| S8 | Cause-specific feedback / [Retry or Enable camera] [Stop if active] | Announce message and keep a recovery action accessible |

User review of these wireframes remains pending. The high-fidelity prototype uses the same keyboard-operable controls with clearly marked simulated states.
