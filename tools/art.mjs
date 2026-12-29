// Draws the artwork of the email in Chrome and saves it to img/.
// Desktop boards are 670px wide (the width beehiiv shows), phone boards 390px, so every text keeps a readable size.
// usage: node tools/art.mjs [board ...]      needs exports/ (Figma parts, photos, font) - not in git
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import { fileURLToPath, pathToFileURL } from 'url'
const root = path.join(path.dirname(fileURLToPath(import.meta.url)), '..')
const puppeteer = createRequire(process.env.QA || '/Users/rsk/RSK/Iplex project/.qa-tools/x.js')('puppeteer-core')
const X = pathToFileURL(root + '/exports/').href, P = X + 'parts/', R = X + 'raw/'
const VER = { hero: 'v2', welcome: 'v2', 'm-welcome': 'v3', 'm-reels': 'v2', 'm-subscribe': 'v2', 'm-discover': 'v2' } // same list in build.py
const V = 'v1' // new letters for a changed picture: never reuse a file name after the send
const img = (src, w, css) => `<img src="${src}" style="position:absolute;width:${w}px;${css}">`
const pill = (t, bg, c, fs) => `<div style="display:inline-block;background:${bg};color:${c};font:800 ${fs}px/1 Manrope;letter-spacing:.3px;white-space:nowrap;padding:${fs * .5}px ${fs * .95}px;border-radius:99px">${t}</div>`
const confetti = (y, k = .62) => `<div style="position:absolute;inset:0;background:url(${P}confetti.svg) 0 ${-y}px/${1277 * k}px auto no-repeat;clip-path:inset(0 calc(100% - 28px) 0 0)"></div><div style="position:absolute;inset:0;background:url(${P}confetti.svg) 100% ${-y}px/${1277 * k}px auto no-repeat;clip-path:inset(0 0 0 calc(100% - 28px))"></div>`
const pk = t => `<span style="color:#f53685">${t}</span>`, hot = t => `<span style="color:#ff2e93">${t}</span>`
const h = (t, fs, lh, c = '#fff', css = '') => `<div style="font:${fs}px/${lh}px f56;color:${c};letter-spacing:.8px;${css}">${t}</div>`
// box: rounded card with the confetti beside it
const box = (m, r, bg, pad, y, inner, extra = '') => `<div style="position:relative;padding:0 ${m}px">${confetti(y)}<div style="position:relative;overflow:hidden;border-radius:${r}px;background:${bg};padding:${pad};text-align:center;${extra}">${inner}</div></div>`
const works = (w, a, b, o = .17) => [[0, 215, a], [880, 270, b]].map(([sx, sw, st]) => `<div style="position:absolute;${st};width:${sw * w}px;height:${258 * w}px;background:url(${P}fireworks.svg) ${-sx * w}px 0/${1146 * w}px auto no-repeat"></div>`).join('')
const stripes = (w, css) => `<div style="position:absolute;width:${w}px;height:${w * 1.15}px;background:repeating-linear-gradient(135deg,#f0407f 0 ${w * .055}px,transparent ${w * .055}px ${w * .125}px);${css}"></div>`
const TK = 'data:image/png;base64,' + fs.readFileSync(root + '/exports/raw/raw10.png').toString('base64') // ticket shape from Figma, two halves pulled apart as there
const half = (w, side) => { const z = w * .29 / .4; return `<div style="position:absolute;top:0;bottom:0;${side}:0;width:50.5%;background:#ff3a9b;-webkit-mask:url(${TK}) ${side === 'left' ? -z * .105 : w * .505 - z * .895}px ${-z * .332}px/${z}px ${z}px no-repeat"></div>` }
const ticket = (w, fs) => `<div style="position:relative;display:inline-block;width:${w}px;height:${w * .29}px">${half(w, 'left')}${half(w, 'right')}<div style="position:relative;font:${fs}px/${w * .29}px f56;color:#fff;letter-spacing:.6px;white-space:nowrap">EXPLORE TRVLER.CO ${arrow(fs * .7)}</div></div>`
const btn = (t, fs) => `<div style="display:inline-block;background:#f53685;color:#fff;font:800 ${fs}px/1 Manrope;letter-spacing:.5px;padding:${fs * .95}px ${fs * 1.7}px;border-radius:99px;white-space:nowrap">${t} ${arrow(fs)}</div>`
const arrow = s => `<svg width="${s * 1.15}" height="${s}" viewBox="0 0 23 20" style="vertical-align:${-s * .13}px;margin-left:${s * .25}px" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M1 10h19M12 2l8 8-8 8"/></svg>`
const star = (s, c, css, r = 12) => `<svg viewBox="-10 -10 20 20" style="position:absolute;width:${s}px;height:${s}px;transform:rotate(${r}deg);${css}"><path fill="${c}" d="M0-10Q1.8-1.8 10 0Q1.8 1.8 0 10Q-1.8 1.8-10 0Q-1.8-1.8 0-10Z"/></svg>`
const dots = l => l.map(([x, y, s = 4, o = 1]) => `<i style="position:absolute;left:${x}%;top:${y}%;width:${s}px;height:${s}px;border-radius:50%;background:#fff;opacity:${o}"></i>`).join('')
const link = (t, fs) => `<div style="display:inline-block;font:700 ${fs}px/1.25 'Barlow Condensed';letter-spacing:.8px;color:#ff2e93;border-bottom:2px solid #ff2e93">${t} &rarr;</div>`
const sky = `background:#000 url(${R}raw1.jpeg) center/cover`, shade = '<div style="position:absolute;inset:0;background:rgba(0,0,0,.66)"></div>'
const garland = (w, css) => img(P + 'garland.svg', w, css)
const S = JSON.parse(fs.readFileSync(root + '/exports/stories.json')).map(s => ({ ...s, small: s.small.replaceAll('&rsquo;', "'"), head: s.head.replaceAll('&rsquo;', "'") })) // written by build.py; the font has no curly apostrophe
const up = 'text-transform:uppercase;'
// icons over a heading: star, plane, star (Edition 01 had snowflakes there)
const icons = `<div style="height:26px;display:flex;justify-content:center;align-items:center;gap:14px;margin-bottom:8px">${[star(22, '#ffb81a', 'position:static', 0), `<svg viewBox="0 0 24 24" width="24" height="24" style="transform:rotate(45deg)"><path fill="#f53685" d="M21 16v-2l-8-5V3.5a1.5 1.5 0 0 0-3 0V9l-8 5v2l8-2.500V19l-2 1.500V22l3.500-1 3.500 1v-1.500L13 19v-5.500z"/></svg>`, star(22, '#ffb81a', 'position:static', 0)].join('')}</div>`
const headM = t => `<div style="background:#fff;padding:6px 14px 16px;text-align:center">${icons}${h(t, 33, 38, '#003d6f', up)}</div>`
const bars = `<div style="flex:none;width:30px;background:repeating-linear-gradient(#fff 0 3px,transparent 3px 6px,#fff 6px 11px,transparent 11px 14px,#fff 14px 16px,transparent 16px 21px);opacity:.92"></div>`
// phone story: photo on top, dark panel over its lower edge, tinted by the photo itself
const storyM = (s, i) => { const ph = pathToFileURL(root + '/img/' + s.photo).href
  return `<div style="position:relative;overflow:hidden;background:#002b4e"><div style="height:252px;background:url(${ph}) center/cover"></div>
    <div style="position:relative;overflow:hidden;margin-top:-26px;border-radius:24px 24px 0 0;background:#002b4e"><div style="position:absolute;inset:-40px;background:url(${ph}) center bottom/cover;filter:blur(22px)"></div><div style="position:absolute;inset:0;background:rgba(0,30,58,.84)"></div>
    <div style="position:relative;display:flex;gap:16px;padding:26px 20px 26px">${i % 2 ? bars : ''}<div>${h(s.head, 33, 38, '#fff', up + 'margin-bottom:12px')}<div style="font:400 17px/27px Poppins;color:#fff;margin-bottom:16px;text-wrap:pretty">${s.text}</div>${link(s.go.toUpperCase(), 22)}</div></div></div></div>` }
