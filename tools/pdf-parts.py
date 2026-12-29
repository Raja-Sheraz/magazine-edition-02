# Takes the decorations (vectors) out of the Figma PDF export and writes one SVG per part.
# usage: python -I tools/pdf-parts.py design.pdf outdir     (positions = Figma frame, page offset OX/OY)
import sys, pathlib, pymupdf
OX, OY = 17, 0
PARTS = {  # name: x0, y0, x1, y1 in the Figma frame
    'garland': (14, 138, 1259, 240), 'stamp': (897, 232, 1267, 521), 'badge': (86, 296, 234, 475),
    'bunting': (78, 3632, 708, 3774), 'path-plane': (40, 3880, 292, 3998), 'white-plane': (880, 2684, 958, 2762)}
hx = lambda c: '#%02x%02x%02x' % tuple(round(v * 255) for v in c)
def d(items, x, y):
    out, last = [], None
    P = lambda p: f'{p.x - x:.2f} {p.y - y:.2f}'
    for it in items:
        if it[0] in 'lc':
            if last is None or abs(last.x - it[1].x) + abs(last.y - it[1].y) > .01: out.append('M' + P(it[1]))
            out.append('L' + P(it[2]) if it[0] == 'l' else 'C' + ' '.join(P(p) for p in it[2:5])); last = it[-1]
        elif it[0] == 're': r = it[1]; out.append(f'M{r.x0-x:.2f} {r.y0-y:.2f}H{r.x1-x:.2f}V{r.y1-y:.2f}H{r.x0-x:.2f}Z'); last = None
        elif it[0] == 'qu': q = it[1]; out.append('M' + P(q.ul) + 'L' + P(q.ur) + 'L' + P(q.lr) + 'L' + P(q.ll) + 'Z'); last = None
    return ''.join(out)
if __name__ == '__main__':
    page = pymupdf.open(sys.argv[1])[0]; out = pathlib.Path(sys.argv[2]); dr = page.get_drawings()
    for name, (a, b, c, e) in PARTS.items():
        x, y = a + OX, b + OY; s = []
        for g in dr:
            r = g['rect']
            if r.x0 < x - (120 if name == 'path-plane' else 0) or r.y0 < y or r.x1 > c + OX or r.y1 > e + OY: continue
            if name == 'path-plane' and hx(g.get('fill') or g.get('color') or (1, 1, 1)) != '#f53685': continue
            if name == 'stamp' and r.x0 > 1235 + OX: continue  # loose confetti beside the stamp
            at = f'fill="{hx(g["fill"])}" fill-opacity="{g["fill_opacity"] or 1:.2f}" fill-rule="{"evenodd" if g["even_odd"] else "nonzero"}"' if g.get('fill') else 'fill="none"'
            if g.get('color'):
                at += f' stroke="{hx(g["color"])}" stroke-opacity="{g["stroke_opacity"] or 1:.2f}" stroke-width="{g["width"]:.2f}"'
                if g['dashes'] and g['dashes'] != '[] 0': at += f' stroke-dasharray="{g["dashes"].split("]")[0][1:].strip()}" stroke-linecap="round"'
            s.append(f'<path {at} d="{d(g["items"], x, y)}"/>')
        (out / f'{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {c-a} {e-b}" width="{c-a}" height="{e-b}">' + ''.join(s) + '</svg>')
        print(name, len(s))
