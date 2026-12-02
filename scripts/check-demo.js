// Renders demo/board.html in Chromium and checks each view: no page errors, cards drawn,
// the three view buttons work, and dragging a card moves it. Saves screenshots to docs/catchup/media/.
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
const root = path.resolve(__dirname, '..');
const out = path.join(root, 'docs/catchup/media'); fs.mkdirSync(out, { recursive: true });
const fail = m => { console.error('check-demo: ' + m); process.exitCode = 1; };
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errors = []; p.on('pageerror', e => errors.push(e.message));
  await p.goto('file://' + path.join(root, 'demo/board.html'));
  await p.waitForSelector('.card', { timeout: 10000 });
  const n = await p.locator('.card').count(); if (n < 20) fail(`Outlook shows ${n} cards, expected 20+`);
  await p.screenshot({ path: path.join(out, 'outlook.png') });
  // Drag the ski weekend from January into February's trips column.
  const before = await p.locator('[data-drop][data-month="2027-02"][data-col="trip"] .card').count();
  const card = await p.locator('.card[data-id="ski"]').boundingBox();
  const feb = await p.locator('[data-drop][data-month="2027-02"][data-col="trip"]').boundingBox();
  await p.mouse.move(card.x + 20, card.y + 15); await p.mouse.down();
  await p.mouse.move(card.x + 40, card.y + 30, { steps: 3 });
  await p.mouse.move(feb.x + feb.width - 60, feb.y + 30, { steps: 15 }); await p.mouse.up();
  await p.waitForTimeout(300);
  const after = await p.locator('[data-drop][data-month="2027-02"][data-col="trip"] .card').count();
  if (after !== before + 1) fail(`drag: February trips went ${before} -> ${after}, expected +1`);
  await p.click('button[data-v="month"]'); await p.waitForTimeout(300);
  if (!(await p.locator('[data-drop="day"]').count())) fail('Month view drew no days');
  await p.screenshot({ path: path.join(out, 'month.png') });
  await p.click('button[data-v="events"]'); await p.waitForTimeout(300);
  const adds = await p.locator('button[data-act="keep"]').count(); if (adds < 3) fail(`Events view has ${adds} picks to add, expected 3+`);
  await p.click('button[data-act="keep"]'); await p.waitForTimeout(300);
  if ((await p.locator('button[data-act="keep"]').count()) !== adds - 1) fail('Add to board did not take the pick off the list');
  await p.screenshot({ path: path.join(out, 'events.png') });
  if (errors.length) fail('page errors: ' + errors.join(' | '));
  await b.close();
  if (!process.exitCode) console.log(`check-demo: ok (${n} cards, drag, month, events)`);
})().catch(e => fail(e.stack || String(e)));
