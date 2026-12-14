// Render specific times to PNG for previewing: node snap.mjs out_prefix t1 t2 ...
import { createRequire } from 'node:module'; const { chromium } = createRequire(import.meta.url)('playwright'); import { serve } from './server.mjs'; import fs from 'node:fs';
const [prefix, ...times] = process.argv.slice(2);
const srv = await serve(8790);
const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') console.log('[page]', m.text()); });
page.on('pageerror', e => console.log('[pageerror]', e.message));
await page.goto('http://localhost:8790/index.html?render=1');
await page.waitForFunction(() => window.mvReady === true, null, { timeout: 120000 });
for (const t of times) {
  const t0 = Date.now();
  const b64 = await page.evaluate(t => window.renderFrame(+t, 'image/png'), t);
  fs.writeFileSync(`${prefix}_${t}.png`, Buffer.from(b64, 'base64'));
  console.log(t, Date.now() - t0, 'ms');
}
await browser.close(); srv.close();
