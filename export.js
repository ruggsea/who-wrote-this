// Renders the reveal.js deck to PDF with a real browser session.
const puppeteer = require('puppeteer-core');
const path = require('path');
const fs = require('fs');

const CHROME = process.env.CHROME_PATH ||
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--font-render-hinting=none'],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 1600, height: 900, deviceScaleFactor: 1 });
  page.on('pageerror', e => console.error('page error:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.error('console:', m.text()); });

  const server = require('child_process').spawn('python3', ['-m', 'http.server', '8799'], { cwd: __dirname, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 900));

  const url = 'http://localhost:8799/index.html?print-pdf';
  await page.goto(url, { waitUntil: 'networkidle0', timeout: 60000 });

  await page.waitForFunction(
    () => document.querySelectorAll('.pdf-page').length >= document.querySelectorAll('.slides>section').length,
    { timeout: 60000 }
  );
  await new Promise(r => setTimeout(r, 900));
  const pages = await page.evaluate(() => document.querySelectorAll('.pdf-page').length);

  fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  await page.emulateMediaType('print');
  await page.pdf({
    path: path.join(__dirname, 'out', 'who_wrote_this.pdf'),
    width: '1600px', height: '900px',
    margin: { top: 0, right: 0, bottom: 0, left: 0 },
    printBackground: true,
  });
  console.log(`rendered ${pages} slides -> out/who_wrote_this.pdf`);
  server.kill();
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
