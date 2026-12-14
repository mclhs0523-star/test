// Renders every frame of the MV to JPEGs using parallel headless Chromium pages.
// usage: node render.mjs <outDir> [workers=3] [fps=30]
import { createRequire } from 'node:module'; import fs from 'node:fs'; import { serve } from './server.mjs';
const { chromium } = createRequire(import.meta.url)('playwright');
const [outDir, workers = 3, fps = 30] = [process.argv[2], +(process.argv[3] || 3), +(process.argv[4] || 30)];
fs.mkdirSync(outDir, { recursive: true });
const DUR = 130.1, N = Math.ceil(DUR * fps);
const srv = await serve(8791);
let done = 0; const t0 = Date.now();
async function worker(w) {
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  page.on('pageerror', e => console.log(`[w${w}] pageerror`, e.message));
  await page.goto('http://localhost:8791/index.html?render=1');
  await page.waitForFunction(() => window.mvReady === true, null, { timeout: 180000 });
  for (let f = w; f < N; f += workers) {
    const file = `${outDir}/f${String(f).padStart(5, '0')}.jpg`;
    if (fs.existsSync(file)) { done++; continue; }
    const b64 = await page.evaluate(t => window.renderFrame(t, 'image/jpeg'), f / fps);
    fs.writeFileSync(file, Buffer.from(b64, 'base64'));
    if (++done % 150 === 0) console.log(`${done}/${N} frames, ${((Date.now() - t0) / 1000).toFixed(0)}s`);
  }
  await browser.close();
}
await Promise.all([...Array(workers)].map((_, w) => worker(w)));
srv.close(); console.log('done', N, 'frames in', ((Date.now() - t0) / 1000).toFixed(0), 's');
