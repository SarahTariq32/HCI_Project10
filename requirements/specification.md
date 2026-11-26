# Requirements and traceability

Purpose is isolated PSL word recognition in a local prototype. Use only the audited vocabulary. Acceptance tests may be developer tests until actual participant sessions exist.

| ID and priority | User story or system requirement | Trace | Acceptance criterion |
|---|---|---|---|
| F1 Must | As a signer, I can see the vocabulary and turn my camera on and off. | Guide Project 10, R2, to-be 1/6 | Scope appears before permission. Allow, deny or unavailable each produces clear feedback. Stopping or leaving ends tracks. |
| F2 Must | As a signer, I can frame both hands and capture one sign. | Guide, R2, to-be 2 | Preview and capture state are legible, cancellable, show progress, and collect the documented sequence contract. |
| F3 Must | As a partner, I can read a predicted word with a clear uncertainty indication. | Guide, R1/R4, to-be 3 | One completed request yields one stable label or actionable error. Weak predictions prompt retry/correction. Scores are not promises. Missing landmarks, timeouts and unavailable models show their own status. |
| F4 Must | As a signer, I can accept, correct, retry or undo the accepted word. | Guide, R1/R3, to-be 4 | Nothing is accepted until deliberate action. Correction requires explicit confirmation. Retry clears the old suggestion. Undo clears presented output without changing the model. |
| F5 Should | As a signer, I can choose to read an accepted or corrected word aloud. | Guide optional audio, R3, to-be 5 | Audio is explicit and optional. Text remains visible when unavailable or switched off. |
| N1 Must | Use accessible elements, WCAG 2.2 checks and lay out the interface on narrow screens. | Guide, R1 | Keyboard order, focus, labels, text zoom, color contrast, error and status semantics checked. Record the tested browser and observed limitations. |
| N2 Must | Keep camera frames local and transient, with no raw recording or silent feedback training. | User scope, R3, to-be 6 | The server binds to loopback, reads frames in memory, does not save frames or changes, and stops when asked. |
| N3 Must | Measure performance and preserve reproducibility. | Guide, selection assumptions | Pin runtime; store hashes, split and model mapping; report actual local inference latency and separately measure live capture when possible. |
| N4 Should | Support labelled dataset replay for demonstrations without a camera. | User scope, evaluation gap | Replay visibly identifies its source and cannot be confused with a camera run. |

## To-be hierarchical task model

0. Present a confirmed word. Perform 1 to 4, optionally 5, then 6. At 3, retry 2 or correct in 4. Stop at any stage. If a real exchange cannot be supported, switch to the participants’ agreed communication method.
1. Read the scope and choose camera permission.
2. Frame the sign and capture one short sequence.
3. Read prediction or actionable uncertainty/error.
4. Accept or edit, and undo if the word was shared by mistake.
5. Optionally press Speak.
6. Stop camera or leave.

## Course scenarios

Every scenario below is a planned **simulation**. Give participants an audited one-word card relevant to the scenario when one exists. Otherwise test an explicit unsupported case and a safe exit. Do not use the prototype for real medical, banking or sensitive transactions.

| Scenario | Story and test action |
|---|---|
| Clinic reception | As a visitor, I can attempt one simple greeting and recover from uncertain output. Check retry and check that no personal health information is captured. |
| Bank counter | As a customer, I can correct a simulated word before a partner reads it. Check correction confirmation and scope. |
| Student and teacher | As a student, I can present one confirmed word to a partner. Check keyboard and focus behavior. |
| Directions | As a visitor, I can recognise the scope limit and choose another method when a detail cannot be expressed. Check exit and stop. |
| Practice | As a learner, I can attempt a vocabulary item and deliberately retry or correct. Check visible uncertainty feedback and repeated capture. |
