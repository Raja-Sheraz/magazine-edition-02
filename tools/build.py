# Writes index.html. Change words, links and photos HERE, then run:
#   python3 -I tools/build.py && node tools/art.mjs && python3 -I make-snippet.py   (art.mjs only when words or photos change)
# Pictures with text (hero, navy boxes, buttons) come from tools/art.mjs.
import json, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
V = 'v1'
VER = {'hero': 'v2', 'welcome': 'v2', 'm-welcome': 'v4', 'm-reels': 'v3', 'm-subscribe': 'v3', 'm-discover': 'v3', 'm-video': 'v5', 'd-video': 'v4'}
DP = {1: 'v4', 2: 'v4'}  # desktop photos of stories 2 and 3
DS, DY = 'v6', 'v2'  # desktop stories, desktop YouTube heading
MV = {1: 'v3', 4: 'v3'}  # phone: stories changed 31 Dec
MS = 'v3'  # phone story cards  # changed pictures get a new letter (same list in art.mjs)
U = 'utm_source=newsletter&amp;utm_medium=email&amp;utm_campaign=edition-02'
site = lambda p='': f'https://trvler.co{p}?{U}'
YT = 'https://www.youtube.com/@trvler-co'
VIDEO = 'https://www.youtube.com/watch?v=X75s4KtKWVI'
NAVY, PINK, GREY = '#003D6F', '#F53685', '#38485D'
F = "font-family:'Plus Jakarta Sans',Manrope,Arial,Helvetica,sans-serif;"
pk = lambda t: f'<span style="color:{PINK};">{t}</span>'
NB = '<span style="">%s</span>'  # keeps a word with a hyphen on one line
PREVIEW = "Thank you for being part of our journey. Here's to discovering more of the world together in 2027!"

STORIES = [  # small line, headline, text, link words, address, photo, photo description
    (f'This edition&rsquo;s theme is {pk("fresh starts")}', f'10 underrated European {pk("gems for&nbsp;2027")}',
     f'Skip the queues in Paris and Rome. From painted churches in Romania and cider in Asturias to {NB % "whale-watching"} in the Azores and Roman ruins in Plovdiv, here are 10 places to discover first this year.',
     'Discover the hidden gems', site('/blog/underrated-european-destinations'), 'story-europe-v1.jpg', 'Green crater lakes and a small village in the Azores'),
    (f'New year, {pk("new itinerary")}', f'7 trips to {pk("take first in&nbsp;2027")}',
     f'Quebec&rsquo;s Winter Carnival, jacaranda season in Mexico City, a {NB % "cross-Canada"} train and a total solar eclipse in Spain. Here are 7 trips to book first, plus how to actually keep your travel resolutions.',
     'Make your 2027 list', site('/blog/new-years-resolutions-for-travelers'), 'story-trips-v2.jpg', 'Hiker with a backpack looking over a mountain lake at sunrise'),
    (f'Some places are {pk("worth every baht")}', f'Thailand&rsquo;s {pk(NB % "450-baht")} entry fee, explained',
     'Thailand has approved a 450-baht tourist entry fee, about US$13&ndash;15, with insurance included. It isn&rsquo;t in effect yet, and air arrivals come first. Here&rsquo;s who pays, who&rsquo;s exempt and how to plan your 2027 trip.',
     'Budget for Thailand', site('/blog/thailand-tourist-entry-fee-2027'), 'story-thailand-v3.jpg', 'Travellers in a Bangkok airport and a hand holding baht notes and a passport'),
    # All four photos = the blogs' own cover photos (Mishail, 31 Dec), not the photos in Figma
    (f'The smartest time to travel is {pk("right now")}', f'Why {NB % "off-season"} travel is worth&nbsp;it',
     f'Cheaper flights, shorter queues and locals with time to chat. January is {NB % "off-season"} almost everywhere, so start 2027 in Prague, Budapest or the Alps without the crowds. Here&rsquo;s why {NB % "off-season"} wins.',
     'Travel smarter', site('/blog/traveling-during-off-season-benefits-and-why-is-it-worth-it'), 'story-offseason-v1.jpg', 'Traveller walking down a quiet stone street by the sea'),
]
SOCIAL = [('facebook', 'Facebook', 'https://www.facebook.com/trvler.co'), ('instagram', 'Instagram', 'https://www.instagram.com/trvler.co/'),
          ('tiktok', 'TikTok', 'https://www.tiktok.com/@trvler.co'), ('youtube', 'YouTube', YT), ('pinterest', 'Pinterest', 'https://ca.pinterest.com/trvlerco/')]
