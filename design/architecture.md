# Prototype architecture

```mermaid
flowchart LR
    A[Local browser] -->|one transient frame batch| B[Loopback Python service]
    B --> C[MediaPipe Holistic]
    C --> D[Left and right hand vectors]
    D --> E[Fitted preprocessing and classifier]
    E -->|label and score| A
    F[Pinned publisher archive] --> G[Audit and deterministic split]
    G --> E
    A -->|confirmed text on request| H[Browser speech synthesis]
```

Keep scope and the state machine in a vanilla browser page. A local Python process gives access to the publisher-compatible Holistic runtime and the same NumPy preprocessing used offline. Browser calibration, user accounts, upload storage and network services add no value to this individual prototype. Use loopback only, bounded requests, and in-memory capture and correction. A simulated high-fidelity view serves HCI design review separately from actual inference and held-out replay.
