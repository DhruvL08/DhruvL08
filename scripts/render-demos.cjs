// Run on a clean runner with Chrome, playwright-core, and FFmpeg.
const { chromium } = require('playwright-core');
const fs = require('node:fs');
const { execFileSync } = require('node:child_process');
const { createHash } = require('node:crypto');
const { join } = require('node:path');
const origin = 'https://dhruvladani.com';
const pages = { spelling: '/cortex-x-demo#spelling', checkin: '/pulse-demo' };
const manifest = require('../assets/demo-sources.json');
const limit = 100 * 1024 * 1024;

const filter = 'fps=12,scale=1280:-2:flags=lanczos,unsharp=5:5:0.35:3:3:0';
const quality = '84';
const preset = createHash('sha256').update(filter + ':' + quality).digest('hex').slice(0,12);

async function source(browser, key) {
  const page = await browser.newPage({ serviceWorkers: 'block' });
  try {
    await page.route('**/*', route => {
      const req = route.request();
      const allowed = new URL(req.url()).origin === origin &&
        ['document','script','stylesheet','media'].includes(req.resourceType());
      return allowed ? route.continue() : route.abort();
    });
    await page.goto(origin + pages[key], { waitUntil: 'domcontentloaded' });
    if (key === 'spelling') {
      await page.locator('a[href="#spelling"][aria-current="true"]').waitFor({timeout:10000});
    }
    const video = page.locator('video');
    await video.waitFor();
    await page.waitForFunction(() => document.querySelector('video')?.readyState >= 1);
    const url = await video.evaluate(el => el.currentSrc);
    if (!/^https:\/\/dhruvladani\.com\/[a-zA-Z0-9_./-]+\.mp4(?:\?[a-zA-Z0-9._=&%-]+)?$/.test(url))
      throw Error('Unsupported video address for ' + key);
    return url;
  } finally { await page.close(); }
}

async function update(browser, key, out) {
  const url = await source(browser, key);
  const r = await fetch(url, {redirect:'error', signal:AbortSignal.timeout(90000),
    headers:{'Cache-Control':'no-cache'}});
  if (r.status !== 200 || Number(r.headers.get('content-length')) > limit)
    throw Error('Video download failed: ' + r.status);
  const parts = [];
  let size = 0;
  for await (const chunk of r.body) {
    size += chunk.length;
    if (size > limit) throw Error('Video exceeds 100 MiB');
    parts.push(chunk);
  }
  const data = Buffer.concat(parts);
  const sha256 = createHash('sha256').update(data).digest('hex');
  const old = manifest[key];
  if (old.preset === preset && old.sha256 === sha256 && old.url === url && fs.existsSync('assets/'+key+'.webp')) {
    console.log(key + ' unchanged');
    return;
  }
  const src = join(process.env.RUNNER_TEMP, key+'.mp4');
  const dst = join(out, key+'.webp');
  fs.writeFileSync(src, data);
  const opts = { timeout: 260000, stdio: 'inherit' };
  execFileSync('ffmpeg', ['-y','-v','error','-xerror','-protocol_whitelist','file',
    '-f','mov','-i',src,'-an','-vf',filter,
    '-c:v','libwebp_anim','-quality',quality,'-loop','0',dst],opts);
  const length = fs.statSync(dst).size;
  if (length < 512 || length > 20*1024*1024) throw Error('Invalid preview size');
  fs.writeFileSync(join(out,key+'.json'),JSON.stringify({url,sha256,preset}));
  console.log(key + ' refreshed');
}

(async () => {
  const browser = await chromium.launch({channel:'chrome',headless:true});
  const out = 'rendered';
  fs.mkdirSync(out,{recursive:true});
  try {
    for (const key of Object.keys(pages)) {
      try { await update(browser,key,out); }
      catch (e) { console.error(key,e); process.exitCode=1; }
    }
  } finally { await browser.close(); }
})();