ALT = {
    'hero': 'Edition No. 02. The TRVLER.co Magazine. New year. New stamps. New stories. Happy New Year 2027.',
    'welcome': 'Happy New Year from all of us. Your 2027 starts here. A fresh calendar, empty passport pages and 365 days to fill. Let&rsquo;s go.',
    'reels': '60 seconds of wanderlust. New year, same short attention span? Our reels pack a whole trip into a minute: fireworks, quick fixes and views that send you straight to flight prices. Watch our reels',
    'video': 'Play: Your Next New Year&rsquo;s Eve Needs to Be Here: 10 Bucket List Spots',
    'subscribe': 'Make us your first subscribe of 2027. Cinematic journeys and real travel fixes, every week. Subscribe and see the world from your living room all year long. Subscribe on YouTube',
    'discover': 'Discover more stories from around the world. 365 days, endless places. Your first trip of 2027 is waiting on TRVLER.co. Explore TRVLER.CO'}

def art(k, name, w, href=None, css=''):
    i = f'<img src="img/{k}-{name}-{VER.get(k + '-' + name, VER.get(name, V))}.{"jpg" if name in ("hero", "video") else "png"}" width="{w}" alt="{ALT[name]}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin:0 auto;{css}">'
    return f'<a href="{href}" target="_blank" style="text-decoration:none;">{i}</a>' if href else i
gap = lambda n: f'<div style="height:{n}px;line-height:{n}px;font-size:1px;">&nbsp;</div>'
T0 = '<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;">'

# Stories: the words are drawn by art.mjs in the magazine fonts (Gmail cannot load them), the alt text says all of it.
(root / 'exports').mkdir(exist_ok=True)
(root / 'exports/stories.json').write_text(json.dumps([dict(zip(('small', 'head', 'text', 'go', 'href', 'photo'), s)) for s in STORIES]))
plain = lambda t: re.sub(r'<[^>]+>', '', t)
def pic(name, w, alt, href, css=''):
    return f'<a href="{href}" target="_blank" style="text-decoration:none;"><img src="img/{name}" width="{w}" alt="{alt}" style="display:block;width:100%;max-width:{w}px;height:auto;border:0;margin:0 auto;{ALT_CSS}{css}"></a>'
ALT_CSS = f'{F}font-size:15px;line-height:22px;color:{NAVY};'  # look of the alt text while pictures are off
say = lambda s: plain(f'{s[1]}. {s[2]} {s[3]}')
def card_d(s, n):
    # Two columns that stack by themselves when the MESSAGE is narrower than 560px (Gmail split view), no media query needed
    side = lambda x: f'<td width="2%" valign="top" style="width:2%;padding:0;font-size:0;line-height:0;"><img src="img/d-confetti-{x}{(1, 2, 3, 2)[n]}-{"v2" if n == 0 else V}.png" width="17" alt="" style="display:block;width:100%;max-width:17px;height:auto;border:0;"></td>'
    col = lambda w, pad, inner: f'<div style="display:inline-block;box-sizing:border-box;vertical-align:middle;min-width:{w}%;max-width:100%;width:calc((480px - 100%) * 560);padding:{pad};">{inner}</div>'
    return f'{T0}<tr>{side("l")}<td align="center" style="padding:6px 0;font-size:0;line-height:0;">{col(34, "6px 0", pic(re.sub(r"story-(\w+)-v\d", r"d-photo-\1-" + DP.get(n, "v3"), s[5]), 540, s[6], s[4], "border-radius:18px;"))}{col(65, "6px 0 6px 3.1%", pic(f"d-story{n + 1}-{"v8" if n == 1 else DS}.png", 510, plain(s[0]) + ". " + say(s), s[4]))}</td>{side("r")}</tr></table>'
def card_m(s, n):
    return f'{pic(f"m-head{n + 1}-{MV.get(n + 1, MH)}.png", 540, plain(s[0]), s[4])}<div style="padding:0 8px 18px;">{pic(f"m-story{n + 1}-{MS}.jpg", 524, say(s), s[4], "border-radius:24px;")}</div>'