const storyD = s => `<div style="background:#fff;padding:2px 0"><div style="font:700 17px/22px 'Barlow Condensed';letter-spacing:.8px;color:#f53685;${up}margin-bottom:6px">${s.small.replace(/<[^>]+>/g, '')}</div>${h(s.head, 31, 35, '#003d6f', up + 'margin-bottom:8px')}<div style="font:400 15px/23px Poppins;color:#38485d;margin-bottom:10px;text-wrap:pretty">${s.text}</div>${link(s.go.toUpperCase(), 18)}</div>`
const T = { // words exactly as in Figma
  sub: 'New year. New stamps. New stories.',
  hi: "A fresh calendar, empty passport pages and 365 days to fill. Let's go.",
  reels: 'New year, same short attention span? Our reels pack a whole trip into a minute: fireworks, quick fixes and views that send you straight to flight prices.',
  yt: 'Cinematic journeys and real travel fixes, every week. Subscribe and see the world from your living room all year long.',
  disc: `365 days, endless places. Your first trip of 2027 is waiting on ${hot('TRVLER.co.')}` }
const B = {
  'd-hero': [670, `<div style="position:relative;height:352px;${sky};overflow:hidden;text-align:center">${shade}${garland(646, 'left:12px;top:14px')}
    ${img(P + 'badge.svg', 124, 'left:34px;top:72px')}${img(P + 'stamp.svg', 246, 'right:0;top:54px')}${star(26, '#ffb81a', 'left:62px;top:306px')}
    <div style="position:absolute;left:0;right:0;top:206px">${pill('EDITION NO. 02', '#f53685', '#fff', 14)}${h(`THE ${pk('TRVLER')}.CO MAGAZINE`, 55, 62, '#fff', 'margin-top:8px')}<div style="font:600 18px/26px Manrope;color:#eaf1ff">${T.sub}</div></div></div>`, 'jpg'],
  'm-hero': [390, `<div style="position:relative;height:492px;${sky};background-position:18% 50%;overflow:hidden;text-align:center">${shade}<div style="position:absolute;left:0;top:14px;width:390px;height:66px;overflow:hidden">${garland(780, 'left:5px;top:0')}</div>
    ${img(P + 'badge.svg', 118, 'left:20px;top:92px')}${img(P + 'stamp.svg', 230, 'right:-6px;top:78px')}${star(26, '#ffb81a', 'left:34px;top:232px')}
    <div style="position:absolute;left:0;right:0;top:272px">${pill('EDITION NO. 02', '#f53685', '#fff', 16)}${h(`THE ${pk('TRVLER')}.CO<br>MAGAZINE`, 58, 60, '#fff', 'margin-top:12px')}<div style="font:600 19px/28px Manrope;color:#eaf1ff;margin-top:4px">${T.sub}</div></div></div>`, 'jpg'],
  'd-welcome': [670, box(17, 22, '#002b4e', '46px 20px 44px', 40, works(.62, 'left:14px;top:26px', 'right:4px;top:18px') + star(18, '#ffb81a', 'right:38px;top:52%') + `<div style="position:relative">${h(`HAPPY NEW YEAR FROM ALL OF US${pk('.<br>YOUR 2027 STARTS HERE.')}`, 41, 52, '#fff', 'margin:0 0 10px')}<div style="font:600 17px/26px Manrope;color:#fff">${T.hi}</div></div>`)],
  'm-welcome': [390, box(12, 24, '#002b4e', '36px 14px 34px', 40, works(.56, 'left:-40px;bottom:6px', 'right:-30px;top:4px') + star(20, '#ffb81a', 'right:30px;top:136px') + `<div style="position:relative">${h(`HAPPY NEW YEAR<br>FROM ALL OF US${pk('.<br>YOUR 2027<br>STARTS HERE.')}`, 38, 44, '#fff', 'margin:0 0 12px')}<div style="font:600 18px/27px Manrope;color:#fff">${T.hi}</div></div>`)],
  'd-reels': [670, box(17, 20, '#002b4e', '36px 48px 40px', 1330, works(.62, 'left:14px;top:40px', 'right:4px;top:30px') + `<div style="position:relative">${h('60 SECONDS OF WANDERLUST', 44, 56, '#ff2e93', 'margin-bottom:12px')}<div style="font:400 18px/27px Poppins;color:#fff;margin-bottom:16px">${T.reels}</div>${link('WATCH OUR REELS', 20)}</div>${stripes(40, 'left:432px;bottom:0')}${img(P + 'white-plane.svg', 48, 'left:476px;bottom:2px')}`)],
  'm-reels': [390, box(12, 24, '#002b4e', '32px 18px 72px', 1330, works(.56, 'left:-46px;top:60px', 'right:-30px;top:10px') + `<div style="position:relative">${h('60 SECONDS<br>OF WANDERLUST', 39, 45, '#ff2e93', 'margin-bottom:14px')}<div style="font:400 18px/28px Poppins;color:#fff;margin-bottom:18px">${T.reels}</div>${link('WATCH OUR REELS', 22)}</div>${stripes(42, 'right:74px;bottom:0')}${img(P + 'white-plane.svg', 50, 'right:20px;bottom:2px')}`)],
  'd-video': [636, `<div style="position:relative;height:224px;background:url(${R}raw7.jpeg) center 58%/cover"><div style="position:absolute;inset:0;background:rgba(0,28,56,.25)"></div><div style="position:absolute;left:50%;top:50%;width:52px;height:52px;margin:-26px;border-radius:50%;background:#f53685"><div style="position:absolute;left:20px;top:16px;border:10px solid transparent;border-left:16px solid #fff;border-right:0"></div></div></div>`, 'jpg'],
  'm-video': [366, `<div style="position:relative;height:206px;background:url(${R}raw7.jpeg) center/cover"><div style="position:absolute;inset:0;background:rgba(0,28,56,.25)"></div><div style="position:absolute;left:50%;top:50%;width:56px;height:56px;margin:-28px;border-radius:50%;background:#f53685"><div style="position:absolute;left:21px;top:17px;border:11px solid transparent;border-left:18px solid #fff;border-right:0"></div></div></div>`, 'jpg'],
  'd-subscribe': [670, box(17, 20, '#ebf5fd', '34px 20px 36px', 1900, star(20, '#f53685', 'left:36px;bottom:52px') + `${h(`MAKE US YOUR FIRST ${pk('SUBSCRIBE<br>OF 2027')}`, 43, 49, '#003d6f', 'margin-bottom:12px')}<div style="font:600 17px/26px Manrope;color:#003d6f;margin-bottom:18px">${T.yt}</div>${btn('SUBSCRIBE ON YOUTUBE', 16)}`, 'border:1.5px dashed #f53685;')],
  'm-subscribe': [390, box(12, 24, '#ebf5fd', '30px 16px 32px', 1900, star(20, '#f53685', 'left:16px;bottom:5px') + `${h(`MAKE US YOUR<br>FIRST ${pk('SUBSCRIBE<br>OF 2027')}`, 39, 45, '#003d6f', 'margin-bottom:14px')}<div style="font:600 18px/27px Manrope;color:#003d6f;margin-bottom:20px">${T.yt}</div>${btn('SUBSCRIBE ON YOUTUBE', 18)}`, 'border:1.5px dashed #f53685;')],
  'd-discover': [670, box(17, 26, '#002b4e', '46px 20px 44px', 2130, img(P + 'bunting.svg', 330, 'left:16px;top:12px;opacity:.18') + works(.62, 'display:none', 'right:0;top:80px') + `<div style="position:relative">${h(`DISCOVER MORE ${hot('STORIES')} FROM<br>AROUND THE WORLD`, 45, 53, '#fff', 'margin-bottom:14px')}<div style="font:400 17px/26px Roboto;color:#fff;margin-bottom:22px">${T.disc}</div>${ticket(272, 23)}</div>${img(P + 'path-plane.svg', 160, 'left:0;bottom:34px') + dots([[13, 12], [87, 25], [26, 60], [18, 72], [76, 68], [2, 51, 9, .18]])}${stripes(34, 'right:112px;bottom:0')}`)],
  'm-discover': [390, box(12, 26, '#002b4e', '48px 14px 104px', 2130, img(P + 'bunting.svg', 300, 'left:10px;top:4px;opacity:.18') + works(.56, 'display:none', 'right:-24px;bottom:14px') + `<div style="position:relative">${h(`DISCOVER MORE<br>${hot('STORIES')} FROM<br>AROUND THE WORLD`, 36, 43, '#fff', 'margin-bottom:14px')}<div style="font:400 19px/28px Roboto;color:#fff;margin-bottom:22px">${T.disc}</div>${ticket(304, 26)}</div>${img(P + 'path-plane.svg', 200, 'left:0;bottom:8px') + dots([[10, 9], [90, 14], [5, 56, 9, .18], [88, 83], [40, 82]])}${stripes(34, 'right:64px;bottom:0')}`)],
  'm-ythead': [366, headM(`WATCH ON ${pk('YOUTUBE')}`)],
  'd-ythead': [636, `<div style="background:#fff;padding:0 4px 12px">${h(`WATCH ON ${pk('YOUTUBE')}`, 31, 36, '#003d6f')}</div>`],
  ...Object.fromEntries(S.flatMap((s, i) => [[`m-head${i + 1}`, [390, headM(s.small)]], [`m-story${i + 1}`, [366, storyM(s, i), 'jpg']], [`d-story${i + 1}`, [350, storyD(s)]]])),
  'stars': [90, `<div style="position:relative;height:44px">${star(38, '#f53685', 'right:4px;top:2px')}${star(22, '#003d6f', 'left:8px;top:20px', 20)}</div>`],
  'watch': [20, `<svg viewBox="0 0 20 20" width="20" height="20" fill="none" stroke="#f53685" stroke-width="2" style="display:block"><path d="M9 2H2v16h16v-7M12 2h6v6M18 2L8 12"/></svg>`],
  'd-confetti-l1': [17, `<div style="position:relative;height:190px;overflow:hidden"><div style="position:absolute;inset:0;background:url(${P}confetti.svg) 0 -330px/792px auto"></div></div>`],
  'd-confetti-r1': [17, `<div style="position:relative;height:190px;overflow:hidden"><div style="position:absolute;inset:0;background:url(${P}confetti.svg) 100% -330px/792px auto"></div></div>`],
  'd-confetti-l2': [17, `<div style="position:relative;height:190px;overflow:hidden"><div style="position:absolute;inset:0;background:url(${P}confetti.svg) 0 -560px/792px auto"></div></div>`],
  'd-confetti-r2': [17, `<div style="position:relative;height:190px;overflow:hidden"><div style="position:absolute;inset:0;background:url(${P}confetti.svg) 100% -560px/792px auto"></div></div>`],
}
const want = process.argv.slice(2), names = Object.keys(B).filter(n => !want.length || want.some(w => n.includes(w)))
const html = `<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@600;800&family=Poppins&family=Roboto&family=Barlow+Condensed:wght@700&display=block" rel="stylesheet"><style>@font-face{font-family:f56;src:url(${X}f56-full.otf)}*{box-sizing:border-box}body{margin:0;text-wrap:balance}</style>` + names.map(n => `<div id="${n}" style="width:${B[n][0]}px;margin-bottom:20px">${B[n][1]}</div>`).join('')
fs.writeFileSync(root + '/exports/art.html', html)
const b = await puppeteer.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', args: ['--allow-file-access-from-files'] })
const pg = await b.newPage(); await pg.setViewport({ width: 700, height: 900, deviceScaleFactor: 3 })
await pg.goto(X + 'art.html', { waitUntil: 'networkidle0' }); await pg.evaluate(() => document.fonts.ready)
const over = await pg.evaluate(() => [...document.querySelectorAll('body>div')].filter(d => d.scrollWidth > d.clientWidth + 1).map(d => d.id)); if (over.length) console.log('TOO WIDE', over)
for (const n of names) { const e = await pg.$('#' + n), jpg = B[n][2] === 'jpg', file = `${root}/img/${n}-${VER[n] || VER[n.slice(2)] || V}.${jpg ? 'jpg' : 'png'}`
  await e.screenshot({ path: file, type: jpg ? 'jpeg' : 'png', ...(jpg ? { quality: 84 } : { omitBackground: true }) }); console.log(path.basename(file), Math.round(fs.statSync(file).size / 1024) + 'KB') }
await b.close()
