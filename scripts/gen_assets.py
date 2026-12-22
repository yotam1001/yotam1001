"""Generate animated SVG components for the GitHub profile README."""
import math, random, sys, os
from html import escape as E

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)
random.seed(7)

MONO = "'JetBrains Mono','Cascadia Code','SF Mono',Consolas,'Liberation Mono',monospace"
SANS = "'Segoe UI','Inter',system-ui,-apple-system,'Helvetica Neue',Arial,sans-serif"
BG, PANEL, PANEL2, LINE = "#0a0d13", "#10151e", "#161c28", "#232b3a"
TXT, MUTE, DIM = "#e8ecf2", "#9aa4b2", "#5d6778"
PINK, AMBER, CYAN, GREEN, PURPLE, RED = "#ff4f8b", "#ffb547", "#5ec8ff", "#3fd68b", "#a877ff", "#ff6b6b"

def save(name, w, h, body, label=""):
    aria = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true"'
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" {aria}>\n{body}\n</svg>\n'
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(svg)

def card_bg(w, h, extra_defs="", glow1=PINK, glow2=CYAN):
    return f'''<defs>
  <pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#1c2330"/></pattern>
  <radialGradient id="g1" cx="0.92" cy="0.05" r="0.6"><stop offset="0" stop-color="{glow1}" stop-opacity="0.20"/><stop offset="1" stop-color="{glow1}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2" cx="0.02" cy="1" r="0.6"><stop offset="0" stop-color="{glow2}" stop-opacity="0.13"/><stop offset="1" stop-color="{glow2}" stop-opacity="0"/></radialGradient>
  <clipPath id="cardclip"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  {extra_defs}
</defs>
<g clip-path="url(#cardclip)">
<rect width="{w}" height="{h}" fill="{BG}"/>
<rect width="{w}" height="{h}" fill="url(#dots)"/>
<rect width="{w}" height="{h}" fill="url(#g1)"/>
<rect width="{w}" height="{h}" fill="url(#g2)"/>
</g>
<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{LINE}"/>'''

def t(x, y, s, size=15, fill=TXT, font=MONO, weight=400, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{E(s)}</text>'

def appear(begin, dur=0.25):
    return f'<animate attributeName="opacity" from="0" to="1" begin="{begin:.2f}s" dur="{dur}s" fill="freeze"/>'

def chip(x, y, label, color, size=12):
    w = len(label) * size * 0.62 + 20
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{color}" fill-opacity="0.12" stroke="{color}" stroke-opacity="0.45"/>'
            + t(x + 10, y + 16.5, label, size, color)), w

def chips(x, y, labels, color, gap=8):
    out = ""
    for l in labels:
        s, w = chip(x, y, l, color)
        out += s
        x += w + gap
    return out

