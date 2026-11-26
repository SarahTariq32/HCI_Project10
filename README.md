# Isolated PSL Sign Recognition

Individual HCI Project 10. Submission is due November 30, 2026. Presentations start December 1, 2026.

The target is a local prototype for recognizing one isolated Pakistan Sign Language (PSL) word at a time from a verified 30–50 word vocabulary. Intended controls cover camera start and stop, capture, text, uncertainty, accept, retry and correction. Speech is optional. Continuous signing, sentence translation and general PSL coverage are outside the prototype scope.

## Project evidence

- [Teacher requirements checklist](requirements/teacher-checklist.md)
- [Participant requirements gap](research/participation-gaps.md)
- Dataset, model and interface readiness are tracked in the checklist. Mark a Jira item ready only when its linked evidence exists.

## Setup for the initial audit

Use the Windows terminal and run commands from this folder. The initial archive check uses Python 3 and does not require a camera. Keep source archives under `data/raw/`. Use the publisher’s [pinned dataset tree](https://huggingface.co/datasets/mohibkhansherwani/DynamicWordLevelPakistanSignLanguageDataset/tree/1ba8b9fc58ad01431e50031fe3fe31e4d01f689d), which identifies the source files. Training, evaluation and camera launch instructions will be recorded after the dataset gate.
