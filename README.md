# PSL Word Recognition - HCI Project 10

A local semester prototype for 40 isolated PSL words: camera capture, suggested text with uncertainty, confirmation, correction, retry, undo and optional speech. Full conversations are outside scope.

## Start

Double-click `start-prototype.cmd`, keep its terminal open, and visit http://localhost:8765/. Stop with Ctrl+C. Camera permission is needed for live capture. Replay dataset sample runs the real classifier without the camera. The separate design/clickable-prototype.html simulates input and predictions; its alternative-word suggestions are optional design examples.

## Submission folders

- requirements: Word requirements, user stories, priorities, to-be task model and target journey PDF.
- design: user flows, STN, sketches, visual screens, mapping and clickable preview.
- diagrams: system architecture and code/state mapping.
- evaluation: actual model/developer results, task methods, transition coverage and repeatable checks.
- documents: final report, eight-slide presentation, prompts, manual, design rationale with appendices, implementation/evaluation summary and captioned demo.
- user-research: empathy maps, personas, current journey/task analysis and consolidated survey/research evidence.
- prototype: executable app, model, dataset provenance and dependency files.

## Rebuild on another computer

Use Windows x64, Python 3.11 and Edge or Chrome. From the root:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r prototype\requirements.lock
cd prototype
..\.venv\Scripts\python.exe data\scripts\download.py
..\.venv\Scripts\python.exe data\scripts\audit.py
$env:OPENBLAS_NUM_THREADS = '2'
..\.venv\Scripts\python.exe -m model.train
..\.venv\Scripts\python.exe -m app.server
```

Download scripts pin publisher revisions and verify hashes. Raw archives can be downloaded again. Keep prototype/model/artifacts in a runnable hand-in. The server listens on loopback and does not save camera input or corrections. No API key is needed. The direct dependency list and full lock file serve different purposes.

## Developer verification

With the app running, execute these from the root:

```powershell
.\.venv\Scripts\python.exe evaluation\technical\check_capture.py
node evaluation\technical\browser-check.cjs
node evaluation\technical\prototype-check.cjs
node evaluation\technical\design-update-check.cjs
node evaluation\technical\transition-check.cjs
node evaluation\technical\accessibility-check.cjs
```

Browser checks need the Edge path recorded in the scripts and Playwright Core. Install if needed: npm.cmd install --prefix .tools/browser playwright-core@1.65.1. Synthetic camera, simulated errors and stubbed speech are identified in the results.

.venv and .tools/python are required by this computer's current runtime. .tools/browser supports repeatable checks. These and .git are local infrastructure, not report deliverables; omit them from a portable hand-in and rebuild as above.

## Evidence limits

The reviewed survey snapshot had 10 consenting submissions, with different totals for optional questions. No interviews, task observation, wireframe-review sessions or 10-15-user usability study were conducted. Body features, community vocabulary agreement and live-signer reliability remain unverified. See the evaluation report and user-research/evidence-and-context.docx. The completed technical prototype does not establish these missing activities.
