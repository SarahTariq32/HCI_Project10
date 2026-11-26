'use strict';
const el = id => document.getElementById(id);
const simulated = new URLSearchParams(location.search).has('prototype');
const states = { off: 'off', permission: 'permission', ready: 'ready', capture: 'capture',
  checking: 'checking', result: 'result', correction: 'correction', confirmed: 'confirmed', error: 'error' };
let phase = states.off;
let stream = null;
let operation = null;
let suggestion = null;
let confirmed = '';
let vocabulary = [];
let modelReady = false;
let hasPreview = false;
let utterance = null;
el('prototype').hidden = !simulated;

function state(next, message) {
  phase = next;
  const working = [states.capture, states.checking].includes(phase);
  el('status').textContent = message;
  el('enable').hidden = hasPreview || working || phase === states.permission;
  el('capture').hidden = !hasPreview || ![states.ready, states.error].includes(phase);
  el('cancel').hidden = !working;
  el('stop').hidden = !hasPreview && phase !== states.permission;
  el('replay').hidden = simulated || !modelReady || hasPreview || phase !== states.off;
  el('progress').hidden = phase !== states.capture;
  el('prediction').hidden = ![states.result, states.correction, states.confirmed].includes(phase);
  el('empty').hidden = !el('prediction').hidden || phase === states.error;
  el('result-actions').hidden = phase !== states.result;
  el('correction').hidden = phase !== states.correction;
  el('confirmed-actions').hidden = phase !== states.confirmed;
  el('speak').hidden = simulated || !('speechSynthesis' in window);
}

function stopSpeech() {
  utterance = null;
  window.speechSynthesis?.cancel();
  el('speak').textContent = 'Speak word';
}

function clearOutput() {
  suggestion = null;
  confirmed = '';
  el('error').textContent = '';
  stopSpeech();
}

function problem(message) {
  clearOutput();
  el('error').textContent = message;
  state(states.error, hasPreview ? 'Camera is still on.' : 'Camera is off.');
  el('result-heading').focus();
}

function begin(next, message) {
  operation?.abort();
  operation = new AbortController();
  state(next, message);
  return operation;
}

function screenReady() {
  clearOutput();
  if (hasPreview) {
    state(states.ready, 'Keep the signing hands in view, then capture one sign.');
    el('capture').focus();
  } else {
    state(states.off, 'Camera is off. Enable it when you are ready.');
    el('enable').focus();
  }
}

function stop() {
  operation?.abort();
  operation = null;
  hasPreview = false;
  for (const track of stream?.getTracks() ?? []) track.stop();
  stream = null;
  el('video').srcObject = null;
  el('video').hidden = true;
  el('camera-placeholder').textContent = 'Camera off';
  el('camera-placeholder').hidden = false;
  screenReady();
}

async function enable() {
  clearOutput();
  const active = begin(states.permission, 'Waiting for camera permission…');
  let camera;
  try {
    if (simulated) {
      const outcome = el('scenario').value;
      if (outcome === 'denied') throw new DOMException('', 'NotAllowedError');
      if (outcome === 'missing') throw new DOMException('', 'NotFoundError');
      el('camera-placeholder').textContent = 'Simulated camera preview';
    } else {
      if (!navigator.mediaDevices?.getUserMedia) throw new DOMException('', 'SecurityError');
      camera = await navigator.mediaDevices.getUserMedia({
        video: { width: { ideal: 640 }, height: { ideal: 480 }, frameRate: { ideal: 30 } }, audio: false
      });
      if (active.signal.aborted) {
        camera.getTracks().forEach(track => track.stop());
        return;
      }
      stream = camera;
      el('video').srcObject = stream;
      for (const track of stream.getVideoTracks()) {
        track.addEventListener('ended', () => {
          stop();
          problem('The camera disconnected. Reconnect it and enable the camera again.');
        }, { once: true });
      }
      await el('video').play();
      if (active.signal.aborted) return;
      el('video').hidden = false;
      el('camera-placeholder').hidden = true;
    }
    hasPreview = true;
    screenReady();
  } catch (error) {
    if (active.signal.aborted) return;
    stop();
    const messages = {
      NotAllowedError: 'Camera permission was denied. Allow camera access in your browser and try again.',
      NotFoundError: 'No camera was found. Connect or enable a camera and try again.',
      SecurityError: 'Open this app on localhost or HTTPS to use the camera.',
      NotReadableError: 'The camera is busy or unavailable. Close other camera apps and try again.'
    };
    problem(messages[error.name] ?? 'The camera could not start. Check your browser settings and try again.');
  }
}

function nextFrame(video, signal) {
  return new Promise((resolve, reject) => {
    if (signal.aborted) return reject(signal.reason);
    const request = video.requestVideoFrameCallback?.bind(video);
    const cancel = video.cancelVideoFrameCallback?.bind(video);
    const done = () => { signal.removeEventListener('abort', abort); resolve(); };
    const abort = () => { request ? cancel(id) : clearTimeout(id); reject(signal.reason); };
    const id = request ? request(done) : setTimeout(done, 34);
    signal.addEventListener('abort', abort, { once: true });
  });
}

