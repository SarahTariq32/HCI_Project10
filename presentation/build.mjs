import fs from 'node:fs/promises';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { Presentation, PresentationFile } from '@oai/artifact-tool';

const root = process.cwd();
const build = path.join(root, '.tools', 'presentation-build');
const output = path.join(root, 'presentation', 'PSL HCI Project 10.pptx');
const skill = process.env.PSL_SLIDE_SKILL;
const python = process.env.PSL_SLIDE_PYTHON;
const { finalizePresentation } = await import(pathToFileURL(path.join(skill, 'container_tools/artifact_tool_utils.mjs')).href);
const deck = Presentation.create({ slideSize: { width: 1280, height: 720 } });
const ink = '#132E37', secondary = '#3D5A62', teal = '#116C58', paper = '#F4F8F7';
const white = '#FFFFFF', pale = '#C6E9DF', font = 'Arial';
const sources = {
  data: 'https://huggingface.co/datasets/mohibkhansherwani/DynamicWordLevelPakistanSignLanguageDataset/tree/1ba8b9fc58ad01431e50031fe3fe31e4d01f689d',
  r1: 'https://neelmabhatti.com/wp-content/uploads/2025/02/idc24-682.pdf',
  r2: 'https://doi.org/10.48112/aessr.v3i2.497',
  r3: 'https://aclanthology.org/2024.signlang-1.6/',
  wcag: 'https://www.w3.org/TR/WCAG22/',
};

function text(slide, phrase, x, y, width, height, size, color = ink, bold = false) {
  const shape = slide.shapes.add({
    geometry: 'textbox', name: phrase.split('\n')[0].slice(0, 54),
    position: { left: x, top: y, width, height }, fill: 'none',
    line: { fill: 'none', width: 0, style: 'solid' },
  });
  shape.text = phrase;
  shape.text.style = { typeface: font, fontSize: size, color, bold, insets: 0 };
  return shape;
}

function rect(slide, x, y, width, height, color) {
  slide.shapes.add({ geometry: 'rect', position: { left: x, top: y, width, height }, fill: color,
    line: { fill: 'none', width: 0, style: 'solid' } });
}

function slide(title, subtitle, notes) {
  const next = deck.slides.add();
  next.background.fill = paper;
  text(next, title, 78, 57, 1124, 74, 54, ink, true);
  if (subtitle) text(next, subtitle, 81, 137, 1110, 63, 25, secondary);
  next.speakerNotes.text = notes;
  return next;
}

function point(s, title, body, x, y, width) {
  text(s, title, x, y, width, 40, 29, teal, true);
  text(s, body, x, y + 53, width, 92, 25, ink);
}

{
  const cover = deck.slides.add();
  cover.background.fill = ink;
  rect(cover, 80, 111, 86, 8, '#56B79A');
  text(cover, 'Individual HCI Project 10', 80, 144, 1090, 40, 27, pale, true);
  text(cover, 'Isolated PSL\nsign recognition', 80, 214, 1120, 195, 86, white, true);
  text(cover, 'A local prototype for checking one sign at a time', 84, 477, 1090, 60, 39, pale);
  cover.speakerNotes.text = 'PSL is Pakistan Sign Language. Explain the limits first: supported single words, no sentence translation. Source: teacher HCI guide and the project scope.';
}

{
  const s = slide('What informed the interface', 'Published evidence shaped the design. Local participant research is still a gap.',
    'Jamil et al. (2024), sections 3–4 and table 3: ' + sources.r1 + '\nHameed and Sulman (2023), Results: ' + sources.r2 +
    '\nDesai et al. (2024), pp. 54–55 and 61–63: ' + sources.r3);
  point(s, 'Make recovery visible', 'A Pakistan-based education study found that error recovery needed attention. The result keeps Retry and Correct nearby.', 82, 236, 505);
  point(s, 'Keep the signer in control', 'Each suggestion needs a deliberate confirmation. Audio is optional and can be stopped.', 674, 236, 510);
  point(s, 'Keep the scope narrow', 'The interface displays a single supported word and encourages another communication method for longer exchanges.', 82, 457, 505);
  point(s, 'Get participant feedback', 'The personas and journeys are provisional. Interviews and representative usability sessions remain pending.', 674, 457, 510);
}

{
  const s = slide('The signer reviews the word', 'The screen below shows a real held-out sample replay with the camera off.',
    'Screenshot: captured in Edge 158 from the local working prototype during developer tests. The shown prediction is a replay of an archived landmark sequence, not camera capture. Design reference: ' + sources.wcag);
  s.images.add({ blob: new Uint8Array(await fs.readFile(path.join(root, '.tools', 'browser', 'app-replay.png'))),
    contentType: 'image/png', alt: 'Real app screenshot with Camera off and a held-out absolutely prediction',
    fit: 'contain', position: { left: 84, top: 232, width: 695, height: 440 } });
  point(s, 'Capture one word', 'Enable the camera only when ready. Cancel or stop at any time.', 829, 228, 350);
  point(s, 'Check before sharing', 'Accept, correct or retry. Speak only when the signer chooses it.', 829, 452, 350);
}

