"""Draws the four project illustrations. Run: python3 scripts/scenes.py"""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "assets"
EM, INK, MUTE, LINE, CARD, BG = "#ff7a2f", "#e8edf3", "#8d9bad", "#2f3b4b", "#1a2330", "#101720"

def scene(name, title, body, css=""):
    (OUT / f"{name}.svg").write_text(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 220" width="400" height="220" role="img">
<title>{title}</title>
<style>
text{{font:500 13px -apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif;fill:{INK}}}
.s{{fill:{MUTE}}}.k{{fill:#101720;font-weight:600}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<clipPath id="c"><rect width="400" height="220" rx="10"/></clipPath>
<g clip-path="url(#c)"><rect width="400" height="220" fill="{BG}"/>
{body}
</g></svg>''')

def lines(x, y, widths, gap=11, color=LINE):
    return "".join(f'<rect x="{x}" y="{y+i*gap}" width="{w}" height="4" rx="2" fill="{color}"/>' for i, w in enumerate(widths))

# ARGUS: the wearer's view down a corridor
bars = "".join(f'<rect class="w" style="animation-delay:{-(i*37%90)/100:.2f}s" x="{34+i*6}" y="{189-h/2}" width="3" height="{h}" rx="1.5" fill="{EM}"/>'
               for i, h in enumerate([8, 14, 20, 12, 18, 9, 15]))
scene("argus", "A corridor seen through the glasses, with a door and a chair recognised", f'''
<path d="M0 0H400L250 62H150Z" fill="#151e2a"/><path d="M0 220H400L250 128H150Z" fill="#1b2634"/>
<path d="M0 0L150 62V128L0 220Z" fill="#121a25"/><path d="M400 0L250 62V128L400 220Z" fill="#121a25"/>
<rect x="150" y="62" width="100" height="66" fill="#223042"/>
<path d="M0 0L150 62M400 0L250 62M0 220L150 128M400 220L250 128" stroke="{LINE}"/>
<path d="M186 128V76H214V128Z" fill="#3b4d64"/><circle cx="209" cy="104" r="1.6" fill="{INK}"/>
<path d="M283 126V162M307 126V162M293 118V148M316 118V152" stroke="#6b7a8d" stroke-width="3.500" stroke-linecap="round"/>
<path d="M293 80H317V116H293Z" fill="#7f8ea1"/><path d="M293 115H318L309 128H281Z" fill="#a9b5c3"/>
<g class="b"><rect x="178" y="69" width="44" height="64" rx="3" fill="none" stroke="{EM}" stroke-width="2"/><rect x="178" y="49" width="44" height="20" rx="3" fill="{EM}"/><text class="k" x="200" y="63.500" text-anchor="middle">door</text></g>
<g class="b" style="animation-delay:.5s"><rect x="272" y="72" width="54" height="97" rx="3" fill="none" stroke="{EM}" stroke-width="2"/><rect x="272" y="52" width="54" height="20" rx="3" fill="{EM}"/><text class="k" x="299" y="66.500" text-anchor="middle">chair</text></g>
<rect x="18" y="172" width="246" height="34" rx="17" fill="#0a0f16" fill-opacity=".92"/>{bars}
<text x="86" y="193.500">What's in front of me?</text>''',
'''.b{animation:lock 6s ease-out infinite both}@keyframes lock{0%{opacity:0}6%,92%{opacity:1}100%{opacity:0}}
.w{transform-box:fill-box;transform-origin:center;animation:wave .9s ease-in-out infinite alternate}@keyframes wave{from{transform:scaleY(.35)}}''')

# Braille printer: page in, embossed sheet out
CELLS = dict(e="15", f="124", i="24", l="123", n="1345", o="135", p="1234", r="1235", t="2345", u="136", y="13456")
rows = [(230 + c * 20 + (int(d) - 1) // 3 * 7, 126 + r * 24 + (int(d) - 1) % 3 * 7)
        for r, word in enumerate(["print", "you", "feel"]) for c, ch in enumerate(word) for d in CELLS[ch]]
dots = "".join(f'<circle cx="{x}" cy="{y}" r="2.100"/>' for x, y in rows)
scene("braille-printer", "A printed page becoming an embossed Braille sheet", f'''
<rect x="38" y="44" width="104" height="132" rx="4" fill="{INK}"/>{lines(52, 60, [48], color="#101720")}{lines(52, 78, [76, 70, 76, 62, 76, 72, 40], 12, "#a9b5c3")}
<path d="M158 110H190M182 102L190 110L182 118" fill="none" stroke="{EM}" stroke-width="2.500" stroke-linecap="round" stroke-linejoin="round"/>
<rect x="216" y="84" width="136" height="116" rx="3" fill="{INK}"/><g fill="#4b5a6d">{dots}</g>
<rect x="204" y="44" width="160" height="62" rx="8" fill="#2a3747"/><rect x="204" y="96" width="160" height="10" rx="4" fill="#1a2330"/>
<rect x="220" y="68" width="128" height="4" rx="2" fill="#101720"/>
<g class="h"><rect x="220" y="58" width="26" height="24" rx="4" fill="{EM}"/><rect x="230" y="82" width="6" height="8" rx="1" fill="{EM}"/></g>''',
'''.h{animation:rail 2.6s ease-in-out infinite alternate}@keyframes rail{to{transform:translateX(102px)}}''')

# PangoChain: each version sealed to the one before it
docs = links = ""
for i, (h, label) in enumerate([("9f2c", "Filed"), ("41ab", "Amended"), ("c07e", "Signed")]):
    x = 26 + i * 124
    docs += f'''<rect x="{x}" y="36" width="100" height="148" rx="6" fill="{CARD}" stroke="{LINE}"/><text x="{x+14}" y="60">{label}</text>{lines(x+14, 76, [72, 60, 72, 44])}
<path d="M{x} 144H{x+100}" stroke="{LINE}"/><text class="s" x="{x+14}" y="169">{h}</text>
<g class="v" style="animation-delay:{i*.6}s"><circle cx="{x+80}" cy="164" r="9" fill="{EM}"/><path d="M{x+76} 164L{x+79} 167.500L{x+84.500} 161" fill="none" stroke="#101720" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>'''
    if i < 2: links += f'<path d="M{x+100} 164H{x+124}" stroke="{EM}" stroke-width="2"/><circle cx="{x+100}" cy="164" r="3" fill="{EM}"/><circle cx="{x+124}" cy="164" r="3" fill="{EM}"/>'
scene("pangochain", "Three versions of a legal document, each verified and linked to the last", docs + links,
'''.v{transform-box:fill-box;transform-origin:center;animation:seal 6s ease-out infinite both}@keyframes seal{0%{opacity:0;transform:scale(.6)}5%,92%{opacity:1;transform:none}100%{opacity:0}}''')

# ShareStrength: a request, and the helper who takes it
scene("sharestrength", "A request for help accepted by a helper", f'''
<rect x="28" y="34" width="250" height="66" rx="10" fill="{CARD}" stroke="{LINE}"/>
<text x="46" y="62" style="font-size:15px;font-weight:600">Help getting to the clinic</text><text class="s" x="46" y="82">Tomorrow, 10:00 am</text>
<path d="M60 100V145Q60 153 68 153H108" fill="none" stroke="{EM}" stroke-width="2"/>
<g class="a"><rect x="108" y="122" width="264" height="70" rx="10" fill="{CARD}" stroke="{EM}" stroke-width="1.500"/>
<circle cx="142" cy="157" r="18" fill="#33445a"/><circle cx="142" cy="152" r="6" fill="{INK}"/><path d="M131 168a11 9 0 0 1 22 0Z" fill="{INK}"/>
<text x="172" y="153" style="font-size:15px;font-weight:600">HelpMate</text><text class="s" x="172" y="172">Verified</text>
<rect x="272" y="143" width="84" height="28" rx="14" fill="{EM}"/><text class="k" x="314" y="161.500" text-anchor="middle">Accepted</text></g>''',
'''.a{animation:in 7s cubic-bezier(.2,.8,.2,1) infinite both}@keyframes in{0%{opacity:0;transform:translateY(10px)}8%,94%{opacity:1;transform:none}100%{opacity:0}}''')