async function collect(signal) {
  const video = el('video');
  const canvas = document.createElement('canvas');
  if (!video.videoWidth || !video.videoHeight) throw new Error('Wait for the preview, then try again.');
  const scale = Math.min(1, 640 / video.videoWidth, 480 / video.videoHeight);
  canvas.width = Math.floor(video.videoWidth * scale);
  canvas.height = Math.floor(video.videoHeight * scale);
  const context = canvas.getContext('2d');
  const frames = [];
  const limit = AbortSignal.any([signal, AbortSignal.timeout(10000)]);
  let lastFrame = -1;
  while (frames.length < 60) {
    await nextFrame(video, limit);
    if (video.currentTime === lastFrame) continue;
    lastFrame = video.currentTime;
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    frames.push(canvas.toDataURL('image/jpeg', .72).split(',')[1]);
    el('progress').value = frames.length;
  }
  return frames;
}

async function request(url, body, signal) {
  const response = await fetch(url, {
    method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body),
    signal: AbortSignal.any([signal, AbortSignal.timeout(18000)])
  });
  const data = await response.json();
  if (!response.ok) throw new Error(data.message);
  return data;
}

async function capture(replay) {
  clearOutput();
  el('progress').value = 0;
  const active = begin(replay ? states.checking : states.capture, replay ? 'Checking a held-out dataset sample…' : 'Capturing one sign…');
  try {
    let result;
    if (simulated) {
      const outcome = el('scenario').value;
      const failures = {
        hands: 'No hands were detected. Center your hands and try again.',
        partial: 'Only part of the sign was tracked. Keep the signing hands in view.',
        model: 'The recognition model is unavailable. Check the launch instructions.',
        timeout: 'The check took too long. Please retry.'
      };
      await new Promise(resolve => setTimeout(resolve, 350));
      if (active.signal.aborted) return;
      el('progress').value = 60;
      state(states.checking, 'Checking simulated capture…');
      await new Promise(resolve => setTimeout(resolve, 300));
      if (active.signal.aborted) return;
      if (failures[outcome]) throw new Error(failures[outcome]);
      result = { word: vocabulary[0] ?? 'Example word', score: outcome === 'success' ? .76 : .25,
        uncertain: outcome !== 'success', source: 'simulation' };
    } else if (replay) {
      result = await request('/api/replay', {}, active.signal);
    } else {
      const frames = await collect(active.signal);
      state(states.checking, 'Checking the captured sign…');
      result = await request('/api/capture', { frames }, active.signal);
    }
    if (active.signal.aborted) return;
    suggestion = result;
    present();
  } catch (error) {
    if (!active.signal.aborted) {
      const message = error.name === 'TimeoutError' ? 'The check took too long. Keep your hands in view and try again.'
        : error instanceof TypeError ? 'The local recognition service could not be reached.' : error.message;
      problem(message || 'Recognition is temporarily unavailable. Please retry.');
    }
  }
}

function present() {
  el('source').textContent = suggestion.source === 'replay'
    ? 'Held-out dataset replay · Expected word: ' + suggestion.expected
    : suggestion.source === 'simulation' ? 'Simulated result' : 'Camera result';
  el('word').textContent = suggestion.word;
  el('certainty').textContent = (suggestion.uncertain ? 'Not sure. Retry or correct the word. ' : 'Check the word before sharing. ')
    + 'Model score ' + suggestion.score.toFixed(2) + ' out of 1. This score is a guide, not a guarantee.';
  el('accept').disabled = suggestion.uncertain;
  state(states.result, 'Review the suggested word.');
  el('result-heading').focus();
}

function confirm(word, edited) {
  if (!word) return;
  confirmed = word;
  el('word').textContent = confirmed;
  el('certainty').textContent = edited ? 'Correction confirmed.' : 'Word confirmed.';
  state(states.confirmed, 'The confirmed word is ready to share.');
  el('result-heading').focus();
}

el('enable').addEventListener('click', enable);
el('capture').addEventListener('click', () => capture(false));
el('replay').addEventListener('click', () => capture(true));
el('cancel').addEventListener('click', () => { operation?.abort(); screenReady(); });
el('stop').addEventListener('click', stop);
el('retry').addEventListener('click', screenReady);
el('next').addEventListener('click', screenReady);
el('undo').addEventListener('click', () => { confirmed = ''; stopSpeech(); present(); });
el('accept').addEventListener('click', () => confirm(suggestion.word, false));
el('correct').addEventListener('click', () => {
  el('edit').value = suggestion.word;
  state(states.correction, 'Enter the intended word.');
  el('edit').focus();
  el('edit').select();
});
el('undo-edit').addEventListener('click', present);
el('correction').addEventListener('submit', event => {
  event.preventDefault();
  const entered = el('edit').value.trim();
  if (entered) confirm(entered, true);
  else { el('edit').value = ''; el('edit').reportValidity(); }
});
el('speak').addEventListener('click', () => {
  if (utterance) { stopSpeech(); return; }
  const reading = new SpeechSynthesisUtterance(confirmed);
  utterance = reading;
  el('speak').textContent = 'Stop speech';
  const ended = () => { if (utterance === reading) { utterance = null; el('speak').textContent = 'Speak word'; } };
  reading.onend = ended;
  reading.onerror = ended;
  window.speechSynthesis.speak(reading);
});
window.addEventListener('pagehide', stop);
fetch('/api/state').then(response => response.json()).then(data => {
  vocabulary = data.words;
  modelReady = data.ready;
  el('words').textContent = vocabulary.join(' · ') || 'The vocabulary will be available when the model is loaded.';
  if (phase === states.off) state(states.off, 'Camera is off. Enable it when you are ready.');
}).catch(() => { el('words').textContent = 'The vocabulary could not be loaded.'; });
