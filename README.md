# Isolated PSL Sign Recognition

Individual HCI Project 10. Submission is due November 30, 2026. Presentations start December 1, 2026.

This local prototype handles one isolated Pakistan Sign Language sign from a verified 40-word vocabulary. It displays a suggested word with uncertainty and lets the signer accept, correct, retry, undo or optionally speak confirmed text. Continuous signing and general PSL coverage are outside scope.

## Run on this computer

In PowerShell, open this folder and run:

```powershell
.\.venv\Scripts\python.exe -m app.server
```

Open [the application](http://localhost:8765/) in Edge or Chrome. A trained local model is already present on this computer. Stop the terminal server with Ctrl+C if you launched it from the terminal. The [clickable HCI preview](http://localhost:8765/?prototype=1) clearly marks simulated outcomes. **Replay dataset sample** uses original held-out landmark input without enabling the camera.

## Rebuild on another computer

Use Windows x64, Python 3.11 and a modern browser. A camera is only needed for live capture. Approximately 435 MB are required for the source archives, in addition to Python dependencies and runtime. The original MediaPipe Holistic version is pinned.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.lock
.\.venv\Scripts\python.exe data/scripts/download.py
.\.venv\Scripts\python.exe data/scripts/audit.py
$env:OPENBLAS_NUM_THREADS = '2'
.\.venv\Scripts\python.exe -m model.train
.\.venv\Scripts\python.exe -m app.server
```

The download script uses the exact publisher revision and checks SHA-256 before using an archive. Model training writes weights, class indices, preprocessing configuration, split, evaluation and a held-out replay sample. Archives and model artifacts stay local. The application binds to loopback and does not store camera frames or edits. It needs no API key.

## Reproduce technical checks

With the server running:

```powershell
.\.venv\Scripts\python.exe evaluation/check_capture.py
npm.cmd install --prefix .tools/browser playwright-core@1.65.1
node evaluation/browser-check.cjs
```

The browser check uses the installed Edge executable listed in its script. Confirm its local path if Edge is installed elsewhere. Testing details, including recorded versions, appear in [technical checks](evaluation/technical-checks.md).

## Evidence and hand-in

- [Teacher checklist](requirements/teacher-checklist.md), [requirements and use cases](requirements/specification.md)
- [Dataset audit](data/feasibility.md), [40 verified labels](data/selected-classes.csv), [model results](evaluation/model-results.md)
- [Source-to-claim table](research/evidence.md), [participant gaps](research/participation-gaps.md)
- [Flows and STN](design/interaction.md), [wireframes](design/wireframes.md), [architecture](design/architecture.md)
- [Final report](report/final-report.md), [user manual](report/user-manual.md), [demo recording plan](demo/recording-plan.md)
- [Presentation](presentation/PSL%20HCI%20Project%2010.pptx), [existing Jira evidence map](report/jira-evidence.md)
