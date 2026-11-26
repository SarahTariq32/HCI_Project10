# Measured model results

Run November 26, 2026 on Windows 11, AMD Ryzen 3 5300U, CPython 3.11.18 and NumPy 1.26.4. See the [runtime record](../report/commands.md) and [numeric output](model-results.json).

| Evaluation | Result |
|---|---:|
| Selected vocabulary | 40 isolated PSL words |
| Desktop train / validation | 1,599 / 400 |
| Held-out mobile source | 798 |
| Desktop validation top-1 | 399/400 (99.75%) |
| Held-out mobile top-1 | 621/798 (77.82%) |
| Held-out samples passing the certainty rule | 701/798 (87.84%) |
| Correct among those passing the certainty rule | 559/701 (79.74%) |
| Classifier+feature computation, excluding capture and MediaPipe | 0.94 ms p50 and 1.38 ms p95 |

The evaluation compared one pooled phase with twelve temporal phases and k values 1, 3, 5 and 7 on desktop validation. The frozen result uses one pooled phase and one neighbor. The validation set selected the distance scale and cutoff. There was no augmentation or test data during parameter selection. The test is a camera-source holdout without explicit signer metadata. Scores are distance-based and not probabilities of correct recognition.

[Per-class results](per-class.csv) include mobile phone 0/20, toothpaste 1/20, goodbye 3/20, generator 5/20 and garden 5/20. The [confusion matrix](confusion-matrix.csv) uses the header order for true rows and predicted columns. Failure attribution beyond these observations needs examples with signer and environment metadata. High validation accuracy does not imply deployment readiness, and these results do not measure continuous signing or live signer performance.