MH = 'v2'  # phone headings, see-through for dark mode
def video(k, w, pad, big):
    t, c = (21, 17) if big else (19, 15)
    go = f'<table role="presentation" cellpadding="0" cellspacing="0" border="0" align="right"><tr><td style="padding:0 7px 0 0;{F}font-size:14px;line-height:22px;font-weight:bold;"><a href="{VIDEO}" target="_blank" style="color:{PINK};text-decoration:none;">WATCH</a></td><td style="padding:0;"><a href="{VIDEO}" target="_blank" style="text-decoration:none;"><img src="img/watch-{V}.png" width="18" height="18" alt="" style="display:block;width:18px;height:18px;border:0;"></a></td></tr></table>'
    # phone: WATCH gets its own row, side by side it is too wide for readers with large text
    go = f'</tr><tr><td align="right" style="padding:8px 0 0;">{go}</td>' if big else f'<td width="96" align="right" valign="bottom" style="width:96px;padding:0;">{go}</td>'
    return f'''<div style="padding:0 {pad}px;text-align:left;">
        {pic(f"{k}-ythead-{MH if k == 'm' else DY}.png", w, "Watch on YouTube", VIDEO)}
        <div style="border:1px solid #D3E4FE;border-radius:20px;">
          {art(k, "video", w, VIDEO, "border-radius:19px 19px 0 0;")}
          <div style="padding:16px 10px 18px;">
            <p style="margin:0 0 6px;{F}font-size:{t}px;line-height:{t + 7}px;font-weight:bold;color:{NAVY};"><a href="{VIDEO}" target="_blank" style="color:{NAVY};text-decoration:none;">Your Next New Year&rsquo;s Eve Needs to Be Here: 10 Bucket List Spots</a></p>
            {T0}<tr><td valign="top" style="padding:0;{F}font-size:{c}px;line-height:{c + 8}px;color:{GREY};text-align:left;">Ten iconic places that turn midnight into a spectacle.</td>
            {go}</tr></table>
          </div>
        </div>
      </div>'''
def friend(fs): return f'<p style="margin:0;padding:26px 16px 0;{F}font-size:{fs}px;line-height:{fs + 9}px;font-weight:bold;color:{NAVY};text-align:center;">Got This From A Friend? Lucky Them, And Now Lucky You.<br>Subscribe To The <a href="{site("/magazine")}" target="_blank" style="color:{PINK};text-decoration:none;">TRVLER.co Magazine &rarr;</a></p>'

ytcard = f'<div style="padding:0 8px;">{pic(f"m-ythead-{MH}.png", 524, "Watch on YouTube", VIDEO)}{pic(f"m-ytcard-v4.jpg", 524, "Your Next New Year&rsquo;s Eve Needs to Be Here: 10 Bucket List Spots. Ten iconic places that turn midnight into a spectacle. Watch", VIDEO, "border-radius:20px;")}</div>'
phone = '\n'.join(['<div style="padding:0 8px;">' + art('m', 'hero', 524, site(), 'border-radius:24px;') + '</div>', gap(16), art('m', 'welcome', 540), gap(16), *[card_m(s, i) for i, s in enumerate(STORIES)],
    art('m', 'reels', 540, YT + '/shorts'), gap(16), ytcard, gap(18),
    art('m', 'subscribe', 540, YT + '?sub_confirmation=1'), gap(18), art('m', 'discover', 540, site('/blog')), gap(22), pic(f'm-friend-{V}.png', 540, 'Got This From A Friend? Lucky Them, And Now Lucky You. Subscribe To The TRVLER.co Magazine', site('/magazine'))])
desk = '\n'.join([art('d', 'hero', 900, site(), 'border-radius:18px 18px 0 0;'), gap(18), art('d', 'welcome', 900), gap(14), *[card_d(s, i) for i, s in enumerate(STORIES)], gap(14),
    art('d', 'reels', 900, YT + '/shorts'), gap(24), video('d', 866, 17, False), gap(18),
    art('d', 'subscribe', 900, YT + '?sub_confirmation=1'), gap(18), art('d', 'discover', 900, site('/blog')), friend(17)])

icons = ''.join(f'<td style="padding:0 7px;"><a href="{u}" target="_blank" style="text-decoration:none;"><img src="img/social-{n}.png" width="40" height="40" alt="{a}" style="display:block;width:40px;height:40px;border:0;"></a></td>' for n, a, u in SOCIAL)
legal = [f'<a href="{site(p)}" target="_blank" style="color:{NAVY};text-decoration:underline;">{t}</a>' for t, p in
         (('Privacy&nbsp;Policy', '/privacy-policy'), ('Terms&nbsp;of&nbsp;Use', '/terms-and-conditions'), ('Contact&nbsp;Us', '/contact'))]
