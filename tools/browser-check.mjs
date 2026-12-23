// Sayfalari gercek tarayicida acar. Hicbir dosyayi degistirmez, disari istek ve form gondermez.
// Kullanim: node tools/browser-check.mjs [--shots KLASOR] [/yol/ ...]
import {createServer} from 'node:http'
import {createReadStream, existsSync, mkdirSync, statSync} from 'node:fs'
import {createRequire} from 'node:module'
import {extname, join, resolve, sep} from 'node:path'
import {fileURLToPath} from 'node:url'
const {chromium} = createRequire(import.meta.url)('playwright')
const root = resolve(fileURLToPath(new URL('..', import.meta.url)))
const args = process.argv.slice(2)
const s = args.indexOf('--shots')
const shots = s >= 0 ? args.splice(s, 2)[1] : null
if (s >= 0 && !shots) throw Error('--shots icin klasor yaz')
if (shots) mkdirSync(shots, {recursive: true})
const paths = args.length ? args : ['/', '/tr/', '/de/', '/ar/', '/germany-freight/', '/tr/germany-freight/', '/warehousing/', '/track/', '/blog/', '/about/']
const types = {'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.css':'text/css','.json':'application/json','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.webp':'image/webp','.ttf':'font/ttf','.woff2':'font/woff2','.mp4':'video/mp4','.glb':'model/gltf-binary','.ico':'image/x-icon'}
const server = createServer((q, r) => {
  let f = resolve(join(root, decodeURIComponent(new URL(q.url, 'http://x').pathname)))
  if (f !== root && !f.startsWith(root + sep)) { r.writeHead(403).end(); return }
  if (existsSync(f) && statSync(f).isDirectory()) f = join(f, 'index.html')
  if (!existsSync(f)) { r.writeHead(404).end(); return }
  r.writeHead(200, {'content-type': types[extname(f)] || 'application/octet-stream'})
  createReadStream(f).pipe(r)
})
await new Promise(ok => server.listen(0, '127.0.0.1', ok))
const base = `http://127.0.0.1:${server.address().port}`
const browser = await chromium.launch()
const problems = []
async function check(path, name, width, height) {
  const where = `${path} (${name})`
  const ctx = await browser.newContext({viewport: {width, height}, locale: 'en-US', timezoneId: 'Europe/Berlin', serviceWorkers: 'block'})
  try {
    const page = await ctx.newPage()
    const posts = []
    await ctx.route('**/*', route => {
      const q = route.request()
      if (q.method() !== 'GET') posts.push(q.url())
      return q.url().startsWith(base) && q.method() === 'GET' ? route.continue() : route.abort()
    })
    page.on('pageerror', e => problems.push(`${where}: JS hatasi: ${e.message}`))
    page.on('response', r => { if (r.url().startsWith(base) && r.status() >= 400) problems.push(`${where}: ${r.status()} ${r.url().slice(base.length)}`) })
    const res = await page.goto(base + path, {waitUntil: 'load', timeout: 20000})
    if (!res.ok()) return
    await page.waitForTimeout(600)
    const d = await page.evaluate(() => ({over: document.documentElement.scrollWidth - innerWidth, h1: document.querySelectorAll('h1').length}))
    if (d.over > 1) problems.push(`${where}: yatay tasma ${d.over}px`)
    if (d.h1 !== 1) problems.push(`${where}: h1 sayisi ${d.h1}`)
    if (shots) await page.screenshot({path: join(shots, `${path.replace(/\W+/g, '_')}${name}.png`)})
    const form = page.locator('#quote-form').first()
    if (await form.count()) {
      posts.length = 0
      await form.evaluate(f => f.requestSubmit())
      await page.waitForTimeout(300)
      if (posts.some(u => u.includes('formspree'))) problems.push(`${where}: bos form gonderilmeye calisti`)
      else console.log(`form ok  ${where}`)
    }
  } catch (e) { problems.push(`${where}: ${e.message.split('\n')[0]}`) }
  finally { await ctx.close() }
}
const jobs = paths.flatMap(p => [[p, 'masaustu', 1440, 900], [p, 'telefon', 390, 844]])
await Promise.all([0, 1, 2].map(async () => { while (jobs.length) await check(...jobs.shift()) }))
await browser.close(); server.close()
console.log(problems.length ? problems.join('\n') : 'Sorun yok.')
console.log(`${paths.length} sayfa, 2 ekran boyu, ${problems.length} sorun`)
process.exitCode = problems.length ? 1 : 0