{
  const s = slide('The two archives overlap', 'The first archive supplies the model data and the documented hand-landmark format.',
    'Publisher revision: ' + sources.data + '\nMeasured audit: data/archive-audit.json. The second archive repeats all usable exact fingerprints from the first. Numbers below include only the 40 selected classes.');
  point(s, '4,126 usable sequences', 'First archive. Every usable exact fingerprint also appears in the second.', 83, 231, 510);
  point(s, '6,746 usable sequences', 'Second archive. It adds 2,620 distinct usable fingerprints.', 673, 231, 510);
  rect(s, 85, 449, 1085, 2, '#B7CECA');
  text(s, '1,599 train', 88, 486, 335, 58, 38, ink, true);
  text(s, '400 validation', 447, 486, 350, 58, 38, ink, true);
  text(s, '798 test', 847, 486, 320, 58, 38, ink, true);
  text(s, 'Desktop train and validation. Mobile source held out. Signer IDs were absent.', 88, 574, 1085, 60, 28, secondary);
}

{
  const s = slide('Accuracy fell on mobile recordings', 'The frozen 40-class model recognized 621 of 798 held-out samples.',
    'Measured in evaluation/model-results.json and per-class.csv. The 1-neighbor baseline and score threshold were selected on desktop validation. Accepted here means meeting the scoring rule, not an actual user acceptance. The held-out mobile source can share signers with desktop.');
  const bars = [
    ['Desktop validation', 0.9975, '99.75%', '#44766E'],
    ['Held-out mobile test', 0.7782, '77.82%', teal],
    ['Mobile above uncertainty threshold', 0.7974, '79.74%', '#71928A'],
  ];
  bars.forEach(([label, rate, value, color], i) => {
    const y = 237 + i * 105;
    text(s, label, 87, y, 570, 44, 27);
    rect(s, 88, y + 38, 956, 18, '#DCE9E6');
    rect(s, 88, y + 38, 956 * rate, 18, color);
    text(s, value, 1070, y + 20, 125, 51, 31, ink, true);
  });
  text(s, 'Two weak classes: mobile phone 0/20 and toothpaste 1/20.', 90, 585, 1090, 54, 27, secondary);
}

{
  const s = slide('What we verified on this device', 'Developer checks and model replay answer different questions from participant testing.',
    'Developer test commands: python evaluation/check_capture.py and node evaluation/browser-check.cjs. Sources for planned accessibility checks: ' + sources.wcag +
    '\nNo real signing capture or participant outcome was measured.');
  point(s, 'Real model replay', 'Edge showed the expected word from a held-out sample with the camera off.', 83, 230, 510);
  point(s, 'MediaPipe error path', 'Sixty blank frames went through the extractor and returned a no-hands message.', 673, 230, 510);
  point(s, 'Interaction checks', 'Keyboard and focus, uncertainty, correction, undo, retry and cancel passed in Edge.', 83, 447, 510);
  point(s, 'Evidence still needed', 'A real signed camera run, Deaf feedback, and representative usability sessions.', 673, 447, 510);
}

{
  const s = slide('Demonstration and next evidence', 'Open the app on localhost and show the source of the prediction.',
    'Show supported words and one capture or use the clearly labeled replay. Never represent a replay as a real signed camera run. For real evaluation, seek consent and record actual participant roles, task results, SUS, and observed issues.');
  point(s, 'Start with the scope', 'Choose one of the 40 supported isolated words. Use replay if no fluent signer is available.', 83, 226, 1100);
  point(s, 'Show human control', 'Check the suggested word, correct it if needed, and confirm before optional speech.', 83, 383, 1100);
  point(s, 'Report what remains', 'Record the live test when possible. Organize representative user testing and keep it separate from model results.', 83, 540, 1100);
}

for (const [index, item] of deck.slides.items.entries()) {
  const preview = await deck.export({ slide: item, format: 'png', scale: 1 });
  await fs.writeFile(path.join(build, 'slide-' + (index + 1) + '.png'), new Uint8Array(await preview.arrayBuffer()));
}
const candidate = path.join(build, 'draft.pptx');
await (await PresentationFile.exportPptx(deck)).save(candidate);
await finalizePresentation({
  workspaceDir: root, candidatePath: candidate, finalPath: output, explicitTotalSlideCount: 7,
  pythonExecutable: python,
  integrityValidatorPath: path.join(skill, 'container_tools/inspect_presentation_package_integrity.py'),
  layoutValidatorPath: path.join(skill, 'container_tools/inspect_presentation_layout_geometry.py'),
  layoutArgs: ['--expected-slide-size-emu', '12192000,6858000', '--validate-heading-fit'],
  fontPolicy: { basis: 'design', families: [font] },
  verifyArtifactToolImport: true,
  receiptPath: path.join(build, 'presentation.validation.json'),
});
console.log(output);