class Typer:
    """Terminal lines that type themselves out, with a moving cursor."""
    def __init__(self, x, cw=9.0, size=15, speed=0.055, t0=0.5, pfx="tc"):
        self.pfx = pfx
        self.x, self.cw, self.size, self.speed, self.t = x, cw, size, speed, t0
        self.out = []
        self.n = 0

    def cmd(self, y, prompt, text, prompt_color=PINK, color=TXT, pw=None):
        pw = pw if pw is not None else len(prompt) * self.cw + self.cw
        begin = self.t
        self.out.append(f'<g opacity="0">{appear(begin, 0.01)}{t(self.x, y, prompt, self.size, prompt_color, weight=700)}</g>')
        x = self.x + pw
        W = len(text) * self.cw
        dur = max(len(text) * self.speed, 0.05)
        cid = f"{self.pfx}{self.n}"; self.n += 1
        steps = ";".join(f"{i*self.cw:.1f}" for i in range(len(text) + 1))
        self.out.append(f'<clipPath id="{cid}"><rect x="{x}" y="{y-self.size}" width="0" height="{self.size+8}">'
                        f'<animate attributeName="width" values="{steps}" calcMode="discrete" begin="{begin+0.15:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
        self.out.append(f'<g clip-path="url(#{cid})">{t(x, y, text, self.size, color, extra=f"textLength={chr(34)}{W:.1f}{chr(34)} lengthAdjust={chr(34)}spacingAndGlyphs{chr(34)}")}</g>')
        # cursor that follows the typing, then disappears
        xs = ";".join(f"{x+i*self.cw:.1f}" for i in range(len(text) + 1))
        self.out.append(f'<rect x="{x}" y="{y-self.size+2}" width="{self.cw:.1f}" height="{self.size+2}" fill="{PINK}" opacity="0">'
                        f'<set attributeName="opacity" to="0.85" begin="{begin:.2f}s"/>'
                        f'<animate attributeName="x" values="{xs}" calcMode="discrete" begin="{begin+0.15:.2f}s" dur="{dur:.2f}s" fill="freeze"/>'
                        f'<set attributeName="opacity" to="0" begin="{begin+0.15+dur+0.15:.2f}s"/></rect>')
        self.t = begin + 0.15 + dur + 0.3

    def output(self, y, parts, pause=0.35):
        """parts: list of (text, color); written instantly."""
        x = self.x
        g = ""
        for s, c in parts:
            g += t(x, y, s, self.size, c, extra=f'xml:space="preserve" textLength="{len(s)*self.cw:.1f}" lengthAdjust="spacingAndGlyphs"')
            x += len(s) * self.cw
        self.out.append(f'<g opacity="0">{appear(self.t, 0.2)}{g}</g>')
        self.t += pause

    def final_prompt(self, y, prompt):
        pw = len(prompt) * self.cw + self.cw
        self.out.append(f'<g opacity="0">{appear(self.t, 0.01)}{t(self.x, y, prompt, self.size, PINK, weight=700)}'
                        f'<rect x="{self.x+pw}" y="{y-self.size+2}" width="{self.cw}" height="{self.size+2}" fill="{PINK}">'
                        f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;0.5;0.5;1" dur="1.1s" repeatCount="indefinite"/></rect></g>')

    def svg(self):
        return "\n".join(self.out)

def eq_bars(x0, base, n, bw, gap, hmin, hmax, grad, opacity=1.0, seed=1):
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        # envelope so the middle is taller
        env = 0.45 + 0.55 * math.sin(math.pi * (i + 0.5) / n)
        hs = [hmin + (hmax - hmin) * env * rnd.uniform(0.15, 1.0) for _ in range(6)]
        hs.append(hs[0])
        vals_h = ";".join(f"{h:.0f}" for h in hs)
        vals_y = ";".join(f"{base-h:.0f}" for h in hs)
        dur = rnd.uniform(1.1, 2.2)
        x = x0 + i * (bw + gap)
        out += (f'<rect x="{x:.1f}" y="{base-hs[0]:.0f}" width="{bw}" height="{hs[0]:.0f}" rx="{bw/2:.1f}" fill="url(#{grad})" opacity="{opacity}">'
                f'<animate attributeName="height" values="{vals_h}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="{vals_y}" dur="{dur:.2f}s" repeatCount="indefinite"/></rect>')
    return out

EQ_GRAD = f'<linearGradient id="eq" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{AMBER}"/></linearGradient>'

# ---------------------------------------------------------------- header
def header():
    W, H = 1200, 470
    defs = EQ_GRAD + f'''<linearGradient id="name" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
    <stop offset="0" stop-color="{PINK}"/><stop offset="0.5" stop-color="{AMBER}"/><stop offset="1" stop-color="{PINK}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="-1 0;0 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient>
  <linearGradient id="nameS" spreadMethod="repeat" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{PINK}"/><stop offset="0.5" stop-color="{AMBER}"/><stop offset="1" stop-color="{PINK}"/>
    <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0" dur="6s" repeatCount="indefinite"/>
  </linearGradient>'''
    b = card_bg(W, H, defs)
    # status line
    b += (f'<circle cx="52" cy="50" r="5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>'
          + t(66, 55, "github.com/yotam1001", 14, MUTE))
    b += t(1148, 55, "student developer · israel".upper(), 12, DIM, extra='text-anchor="end" letter-spacing="2"') if False else ""
    # name
    b += f'<text x="44" y="136" font-family="{SANS}" font-size="84" font-weight="800" letter-spacing="-2" fill="{TXT}">Yotam <tspan fill="url(#nameS)">Moshe</tspan></text>'
    b += t(48, 176, "Native apps, careful tools, and the occasional counterexample.", 21, MUTE, SANS)

    # terminal
    tx, ty, tw, th = 44, 206, 640, 232
    b += (f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
          f'<path d="M{tx} {ty+32} h{tw}" stroke="{LINE}"/>'
          f'<circle cx="{tx+20}" cy="{ty+16}" r="5.5" fill="#ff5f57"/><circle cx="{tx+38}" cy="{ty+16}" r="5.5" fill="#febc2e"/><circle cx="{tx+56}" cy="{ty+16}" r="5.5" fill="#28c840"/>'
          + t(tx + tw / 2, ty + 21, "~/yotam — zsh", 12, DIM, extra='text-anchor="middle"'))
    ty_ = Typer(tx + 20, cw=9.0, size=15, speed=0.05, t0=0.6)
    y = ty + 62
    ty_.cmd(y, "❯", "whoami"); y += 24
    ty_.output(y, [("student developer", TXT), (" · ", DIM), ("rust", AMBER), (" · ", DIM), ("python", CYAN), (" · ", DIM), ("c#", PURPLE)]); y += 32
    ty_.cmd(y, "❯", "ls ~/shipped"); y += 24
    ty_.output(y, [("tide/  ", PINK), ("fireplace/  ", AMBER), ("grove/  ", GREEN), ("git-impact/  ", CYAN), ("sumi/", PURPLE)]); y += 32
    ty_.cmd(y, "❯", "cat now.txt"); y += 24
    ty_.output(y, [("disproving 1993 conjectures, shipping Tide", TXT)])
    b += ty_.svg()

    # now playing panel
    px, py, pw, ph = 712, 206, 444, 232
    b += f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
    b += t(px + 22, py + 32, "NOW PLAYING IN", 11, DIM, extra='letter-spacing="2.5"')
    b += t(px + 22, py + 60, "Tide", 26, TXT, SANS, 800)
    b += t(px + 86, py + 60, "native YouTube Music, in Rust", 14, MUTE, SANS)
    b += eq_bars(px + 24, py + 170, 36, 7, 4.5, 6, 92, "eq", seed=3)
    # progress
    b += (f'<rect x="{px+22}" y="{py+192}" width="{pw-44}" height="4" rx="2" fill="{LINE}"/>'
          f'<rect x="{px+22}" y="{py+192}" width="0" height="4" rx="2" fill="{PINK}"><animate attributeName="width" values="0;{pw-44}" dur="40s" repeatCount="indefinite"/></rect>'
          + t(px + 22, py + 218, "karaoke lyrics · mini player · Jams", 12, DIM))
    save("header.svg", W, H, b, "Yotam Moshe. Native apps, careful tools, and the occasional counterexample.")

# ---------------------------------------------------------------- stats
def stats():
    W, H = 1200, 128
    b = card_bg(W, H, glow1=AMBER, glow2=PINK)
    items = [(49, "", "Tide releases", PINK), (1700, "+", "downloads", AMBER), (5, "", "merged upstream PRs", GREEN), (2, "", "1993 conjectures disproved", CYAN)]
    cw = W / 4
    for i, (n, suf, label, col) in enumerate(items):
        cx = cw * i + cw / 2
        frames = 12
        vals = [round(n * (1 - (1 - k / frames) ** 3)) for k in range(frames + 1)]
        start = 0.3 + i * 0.15
        for k, v in enumerate(vals):
            s = f"{v:,}" + (suf if k == frames else "")
            tb = start + k * 0.07
            if k < frames:
                anim = f'<set attributeName="opacity" to="1" begin="{tb:.2f}s"/><set attributeName="opacity" to="0" begin="{tb+0.07:.2f}s"/>'
            else:
                anim = f'<set attributeName="opacity" to="1" begin="{tb:.2f}s"/>'
            b += f'<g opacity="0">{anim}{t(cx, 70, s, 42, col, SANS, 800, "text-anchor=" + chr(34) + "middle" + chr(34))}</g>'
        b += t(cx, 100, label, 14, MUTE, SANS, extra='text-anchor="middle"')
        if i:
            b += f'<path d="M{cw*i} 28 v72" stroke="{LINE}"/>'
    save("stats.svg", W, H, b, "49 Tide releases, 1,700+ downloads, 5 merged upstream PRs, 2 conjectures from 1993 disproved")

# ---------------------------------------------------------------- Tide banner
TIDE_STARS = 22

def tide():
    W, H = 1200, 330
    defs = EQ_GRAD + f'''<linearGradient id="art" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="#6a2cff"/></linearGradient>
    <linearGradient id="sweep" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'''
    b = card_bg(W, H, defs, glow1=PINK, glow2="#6a2cff")
    b += t(48, 62, "FEATURED · RUST + SLINT", 12, PINK, extra='letter-spacing="2.5"')
    b += t(46, 122, "Tide", 64, TXT, SANS, 800, 'letter-spacing="-2"')
    b += t(48, 160, "A native YouTube Music player for Windows and macOS.", 18, MUTE, SANS)
    b += t(48, 186, "No browser running in the background. Light enough to keep open while gaming.", 15, DIM, SANS)
    b += chips(48, 210, ["karaoke lyrics", "mini player", "bit-perfect", "crossfade", "Jams"], PINK)
    # star row: a twinkling star and the GitHub star count
    star = "M0 -10 L2.9 -3.1 L10 -3.1 L4.3 1.2 L6.2 8.1 L0 4 L-6.2 8.1 L-4.3 1.2 L-10 -3.1 L-2.9 -3.1 Z"
    b += (f'<g transform="translate(60 262)"><path d="{star}" fill="{AMBER}">'
          f'<animateTransform attributeName="transform" type="scale" values="1;1.25;1" dur="2.4s" repeatCount="indefinite"/>'
          f'<animate attributeName="opacity" values="1;0.6;1" dur="2.4s" repeatCount="indefinite"/></path></g>')
    b += f'<text x="80" y="268" font-family="{SANS}" font-size="17" font-weight="700" fill="{TXT}">{TIDE_STARS} stars <tspan font-weight="400" fill="{MUTE}">on GitHub</tspan></text>'
    rnd = random.Random(9)
    for i in range(7):
        sx, sy, d = 268 + i * 20 + rnd.uniform(-4, 4), 262 + rnd.uniform(-6, 4), rnd.uniform(1.6, 3.2)
        b += (f'<g transform="translate({sx:.0f} {sy:.0f}) scale(0.45)"><path d="{star}" fill="{AMBER}" opacity="0.2">'
              f'<animate attributeName="opacity" values="0.15;0.9;0.15" dur="{d:.1f}s" begin="{i*0.35:.2f}s" repeatCount="indefinite"/></path></g>')
    b += t(48, 302, "49 releases  ·  1,700+ downloads  ·  on winget  ·  no analytics", 14, MUTE)
    # player widget
    x0, y0 = 700, 40
    b += f'<rect x="{x0}" y="{y0}" width="456" height="250" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    # spinning vinyl
    cx, cy = x0 + 82, y0 + 80
    rings = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2a3140" stroke-width="1"/>' for r in (30, 36, 42, 48))
    b += (f'<circle cx="{cx}" cy="{cy}" r="56" fill="#0b0e14"/>{rings}'
          f'<circle cx="{cx}" cy="{cy}" r="20" fill="url(#art)"/><circle cx="{cx}" cy="{cy}" r="3" fill="{BG}"/>'
          f'<path d="M{cx} {cy-56} A56 56 0 0 1 {cx+40} {cy-39}" stroke="#ffffff" stroke-opacity="0.25" stroke-width="3" fill="none">'
          f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="3s" repeatCount="indefinite"/></path>')
    b += t(x0 + 158, y0 + 62, "Now playing", 12, DIM, extra='letter-spacing="1"')
    b += t(x0 + 158, y0 + 88, "Low Tide (Live)", 20, TXT, SANS, 700)
    b += t(x0 + 158, y0 + 110, "word-by-word lyrics", 13, MUTE, SANS)
    # karaoke lines
    words = ["every", "word", "lights", "up", "as", "it's", "sung"]
    period = 6.0
    spans = ""
    for i, w in enumerate(words):
        start = i / (len(words) + 2)
        end = min(start + 0.06, 1)
        spans += (f'<tspan fill="#3a4254">{E(w)}<animate attributeName="fill" values="#3a4254;#3a4254;{PINK};{PINK};#3a4254" '
                  f'keyTimes="0;{start:.3f};{end:.3f};0.9;1" dur="{period}s" repeatCount="indefinite"/></tspan> ')
    b += f'<text x="{x0+30}" y="{y0+176}" font-family="{SANS}" font-size="24" font-weight="700" xml:space="preserve">{spans.strip()}</text>'
    b += eq_bars(x0 + 30, y0 + 226, 44, 5, 4.4, 3, 26, "eq", opacity=0.85, seed=11)
    save("tide.svg", W, H, b, "Tide: a native YouTube Music player for Windows and macOS, written in Rust. 22 stars, 49 releases, 1,700+ downloads, on winget.")

# ---------------------------------------------------------------- Fireplace banner
def fireplace():
    W, H = 1200, 330
    defs = f'''<radialGradient id="ember" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#ffd27a"/><stop offset="1" stop-color="{AMBER}" stop-opacity="0"/></radialGradient>
    <linearGradient id="fireglow" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#ff7a2f" stop-opacity="0.35"/><stop offset="1" stop-color="#ff7a2f" stop-opacity="0"/></linearGradient>'''
    for i, (a, c) in enumerate([("#ff7a2f", "#7a1f3d"), ("#2f7aff", "#1b2a55"), ("#3fd68b", "#14382a"), ("#a877ff", "#2b1a4a"), ("#ffb547", "#4a2e10"), ("#5ec8ff", "#123247")]):
        defs += f'<linearGradient id="cv{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
    b = card_bg(W, H, defs, glow1=AMBER, glow2="#ff7a2f")
    b += f'<rect x="0" y="180" width="{W}" height="150" fill="url(#fireglow)" clip-path="url(#cardclip)"/>'
    # embers
    rnd = random.Random(5)
    for _ in range(34):
        x = rnd.uniform(20, 1180); r = rnd.uniform(1.2, 3.2); d = rnd.uniform(4, 9); delay = rnd.uniform(0, 9)
        drift = rnd.uniform(-40, 40)
        b += (f'<circle cx="{x:.0f}" cy="340" r="{r:.1f}" fill="url(#ember)" opacity="0">'
              f'<animate attributeName="cy" values="340;120" dur="{d:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/>'
              f'<animate attributeName="cx" values="{x:.0f};{x+drift:.0f}" dur="{d:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/>'
              f'<animate attributeName="opacity" values="0;1;0.8;0" keyTimes="0;0.15;0.6;1" dur="{d:.1f}s" begin="{delay:.1f}s" repeatCount="indefinite"/></circle>')
    # library mock on the left this time
    x0, y0 = 44, 40
    b += f'<rect x="{x0}" y="{y0}" width="456" height="250" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    b += f'<rect x="{x0}" y="{y0}" width="110" height="250" rx="14" fill="{PANEL2}"/><rect x="{x0+96}" y="{y0}" width="14" height="250" fill="{PANEL2}"/>'
    for i, l in enumerate(["Library", "Recent", "Backups", "Settings"]):
        col = AMBER if i == 0 else DIM
        b += t(x0 + 20, y0 + 40 + i * 30, l, 13, col, SANS, 600 if i == 0 else 400)
    for i in range(6):
        cx_ = x0 + 128 + (i % 3) * 104; cy_ = y0 + 20 + (i // 3) * 112
        b += f'<rect x="{cx_}" y="{cy_}" width="92" height="100" rx="8" fill="url(#cv{i})" opacity="0.9"/>'
        b += f'<rect x="{cx_+10}" y="{cy_+78}" width="{rnd.randint(40,70)}" height="6" rx="3" fill="#ffffff" opacity="0.6"/>'
    # toasts
    msgs = [("✓", "Save backed up", "game closed · 3 files · 1.8 MB"), ("✓", "Synced to your Google Drive", "incremental · no Fireplace server")]
    for i, (ic, m1, m2) in enumerate(msgs):
        begin = 1.0 + i * 3.0
        tyy = y0 + 150 + i * 0
        g = (f'<rect x="{x0+150}" y="{tyy}" width="290" height="58" rx="10" fill="#121a14" stroke="{GREEN}" stroke-opacity="0.5"/>'
             f'<circle cx="{x0+176}" cy="{tyy+29}" r="12" fill="{GREEN}" fill-opacity="0.18"/>'
             + t(x0 + 170.5, tyy + 34, ic, 14, GREEN, SANS, 800)
             + t(x0 + 198, tyy + 26, m1, 14, TXT, SANS, 700) + t(x0 + 198, tyy + 45, m2, 12, MUTE, SANS))
        b += (f'<g opacity="0" transform="translate(0 20)">{g}'
              f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;0.06;0.45;0.5" dur="6s" begin="{begin}s" repeatCount="indefinite"/>'
              f'<animateTransform attributeName="transform" type="translate" values="0 20;0 0;0 0;0 0" keyTimes="0;0.06;0.5;1" dur="6s" begin="{begin}s" repeatCount="indefinite"/></g>')
    # text on the right
    X = 560
    b += t(X, 62, "NEW · RUST + TAURI + REACT", 12, AMBER, extra='letter-spacing="2.5"')
    b += t(X - 2, 122, "Fireplace", 64, TXT, SANS, 800, 'letter-spacing="-2"')
    b += t(X, 160, "A launcher for the PC games that don't come with one.", 18, MUTE, SANS)
    b += t(X, 186, "Every time you close a game, its saves back up to your own Drive.", 15, DIM, SANS)
    b += chips(X, 210, ["DRM-free", "itch.io", "GOG", "cover art", "play time", "no telemetry"], AMBER)
    b += t(X, 284, "Windows 11  ·  no account  ·  no server", 14, MUTE)
    save("fireplace.svg", W, H, b, "Fireplace: a launcher for PC games without one, with automatic save backups to your own Google Drive.")

# ---------------------------------------------------------------- tool cards
TOOLS = [
    ("file-integrity", "SECURITY", GREEN, "File Integrity Timeline", ["Flags added, missing and changed files", "against trusted SHA-256 baselines."], ["python", "sqlite"], False),
    ("dns", "NETWORK", CYAN, "DNS Investigation Workbench", ["Parses PCAP captures and explains", "suspicious DNS query patterns."], ["python", "pcap"], True),
    ("git-impact", "GIT", PINK, "Git Impact", ["Shows what git reset would do by", "running it in a sandbox first."], ["python"], True),
    ("offline-drive", "FILES", AMBER, "Offline Drive Gallery", ["Search files and thumbnails on", "drives that aren't plugged in."], ["c#", ".net", "sqlite"], False),
    ("playlist-repath", "MEDIA", PURPLE, "PlaylistRepath", ["Repairs moved M3U playlists with a", "reviewable preview and safe export."], ["c#", ".net"], True),
    ("overlapatlas", "FILES", AMBER, "OverlapAtlas", ["Compares folder trees by content,", "with SHA-256 and Jaccard similarity."], ["python"], False),
    ("audio-polish", "AUDIO", PINK, "audio-polish", ["Agent skill that fixes dull or harsh", "audio and masters to -14 LUFS."], ["python", "dsp"], False),
    ("campus-subtitles", "ACCESSIBILITY", CYAN, "Campus Live Subtitles", ["Live Hebrew lecture subtitles from", "browser audio and local Whisper."], ["js", "chrome ext"], False),
]
def tool_cards():
    W, H = 580, 172
    for i, (slug, cat, col, name, desc, stack, demo) in enumerate(TOOLS):
        b = card_bg(W, H, glow1=col, glow2=col)
        b += f'<rect x="0" y="24" width="4" height="{H-48}" rx="2" fill="{col}"/>'
        b += f'<circle cx="32" cy="36" r="4" fill="{col}"><animate attributeName="opacity" values="1;0.35;1" dur="{2+i*0.3:.1f}s" repeatCount="indefinite"/></circle>'
        b += t(44, 41, cat, 11, col, extra='letter-spacing="2.5"')
        if demo:
            s, w = chip(W - 118, 22, "live demo ↗", col)
            b += s
        b += t(26, 78, name, 25, TXT, SANS, 800, 'letter-spacing="-0.5"')
        b += t(26, 106, desc[0], 15, MUTE, SANS) + t(26, 126, desc[1], 15, MUTE, SANS)
        b += chips(26, 140, stack, DIM)
        save(f"tool-{slug}.svg", W, H, b, f"{name}: {' '.join(desc)}")

# ---------------------------------------------------------------- math certificate
def math_card():
    W, H = 1200, 300
    b = card_bg(W, H, glow1=CYAN, glow2=PURPLE)
    tx, ty, tw, th = 24, 24, 700, 252
    b += (f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
          f'<path d="M{tx} {ty+32} h{tw}" stroke="{LINE}"/>'
          f'<circle cx="{tx+20}" cy="{ty+16}" r="5.5" fill="#ff5f57"/><circle cx="{tx+38}" cy="{ty+16}" r="5.5" fill="#febc2e"/><circle cx="{tx+56}" cy="{ty+16}" r="5.5" fill="#28c840"/>'
          + t(tx + tw / 2, ty + 21, "verify.py — erdős problem #1094", 12, DIM, extra='text-anchor="middle"'))
    ty_ = Typer(tx + 20, cw=9.0, size=15, speed=0.035, t0=0.8, pfx="mc")
    y = ty + 62
    ty_.cmd(y, ">>>", "least_prime_factor(binomial(31152939, 1772289))", prompt_color=CYAN, pw=40); y += 24
    ty_.output(y, [("19", GREEN)]); y += 30
    ty_.cmd(y, ">>>", "31152939 / 1772289", prompt_color=CYAN, pw=40); y += 24
    ty_.output(y, [("17.5778…", GREEN), ("     # > 17⅛, yet < 19", DIM)]); y += 30
    ty_.cmd(y, ">>>", "conjecture_2_holds()", prompt_color=CYAN, pw=40); y += 24
    ty_.output(y, [("False", RED), ("  # Erdős–Lacampagne–Selfridge, 1993", DIM)], pause=0.5)
    b += ty_.svg()
    X = 760
    b += t(X, 70, "MATHEMATICS", 12, CYAN, extra='letter-spacing="2.5"')
    b += t(X - 2, 116, "Counterexamples,", 36, TXT, SANS, 800, 'letter-spacing="-1"')
    b += t(X - 2, 156, "with friends", 36, CYAN, SANS, 800, 'letter-spacing="-1"')
    b += t(X, 194, "Searches for counterexamples to published", 15, MUTE, SANS)
    b += t(X, 216, "conjectures, with verifiers and Lean 4 proofs", 15, MUTE, SANS)
    b += t(X, 238, "anyone can re-run.", 15, MUTE, SANS)
    b += chips(X, 252, ["C", "python", "lean 4"], DIM)
    save("math.svg", W, H, b, "A verifier showing the binomial coefficient C(31152939, 1772289) has least prime factor 19, disproving a 1993 conjecture of Erdős, Lacampagne and Selfridge.")

# ---------------------------------------------------------------- upstream git graph
PRS = [
    ("microsoft/winget-pkgs", "#463557", "package Tide for the Windows Package Manager", "merged"),
    ("LuckyIYI/fast-collision-detection", "#84", "st-knn tables from rest geometry: better edge recall, same kernels", "merged"),
    ("cubrid-lab/pycubrid", "#515", "reject malformed stored-procedure names before SQL runs", "merged"),
    ("inflop/music-library-tagger", "#10", "skip hidden directories when analysing an album", "merged"),
    ("eladmoshe/text-enhancer", "#8", "respect configured token limits and timeouts", "merged"),
    ("magenta/magenta-realtime", "#117", "PyTorch backend: real-time MRT2 on Windows and Linux GPUs", "open"),
    ("karakeep-app/karakeep", "#3132", "opt-in offline copies of recent articles on mobile", "open"),
    ("craigpnnl/dnp3py", "#214", "keep unsupported NO_ACK requests silent, with regression tests", "open"),
]
def upstream():
    rowh = 46
    W, H = 1200, 70 + rowh * len(PRS) + 20
    b = card_bg(W, H, glow1=PURPLE, glow2=GREEN)
    b += t(40, 46, "git log --upstream --author=yotam1001", 14, DIM)
    mainx = 52
    top = 76
    b += f'<path d="M{mainx} {top-8} V{H-20}" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>'
    for i, (repo, num, msg, st) in enumerate(PRS):
        y = top + 16 + i * rowh
        col = PURPLE if st == "merged" else GREEN
        begin = 0.3 + i * 0.22
        if st == "merged":
            path = f"M{mainx} {y-14} C{mainx+30} {y-14} {mainx+30} {y} {mainx+44} {y} C{mainx+30} {y} {mainx+30} {y+14} {mainx} {y+14}"
        else:
            path = f"M{mainx} {y-14} C{mainx+30} {y-14} {mainx+30} {y} {mainx+44} {y}"
        g = (f'<path d="{path}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="120" stroke-dashoffset="120">'
             f'<animate attributeName="stroke-dashoffset" from="120" to="0" begin="{begin:.2f}s" dur="0.6s" fill="freeze"/></path>'
             f'<circle cx="{mainx+44}" cy="{y}" r="6" fill="{BG}" stroke="{col}" stroke-width="2.5"/>')
        name, owner = repo.split("/")[1], repo.split("/")[0]
        line = (t(120, y + 5, name, 16, TXT, MONO, 700) + t(120 + len(name) * 9.8 + 4, y + 5, num, 14, DIM, MONO)
                + t(470, y + 5, msg, 14, MUTE, SANS))
        pill_w = 74
        pill = (f'<rect x="{W-40-pill_w}" y="{y-12}" width="{pill_w}" height="24" rx="12" fill="{col}" fill-opacity="0.15" stroke="{col}" stroke-opacity="0.6"/>'
                + t(W - 40 - pill_w / 2, y + 4.5, st, 12, col, MONO, 700, 'text-anchor="middle"'))
        b += g + f'<g opacity="0">{appear(begin+0.2, 0.4)}{line}{pill}</g>'
    save("upstream.svg", W, H, b, "Upstream pull requests: 5 merged (winget-pkgs, fast-collision-detection, pycubrid, music-library-tagger, text-enhancer), 3 in review (magenta-realtime, karakeep, dnp3py).")

# ---------------------------------------------------------------- section titles
def section(slug, num, title, sub, col):
    W, H = 1200, 84
    b = (f'<text x="0" y="52" font-family="{MONO}" font-size="15" fill="{col}" font-weight="700">{num}</text>'
         f'<text x="44" y="56" font-family="{SANS}" font-size="34" font-weight="800" fill="{col}" letter-spacing="-1">{E(title)}<tspan dx="18" font-size="16" font-weight="400" letter-spacing="0" fill="#8b95a5">{E(sub)}</tspan></text>'
         f'<rect x="0" y="72" width="0" height="3" rx="1.5" fill="{col}"><animate attributeName="width" from="0" to="120" begin="0.2s" dur="0.8s" fill="freeze" calcMode="spline" keySplines="0.2 0.8 0.2 1" keyTimes="0;1"/></rect>'
         f'<rect x="0" y="73" width="1200" height="1" fill="#8b95a5" opacity="0.25"/>')
    save(f"sec-{slug}.svg", W, H, b, title)

# ---------------------------------------------------------------- footer
def footer():
    W, H = 1200, 110
    b = f'<defs>{EQ_GRAD}</defs>' + eq_bars(10, 70, 108, 6, 5.0, 3, 50, "eq", opacity=0.55, seed=21)
    b += t(600, 100, "thanks for stopping by  ♪", 14, "#8b95a5", MONO, extra='text-anchor="middle"')
    save("footer.svg", W, H, b)

header(); stats(); tide(); fireplace(); tool_cards(); math_card(); upstream(); footer()
section("apps", "01", "Apps", "things people actually install", PINK)
section("tools", "02", "Tools", "preview first, never touch the originals", CYAN)
section("math", "03", "Mathematics", "", PURPLE)
section("graphics", "04", "Graphics", "themes and shaders", AMBER)
section("upstream", "05", "Upstream", "pull requests to other people's projects", GREEN)
section("learning", "06", "Learning", "", "#8b95a5")
print("ok")
