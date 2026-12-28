const fs = require('node:fs');
const manifest = require('../assets/demo-sources.json');
let readme = fs.readFileSync('README.md','utf8');
for (const key of ['spelling','checkin']) {
  const result = 'received/'+key+'.json';
  if (!fs.existsSync(result)) continue;
  const {url,sha256} = JSON.parse(fs.readFileSync(result,'utf8'));
  if (typeof url !== 'string' || !/^https:\/\/dhruvladani\.com\/[a-zA-Z0-9_./-]+\.mp4(?:\?[a-zA-Z0-9._=&%-]+)?$/.test(url)
      || typeof sha256 !== 'string' || !/^[a-f0-9]{64}$/.test(sha256))
    throw Error('Unexpected metadata');
  const bytes = fs.readFileSync('received/'+key+'.webp');
  if (bytes.length > 20*1024*1024 || bytes.length < 512 || bytes.toString('ascii',8,12)!=='WEBP')
    throw Error('Invalid WebP');
  const old = manifest[key];
  const img = 'assets/'+key+'.webp?v=';
  if (!readme.includes(img+old.sha256.slice(0,12)) || !readme.includes(old.url))
    throw Error('Profile links changed. Review before updating.');
  readme = readme.replaceAll(old.url,url).replaceAll(img+old.sha256.slice(0,12),img+sha256.slice(0,12));
  fs.writeFileSync('assets/'+key+'.webp',bytes);
  manifest[key] = {url,sha256};
}
fs.writeFileSync('README.md',readme);
fs.writeFileSync('assets/demo-sources.json',JSON.stringify(manifest,null,2)+'\n');
