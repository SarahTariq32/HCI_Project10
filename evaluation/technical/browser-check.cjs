/* Developer checks. Simulated outcomes are kept separate from data replay. */
const assert = require('node:assert/strict');
const path = require('node:path');
const { chromium } = require(path.resolve('.tools/browser/node_modules/playwright-core'));
const root = 'http://localhost:8765';
const browserPath = 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe';

async function run() {
  const browser = await chromium.launch({ executablePath: browserPath, headless: true, args: ['--use-fake-device-for-media-stream', '--use-fake-ui-for-media-stream'] });
  console.log('Edge', browser.version());
  const page = await browser.newPage({ viewport: { width: 375, height: 780 } });
  const issues = [];
  page.on('pageerror', error => issues.push(error.message));
  try {
    await page.goto(root + '/?prototype=1');
    assert.match(await page.locator('#prototype').innerText(), /simulated/);
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.evaluate(() => { document.documentElement.style.fontSize = '200%'; });
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await page.evaluate(() => { document.documentElement.style.fontSize = ''; });
    await page.locator('#enable').focus();
    await page.keyboard.press('Enter');
    assert.equal(await page.locator('#capture').evaluate(node => node === document.activeElement), true);
    await page.locator('#scenario').selectOption('low');
    await page.locator('#capture').click();
    await page.locator('#prediction').waitFor({ state: 'visible' });
    assert.match(await page.locator('#certainty').innerText(), /Not sure/);
    assert.equal(await page.locator('#accept').isDisabled(), true);
    await page.locator('#correct').click();
    await page.locator('#edit').fill('Manual correction');
    await page.locator('#edit').press('Enter');
    assert.match(await page.locator('#word').innerText(), /Manual correction/);
    await page.locator('#undo').click();
    assert.match(await page.locator('#certainty').innerText(), /Not sure/);
    await page.locator('#retry').click();
    await page.locator('#capture').click();
    await page.locator('#cancel').click();
    assert.equal(await page.locator('#capture').isVisible(), true);
    await page.locator('#stop').click();

    for (const option of ['denied', 'missing']) {
      await page.locator('#scenario').selectOption(option);
      await page.locator('#enable').click();
      await page.locator('#error').waitFor({ state: 'visible' });
      assert.match(await page.locator('#error').innerText(), option === 'denied' ? /denied/ : /No camera/);
    }
    for (const [option, expected] of [['hands', /No hands/], ['partial', /Only part/],
        ['model', /model is unavailable/], ['timeout', /too long/]]) {
      await page.locator('#scenario').selectOption(option);
      await page.locator('#enable').click();
      await page.locator('#capture').click();
      await page.locator('#error').waitFor({ state: 'visible' });
      assert.match(await page.locator('#error').innerText(), expected);
      await page.locator('#stop').click();
    }

    await page.addInitScript(() => {
      window.spokenWords = [];
      window.stoppedSpeech = 0;
      window.speechSynthesis.speak = speech => window.spokenWords.push(speech.text);
      window.speechSynthesis.cancel = () => window.stoppedSpeech++;
    });
    await page.setViewportSize({ width: 1200, height: 760 });
    await page.goto(root + '/');
    assert.equal(await page.evaluate(() => window.isSecureContext && !!navigator.mediaDevices), true);
    await page.locator('#replay').click();
    await page.locator('#prediction').waitFor({ state: 'visible' });
    assert.match(await page.locator('#source').innerText(), /Held-out dataset replay/);
    assert.equal(await page.locator('#video').isVisible(), false);
    assert.equal(await page.locator('#speak').isVisible(), false);
    const result = await page.locator('#word').innerText();
    const expected = await page.locator('#source').innerText();
    await page.screenshot({ path: '.tools/browser/app-replay.png' });
    await page.locator('#correct').click();
    await page.locator('#edit').press('Enter');
    await page.locator('#speak').click();
    assert.deepEqual(await page.evaluate(() => window.spokenWords), [result]);
    assert.match(await page.locator('#speak').innerText(), /Stop speech/);
    const before = await page.evaluate(() => window.stoppedSpeech);
    await page.locator('#speak').click();
    assert.equal(await page.evaluate(() => window.stoppedSpeech), before + 1);
    await page.locator('#enable').click();
    await page.locator('#capture').waitFor({ state: 'visible' });
    assert.equal(await page.locator('#video').isVisible(), true);
    await page.locator('#capture').click();
    await page.locator('#error').waitFor({ state: 'visible', timeout: 22000 });
    assert.match(await page.locator('#error').innerText(), /No hands/);
    await page.locator('#stop').click();
    assert.equal(await page.locator('#video').evaluate(node => node.srcObject), null);
    assert.deepEqual(issues, []);
    console.log('PASS: text zoom and programmatic Speak/Stop speech checks, plus synthetic browser video through the real MediaPipe service.');
    console.log('PASS: mobile overflow, keyboard and focus, uncertainty, correction, undo, retry, cancel, four recovery states and two camera-permission states.');
    console.log('PASS: real classifier replay in Edge with camera off.', expected, '| Suggested:', result);
  } finally {
    await browser.close();
  }
}

run().catch(error => { console.error(error); process.exitCode = 1; });
