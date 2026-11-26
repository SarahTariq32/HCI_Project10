# User manual

1. Start the app using [the README](../README.md). Open [PSL Word Recognition](http://localhost:8765/).
2. Check **Supported words**. Choose a single PSL sign from the list.
3. Select **Enable camera**, then Allow in your browser. Keep the signing hand or hands in view and select **Capture sign**. Perform the sign once during capture. The mirrored preview is only for framing.
4. Read the suggested word. A low score shows **Not sure**. Choose **Retry** or **Correct**. If the app offers **Accept word**, check the word first. Correction requires explicit confirmation.
5. Read the confirmed text or choose **Speak word** if available. Choose **Stop speech** while speech is active, or **Undo** to withdraw the confirmed word.
6. Select **Stop camera** when finished. Leaving the page also releases the camera stream.

Camera permission denied? Allow camera access for localhost in your browser settings and try again. For no camera or no hands detected, check device availability, framing and lighting. Partial tracking can happen when a hand moves off screen. Close other camera apps if the device is busy.

**Replay dataset sample** lets you exercise prediction and correction with held-out landmark data. The camera stays off. [The clickable design preview](http://localhost:8765/?prototype=1) lets you simulate camera and error states separately.

The score is a model signal, not proof of correctness. Use a mutually agreed alternative for continuous signing or an important exchange.