A = 'font-family:Arial,Helvetica,sans-serif;'
# Disclaimer: word for word the welcome email's (Sir, 31 Dec). Phone = picture from tools/legal.mjs
ABOUT = 'The {} Magazine is a newly launched, independent Canadian travel-media publication aspiring to inspire travellers to discover extraordinary destinations, experience different cultures and see more of the world through original stories, videos and travel ideas.'
WHY = 'You&rsquo;re receiving this email because you subscribed to The Trvler.co Magazine or requested updates from {}. Travel information may change, so please confirm important details with the relevant official provider before making plans.'
LEGAL = (ABOUT + ' ' + WHY).replace('{}', 'Trvler.co')
HOMELINK = f'<a href="{site("")}" target="_blank" style="color:#6B7280;text-decoration:underline;">Trvler.co</a>'
legal_m = ''.join(f'<a href="{site(p)}" target="_blank" style="display:inline-block;padding:0 6px;text-decoration:none;"><img src="img/m-link-{k}-{V}.png" width="{w}" alt="{t}" style="display:block;width:{w}px;height:auto;border:0;{ALT_CSS}"></a>' for k, w, t, p in
                  (('privacy', 96, 'Privacy Policy', '/privacy-policy'), ('terms', 90, 'Terms of Use', '/terms-and-conditions'), ('contact', 76, 'Contact Us', '/contact')))
HIDE = 'display:none;max-height:0;overflow:hidden;mso-hide:all;'
html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<meta name="x-apple-disable-message-reformatting">
<meta name="color-scheme" content="light">
<meta name="supported-color-schemes" content="light">
<title>The TRVLER.co Magazine - Edition No. 02</title>
<style>
  img{{-ms-interpolation-mode:bicubic}}
  /* The phone block is the default. The desktop block shows from 600px. */
  @media only screen and (min-width:600px){{
    .dsk{{display:block!important;max-height:none!important;overflow:visible!important}}
    .mob{{display:none!important;max-height:0!important;overflow:hidden!important}}
  }}
</style>
</head>
<body style="margin:0 auto;padding:0;max-width:670px;background:#FFFFFF;">
  <div style="display:none;max-height:0;overflow:hidden;opacity:0;mso-hide:all;">{PREVIEW}</div>
  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="width:100%;border-collapse:collapse;background:#FFFFFF;">
    <tr><td align="center" style="padding:14px 0 12px;">
      <a href="{site()}" target="_blank" style="text-decoration:none;"><img src="img/logo.png" width="108" alt="TRVLER.CO" style="display:block;width:108px;height:auto;border:0;"></a>
    </td></tr>
    <tr><td align="center" style="padding:0;">
      <!-- PHONE (default) -->
      <div class="mob" style="max-width:540px;margin:0 auto;">
{phone}
      </div>
      <!-- DESKTOP + TABLET (600px and up) -->
      <!--[if !mso]><!--><div class="dsk" style="{HIDE}"><div style="max-width:900px;margin:0 auto;">
{desk}
      </div></div><!--<![endif]-->
    </td></tr>
    <tr><td align="center" style="padding:24px 0 0;">
      <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>{icons}</tr></table>
    </td></tr>
    <tr><td align="center" style="padding:30px 8px;">
      <div style="max-width:620px;margin:0 auto;">
        <div class="mob"><img src="img/m-legal-v2.png" width="400" alt="{LEGAL}" style="display:block;width:100%;max-width:400px;height:auto;border:0;margin:0 auto 8px;{ALT_CSS}"><div style="font-size:0;line-height:0;text-align:center;">{legal_m}</div></div>
        <div class="dsk" style="{HIDE}"><p style="margin:0;{A}font-size:14px;line-height:22px;color:#6B7280;text-align:center;">{ABOUT.replace("{}", HOMELINK)}</p><p style="margin:12px 0 0;{A}font-size:14px;line-height:22px;color:#6B7280;text-align:center;">{WHY.replace("{}", HOMELINK)}</p><p style="margin:12px 0 0;{A}font-size:14px;line-height:22px;text-align:center;">{"&nbsp;&nbsp;&bull;&nbsp; ".join(legal)}</p></div>
      </div>
    </td></tr>
  </table>
</body>
</html>
'''
if VIDEO.endswith('/videos'): html = html.replace('<!-- PHONE (default) -->', '<!-- PHONE (default) --><!-- TODO-VIDEO-LINK -->')
# beehiiv puts its own CSS on <p> (extra space) and <a> (italic, blue): use <div> and force the link look
def para(m):
    st = re.sub(r'margin:(\d+(?:px)?) 0 (\d+(?:px)?);', r'margin:0;padding:\1 0 \2;', m.group(1))
    st = re.sub(r'margin:(\d+px) 0 0;', r'margin:0;padding:\1 0 0;', st)
    return f'<div style="{st}">'
html = re.sub(r'<p style="([^"]*)">', para, html).replace('</p>', '</div>')
def look(m):
    st = re.sub(r'(color:#\w+|text-decoration:\w+);', r'\1!important;', m.group(2))
    return f'{m.group(1)}style="{st}font-style:normal!important;"'
html = re.sub(r'(<a [^>]*?)style="([^"]*color:#[^"]*)"', look, html)
(root / 'index.html').write_text(html)
