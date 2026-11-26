# Isolated Pakistan Sign Language Word Recognition

Individual HCI Project 10 report, November 26, 2026.

## Purpose and scope

The prototype explores one low-stakes communication task: a PSL signer chooses to present a word to a hearing partner and checks it before sharing. It has an audited 40-word vocabulary and offers camera capture, text, uncertainty, retry, correction, optional speech and explicit camera stop. Continuous signing, grammar and real clinical or banking exchanges are outside scope.

Local evidence from Jamil et al. and Hameed and Sulman motivates simpler recovery controls and a narrow approach to recognizing words. Work by Desai et al. and Kudrinko et al. adds international perspective on Deaf involvement and evaluation priorities. None of these sources verifies this project’s personas or acceptance. Use the source-to-claim table for findings, exact publication details and limits.

## Data and method

Audited both publisher archives at a pinned revision. The second reproduces every usable sequence from the first and adds 2,620 distinct fingerprints. I trained against the first archive, which is directly supported by the published collector and extractor. Its sequence describes 60 ordered frames, each with 21 normalized three-coordinate landmarks per hand. The audit excluded incomplete clips and clips with fewer than 30 frames showing either hand. The camera pipeline uses the publisher’s Holistic version and left/right convention. Body and face are absent from the model features and body-based recognition remains a requirement gap.

I chose 40 classes by usable support in desktop and mobile sources. I reserved the mobile source for testing, used a seeded within-label desktop split for training and validation, and kept exact fingerprints disjoint. There are no documented signer, session or original-video IDs. This is a camera-source holdout. It does not estimate performance on unfamiliar signers independently.

The baseline standardizes features using the training set, then uses nearest-neighbor classification. It retains hand shape, wrist position and motion summaries. One pooled phase performed best on desktop validation. A 12-phase temporal candidate was evaluated on validation and was not selected. There was no augmentation. I chose the uncertainty threshold on the desktop validation set only and evaluated the frozen model on the held-out source.

## Measured results

| Measure | Result |
|---|---:|
| Train / validation / held-out test | 1,599 / 400 / 798 |
| Validation top-1 | 399/400 (99.75%) |
| Held-out test top-1 | 621/798 (77.82%) |
| Test predictions above the uncertainty rule | 701/798 (87.84%) |
| Correct among those predictions | 559/701 (79.74%) |
| Classifier latency on this machine | 0.94 ms median, 1.38 ms p95 |

Classifier latency covers feature construction and a prediction, excluding capture and MediaPipe extraction. The 22-point gap between desktop validation and the mobile test is important. The highest classes can mask errors such as mobile phone (0/20), toothpaste (1/20) and goodbye (3/20). Results are limited to this archive and split. Correcting or rejecting weak output remains important, and a seemingly confident output can be wrong. The selected 1-neighbor baseline uses distance for uncertainty. It cannot reliably detect arbitrary unsupported signs. The interface holds a single result until the user acts, preventing rapid flicker.

## Design and evaluation

User control is central to the interaction. Scope is visible before permission. Capture is explicit and cancellable. Hand-tracking errors, uncertain suggestions and unavailable recognition have distinct recovery messages. Speech requires confirmed text and an explicit action. Corrections update the displayed text only, and camera frames are processed locally without being recorded. Plain language, visible focus, responsive layout and status messages implement the accessibility approach. These decisions draw on R1 and R3 and remain provisional until reviewed by representative users.

Developer checks passed on Edge for the clickable design, keyboard and focus, uncertainty, correction, undo, retry and cancel. In the working app, the prepared camera-off replay predicted the expected word from a held-out sequence. A separate synthetic blank-video request ran through actual MediaPipe and correctly returned no hands. Neither check substitutes for an actual person signing into the camera. A signed camera demonstration, representative participant evaluation, low-fidelity user review and participant retest are pending. No SUS score, observed interview finding or video is presented.

## Appendices and references

- [A. Source-to-claim table and publications](../research/evidence.md)
- [B. Provisional empathy maps, personas, as-is journey and task analysis](../research/as-is.md)
- [C. Requirements traceability, prioritization and to-be task model](../requirements/specification.md)
- [D. User flows, state transition network and to-be journey](../design/interaction.md)
- [E. Low-fidelity wireframes](../design/wireframes.md), [architecture](../design/architecture.md) and [local high-fidelity prototype](http://localhost:8765/?prototype=1)
- [F. Dataset attribution, archive audit and extractor references](../data/feasibility.md), [class mapping](../data/selected-classes.csv)
- [G. Model results](../evaluation/model-results.json), [per-class results](../evaluation/per-class.csv), [confusion matrix](../evaluation/confusion-matrix.csv). The matrix uses the header order for both true rows and predicted columns.
- [H. Usability test plan](../evaluation/test-plan.md), [technical tests](../evaluation/technical-checks.md), [participant gap and absence of primary data](../research/participation-gaps.md)
- [I. Original project prompt](prompts/project-brief.txt), [tool and experiment record](commands.md)
- [J. User manual](user-manual.md) and [demo recording plan](../demo/recording-plan.md)

The design draws on R1’s recovery and consistency findings, the teacher’s state-based design sequence, the publisher’s [SignSpeak pipeline](https://github.com/MohibUllahKhanSherwani/SignSpeak_FYP), and [WCAG 2.2](https://www.w3.org/TR/WCAG22/). The local layouts and controls are original. The author used the supplied project brief with Codex. The running prototype and model do not call a language model.
