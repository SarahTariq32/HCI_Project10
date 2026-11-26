# Dataset feasibility

**Decision: proceed with the first archive for an isolated, hand-only PSL prototype.** The 40 selected labels support a desktop training and validation split with mobile recordings held out. The newer archive is audited separately. It includes all usable sequences from the first and must not be treated as an independent benchmark. The original collector establishes the hand-vector format for the first archive. A complete camera-to-sign demonstration still requires a real signer and this device’s camera.

## Source and integrity

Source is [Dynamic Word Level Pakistan Sign Language Dataset](https://huggingface.co/datasets/mohibkhansherwani/DynamicWordLevelPakistanSignLanguageDataset), DOI [10.57967/hf/8164](https://doi.org/10.57967/hf/8164), attributed to Mohib Ullah Khan Sherwani and the SignSpeak team at COMSATS University Islamabad, Abbottabad Campus. The dataset card labels the release [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Retain source attribution and any accompanying notices if redistributing. The prototype uses published landmarks. We did not collect these samples.

Downloaded November 26, 2026 from [revision 1ba8b9fc58ad01431e50031fe3fe31e4d01f689d](https://huggingface.co/datasets/mohibkhansherwani/DynamicWordLevelPakistanSignLanguageDataset/tree/1ba8b9fc58ad01431e50031fe3fe31e4d01f689d). Both byte sizes and SHA-256 values matched publisher metadata.

| File | Bytes | SHA-256 |
|---|---:|---|
| PakistanSignLanguageDataset.zip | 158784931 | a9e397b6df6875009a4257f62c87f180d8d6d28e94f6c338c364fe94699c274e |
| PakistanSignLanguageDatasetV2.zip | 276450712 | 6eb55f9724e1890d1dc62f6b861d5c1c6979492edd82558831a443f4caad4830 |

## Observed archive contents

| Check | First archive | Second archive |
|---|---:|---:|
| Recorded sequences | 4,399 | 7,097 |
| Source folders and counts | MP_Data 3,155; MP_Data_mobile 1,244 | laptop_data 3,455; mobile_data 2,381; webcam_data 1,261 |
| Numeric frame vectors | 262,955 float64 | 281,916 float64 and 142,860 float32 |
| Non-finite or incorrectly shaped arrays | 0 | 0 |
| Incomplete or extra-frame sequences excluded | 25 | 26 |
| Complete but too few tracked frames excluded | 248 | 325 |
| Usable sequences with all 60 frames and at least 30 tracked | 4,126 | 6,746 |
| Labels with usable sequences | 62 | 72 |

The audit sorted explicit integer frame names and loaded numeric .npy files with NumPy pickles disabled. An all-zero hand block means that hand is absent. Exact sequence hashes use the canonical float64 values and cover both hands across every frame. All 4,126 usable, distinct first-archive sequences reappear in the second. The second contributes 2,620 additional exact fingerprints. Do not combine them without deduplication and source review. See `archive-audit.json` for per-source and per-class counts and missing-hand statistics.

The path identifies a source folder, word label, numeric example index and numeric frame index. The stats files are collection summary metadata, not per-example identities. No explicit signer, session or original-video identifiers were found. Source-group separation is possible, signer-independent separation is unverified. Similar performances and overlapping signers could still cross the split. Camera labels describe collection folders, not necessarily individual physical device IDs.

## Landmark contract

- [Pinned publisher extractor](https://github.com/MohibUllahKhanSherwani/SignSpeak_FYP/blob/a98ba3a69e89cddbca9196131b30d0fee5acfb25/ml-pipeline/ml_pipeline_data_collection/mediapipe_utils.py) converts BGR to RGB for MediaPipe Holistic and stores the 21 left hand landmarks, then the 21 right hand landmarks. Each landmark is normalized image x, normalized image y and MediaPipe z in that order. An undetected hand is represented by 63 zeros. The classifier input has no face, pose or world-coordinate values.
- [Pinned collector](https://github.com/MohibUllahKhanSherwani/SignSpeak_FYP/blob/a98ba3a69e89cddbca9196131b30d0fee5acfb25/ml-pipeline/ml_pipeline_data_collection/collect_data_gui.py) saves the extracted landmarks in capture order with integer filenames and uses 0.4 for detection and tracking. The browser mirrors only its preview. Python sends the unmirrored RGB image to MediaPipe and uses the same two hand blocks. Training and inference share preprocessing after extraction. No raw source videos are present for pixel-for-pixel reproduction, and the original camera timing varies.
- The guide asks for hand and body landmarks. The verified choice supports hand landmarks only. Body-landmark recognition remains unmet and is stated explicitly. Adding pose to only the live extractor would change the input contract.
- Vocabulary is selected by verified data density. Include labels with at least 35 usable desktop and 10 usable mobile examples, rank by total support, take 40, and resolve ties alphabetically. Then generate stable alphabetical class indices. Display spelling can change while source folder labels remain intact. Selected data comprise 1,599 training, 400 validation and 798 test examples. No Deaf community agreement is claimed.
