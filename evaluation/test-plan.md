# Evaluation plan and participant materials

## Model evaluation

Use the deterministic split in `model/train.py`. Choose the temporal features, number of neighbors and uncertainty threshold with desktop validation only. Hold out the mobile source until settings are frozen. Compare pooled and temporal features on validation. Record top-1 accuracy, per-class results, confusion matrix, fraction of predictions considered certain, accuracy among that fraction, and local model latency. The source folders permit a camera-source holdout. No signer-independent claim is supported. Keep any sample replay distinct from camera evaluation.

## Participant usability protocol

Recruit 10–15 representative participants if possible. Seek Deaf PSL signers and hearing communication partners. Record sample size, self-described hearing and signing roles, device and recruitment criteria, and report groups separately. No participant sessions occurred in the initial build. Request voluntary informed consent, avoid recording personal or camera data by default and offer accessible instructions. Participants may pause, skip, or withdraw. Do not require live signing by someone who does not know PSL. Keep participant identifiers and notes out of source control.

| Task | Scenario | Observed success criterion |
|---|---|---|
| T1 | Simulated clinic reception, supported greeting | Understand the scope, enable camera or explicitly choose replay, retry an uncertain result and stop without sharing information |
| T2 | Simulated bank counter, ATM word | Correct a mistaken suggestion, confirm the edit and show it to a partner |
| T3 | Student and hearing teacher, supported word card | Confirm one word. Partner can read the output without speech |
| T4 | Visitor asks for directions, unsupported detail | Identify the vocabulary limit and choose another method without repeating the same unsupported capture |
| T5 | Practice with a supported label | Respond to a weak score, retry or correct, then undo or continue |
| T6 | Optional output | Ask the user to find speech and choose whether to use it. Text remains available |

Use participant IDs (P01 onward). Observation columns are participant ID, role and signing experience, device, task ID, success (independent / assisted / failed), time in seconds, count and type of errors, help given, and notes. Define time from the task prompt to success, abandonment or fixed two-minute cutoff. Do not count an intentional retry as an error unless the task rubric defines it as one. Model failures and navigation problems should be recorded separately.

### SUS form and interview

After all tasks, administer the original ten items in numerical order, with responses 1 strongly disagree through 5 strongly agree. Use the standard wording and recording format from [Brooke's SUS questionnaire](https://hell.meiert.org/core/pdf/sus.pdf). Keep raw responses as one row per participant with columns Q1 through Q10. If assistance or a signed rendering is used, log it so the interpretation limits can be reported.

Score odd items as response minus 1 and even items as 5 minus response. Sum and multiply by 2.5. Report valid sample size and descriptive results. Do not compute scores for absent sessions or imply that a transformed score is a percent success rate.

Open question: “What would you change first to make it easier to check or correct the word, and why?”

### Improvements

Summarize the most severe genuine issues and map them to the STN. Record fix, commit, date and actual retest results. Technical fixes can be retested by the developer. A follow-up participant session produces different evidence and remains pending until conducted.
