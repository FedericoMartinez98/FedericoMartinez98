"""Gera todos os SVGs do README de perfil (animados + versao sem movimento).

Tema: maga elfa (Frieren) em pixel art, noite azul e magia.

Uso:  python scripts/gen.py
Saida: assets/*.svg  (cada arte tem a versao  -static.svg)

Tudo e SVG com animacao em CSS: o GitHub mostra SVG como <img>, entao nada
de JavaScript nem arquivo externo. Os quadros da Frieren (assets/sprite/*.png,
recortados do spritesheet) vao embutidos em base64 e animados com steps().
"""
import base64
import math
import pathlib
import random

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
SPRITES = ASSETS / "sprite"
FW, FH = 192, 208  # tamanho de um quadro do spritesheet

# ---------------------------------------------------------------- paleta
BG = "#070b1f"
CARD = "#0b1230"
CARD2 = "#111b45"
LINE = "#28377a"
BLUE = "#5aa8ff"
BLUE_L = "#b4dcff"
CYAN = "#6fe3ff"
TEXT = "#eef4ff"
MUTED = "#8c9dcc"
GOLD = "#f2d27a"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

# quantos quadros tem cada animacao
FRAMES = {"idle": 6, "run": 8, "wave": 4, "jump": 5}
_B64 = {}


def _png(name):
    if name not in _B64:
        _B64[name] = base64.b64encode((SPRITES / f"{name}.png").read_bytes()).decode()
    return _B64[name]


def frieren(anim, x, y, h, dur=1.0, cls=""):
    """Frieren animada em (x, y) com altura h, usando a fileira `anim`."""
    n = FRAMES[anim]
    w = h * FW / FH
    return (
        f'<svg x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h}" viewBox="0 0 {FW} {FH}" overflow="hidden" class="{cls}">'
        f'<image class="fr-{anim}" width="{FW * n}" height="{FH}" image-rendering="pixelated" '
        f'href="data:image/png;base64,{_png(anim)}"/></svg>'
    )


# ---------------------------------------------------------------- CSS
MOTION = """
.fr-idle{animation:fidle 1.2s steps(6) infinite}
.fr-run{animation:frun .8s steps(8) infinite}
.fr-wave{animation:fwave .9s steps(4) infinite}
.fr-jump{animation:fjump 1s steps(5) infinite}
@keyframes fidle{to{transform:translateX(-1152px)}}
@keyframes frun{to{transform:translateX(-1536px)}}
@keyframes fwave{to{transform:translateX(-768px)}}
@keyframes fjump{to{transform:translateX(-960px)}}
.spin{animation:spin 24s linear infinite;transform-box:view-box}
.spinr{animation:spin 36s linear infinite reverse;transform-box:view-box}
.tw{animation:tw 3s ease-in-out infinite}
.tw2{animation:tw 3s ease-in-out 1s infinite}
.tw3{animation:tw 3s ease-in-out 2s infinite}
.fall{animation:fall 6s linear infinite}
.fall2{animation:fall 8s linear 2s infinite}
.fall3{animation:fall 7s linear 4s infinite}
.sway{animation:sway 2.4s steps(2,jump-none) infinite}
.sway2{animation:sway 2.4s steps(2,jump-none) 1.2s infinite}
.cover{animation:type 7s steps(30,end) infinite}
.done{animation:done 7s steps(1) infinite}
.caret{animation:caret 1s steps(1) infinite}
.arrow{animation:nudge 8s ease-in-out infinite}
.pulse{animation:pulse 4s ease-in-out infinite}
.step{animation:step 8s steps(1) infinite}
.walk{animation:walk 16s linear infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes tw{0%,100%{opacity:.2}50%{opacity:1}}
@keyframes fall{0%{transform:translateY(-20px);opacity:0}10%{opacity:1}90%{opacity:1}100%{transform:translateY(120px);opacity:0}}
@keyframes sway{0%,100%{transform:translateX(0)}50%{transform:translateX(1px)}}
@keyframes type{0%{transform:translateX(0)}45%,100%{transform:translateX(330px)}}
@keyframes done{0%,52%{opacity:0}55%,96%{opacity:1}100%{opacity:0}}
@keyframes caret{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes nudge{0%,80%,100%{transform:translateX(0)}86%,92%{transform:translateX(3px)}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes step{0%,24%{transform:translateX(0)}25%,49%{transform:translateX(150px)}50%,74%{transform:translateX(300px)}75%,100%{transform:translateX(450px)}}
@keyframes walk{0%{transform:translateX(-120px)}100%{transform:translateX(960px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.cover{display:none}}
"""
STATIC = "*{animation:none!important}.cover{display:none}.done{opacity:1}.walk{transform:translateX(380px)}"


def svg(w, h, body, title, static):
    css = STATIC if static else MOTION
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
        f'role="img" aria-label="{title}"><title>{title}</title><style>{css}</style>{body}</svg>'
    )


def write(name, w, h, body, title):
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / f"{name}.svg").write_text(svg(w, h, body, title, False), encoding="utf-8")
    (ASSETS / f"{name}-static.svg").write_text(svg(w, h, body, title, True), encoding="utf-8")


# ---------------------------------------------------------------- pecas
def pixel_frame(x, y, w, h, fill=CARD, stroke=LINE, n=6):
    """Moldura com cantos em degrau, estilo janela de RPG."""
    p = [(x + n, y), (x + w - n, y), (x + w - n, y + n / 2), (x + w - n / 2, y + n / 2), (x + w - n / 2, y + n),
         (x + w, y + n), (x + w, y + h - n), (x + w - n / 2, y + h - n), (x + w - n / 2, y + h - n / 2),
         (x + w - n, y + h - n / 2), (x + w - n, y + h), (x + n, y + h), (x + n, y + h - n / 2),
         (x + n / 2, y + h - n / 2), (x + n / 2, y + h - n), (x, y + h - n), (x, y + n), (x + n / 2, y + n),
         (x + n / 2, y + n / 2), (x + n, y + n / 2)]
    pts = " ".join(f"{a:.1f},{b:.1f}" for a, b in p)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="2" shape-rendering="crispEdges"/>'


def card(w, h):
    return (pixel_frame(2, 2, w - 4, h - 4, CARD, LINE, 10)
            + pixel_frame(8, 8, w - 16, h - 16, "none", "#1b2758", 6)
            + stars(w, h, int(w * h / 4200), seed=w + h))


def stars(w, h, n, seed=7, y0=0):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = rnd.randint(14, w - 14), rnd.randint(y0 + 14, h - 14)
        sz = rnd.choice([2, 2, 2, 3])
        cls = rnd.choice(["tw", "tw2", "tw3", ""])
        col = rnd.choice([BLUE_L, TEXT, CYAN])
        out.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{col}" opacity=".55"/>')
    return f'<g shape-rendering="crispEdges">{"".join(out)}</g>'


def sparkle(x, y, cls="tw", c=BLUE_L):
    return (f'<g class="{cls}" fill="{c}" shape-rendering="crispEdges"><rect x="{x}" y="{y-4}" width="2" height="10"/>'
            f'<rect x="{x-4}" y="{y}" width="10" height="2"/></g>')


def magic_circle(cx, cy, r):
    def poly(k, off, rr):
        return " ".join(f"{cx + rr*math.cos(off + 2*math.pi*i/k):.1f},{cy + rr*math.sin(off + 2*math.pi*i/k):.1f}"
                        for i in range(k))
    runes = "".join(
        f'<rect x="{cx + r*.91*math.cos(2*math.pi*i/20) - 2:.1f}" y="{cy + r*.91*math.sin(2*math.pi*i/20) - 2:.1f}" '
        f'width="4" height="4" fill="{BLUE_L}"/>' for i in range(20))
    outer = (f'<g class="spin" style="transform-origin:{cx}px {cy}px">'
             f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{BLUE}" stroke-width="2"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{r*.82:.1f}" fill="none" stroke="{BLUE}" stroke-width="1.5" stroke-dasharray="4 6"/>'
             f'<g shape-rendering="crispEdges">{runes}</g></g>')
    inner = (f'<g class="spinr" style="transform-origin:{cx}px {cy}px">'
             f'<polygon points="{poly(3, -math.pi/2, r*.74)}" fill="none" stroke="{CYAN}" stroke-width="1.5"/>'
             f'<polygon points="{poly(3, math.pi/2, r*.74)}" fill="none" stroke="{CYAN}" stroke-width="1.5"/>'
             f'<circle cx="{cx}" cy="{cy}" r="{r*.38:.1f}" fill="none" stroke="{BLUE_L}" stroke-width="1"/></g>')
    glow = f'<circle class="pulse" cx="{cx}" cy="{cy}" r="{r*.95:.1f}" fill="url(#glow)"/>'
    return glow + f'<g opacity=".85">{outer}{inner}</g>'


FLOWER = [".B.", "BYB", ".B.", ".L.", "LL."]


def flower(x, y, s=3, cls="sway", petal="#7fb8ff"):
    col = {"B": petal, "Y": GOLD, "L": "#2f6a8a"}
    r = "".join(f'<rect x="{xx}" y="{yy}" width="1" height="1" fill="{col[ch]}"/>'
                for yy, row in enumerate(FLOWER) for xx, ch in enumerate(row) if ch != ".")
    return (f'<g transform="translate({x} {y}) scale({s})" shape-rendering="crispEdges">'
            f'<g class="{cls}">{r}</g></g>')


def meadow(x0, x1, y, seed=3):
    rnd = random.Random(seed)
    out, x = [], x0
    while x < x1:
        out.append(flower(x, y + rnd.randint(-3, 3), 3, rnd.choice(["sway", "sway2"]),
                          rnd.choice(["#7fb8ff", "#a9d8ff", "#5aa8ff", "#c9e8ff"])))
        x += rnd.randint(14, 30)
    return "".join(out)


def falling(xs, y=10):
    return "".join(sparkle(x, y, c, CYAN if i % 2 else BLUE_L).replace(f'class="{c}"', f'class="{c}"')
                   for i, (x, c) in enumerate(zip(xs, ["fall", "fall2", "fall3"] * 9)))


DEFS = (f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{BLUE}" stop-opacity=".35"/>'
        f'<stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient></defs>')


# ---------------------------------------------------------------- hero
def hero():
    W, H = 840, 320
    b = [DEFS, card(W, H)]
    b.append(f'<text x="420" y="34" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{MUTED}">✦ GRIMÓRIO DO FEDERICO ✦</text>')
    b.append(f'<line x1="24" y1="46" x2="816" y2="46" stroke="{LINE}" stroke-dasharray="4 4"/>')
    b.append(f'<text x="44" y="84" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{CYAN}">FIND BE TECH // MAGIA DE PLATAFORMAS</text>')
    b.append(f'<text x="42" y="126" font-family="{SANS}" font-size="38" font-weight="800" fill="{TEXT}">olá, eu sou o Federico</text>')
    b.append(f'<text x="44" y="154" font-family="{SANS}" font-size="15" fill="{MUTED}">Federico Martinez · cofundador da Find Be Tech</text>')
    b.append(f'<text x="44" y="182" font-family="{SANS}" font-size="16" fill="{BLUE_L}">tecnologia que conecta pessoas e soluções.</text>')
    # caixa de feitico
    tx, ty, tw, th = 44, 200, 420, 72
    b.append(pixel_frame(tx, ty, tw, th, BG, LINE, 6))
    b.append(f'<text x="{tx+14}" y="{ty+20}" font-family="{MONO}" font-size="11" fill="{MUTED}">federico@grimorio:~</text>')
    b.append(f'<text x="{tx+14}" y="{ty+40}" font-family="{MONO}" font-size="13" fill="{CYAN}">✦ <tspan fill="{TEXT}">conjurar dunamis --identidade</tspan></text>')
    b.append(f'<clipPath id="term"><rect x="{tx+2}" y="{ty+2}" width="{tw-4}" height="{th-4}"/></clipPath>')
    b.append(f'<g clip-path="url(#term)"><g class="cover"><rect x="{tx+30}" y="{ty+27}" width="380" height="18" fill="{BG}"/></g></g>')
    b.append(f'<text class="done" x="{tx+14}" y="{ty+60}" font-family="{MONO}" font-size="12" fill="{GOLD}">✓ poder recebido · Atos 1:8</text>')
    b.append(f'<rect class="caret" x="{tx+tw-26}" y="{ty+30}" width="8" height="14" fill="{CYAN}"/>')
    # Frieren no circulo magico
    cx, cy = 660, 168
    b.append(magic_circle(cx, cy, 118))
    b.append(frieren("idle", cx - 85, cy - 104, 196))
    b.append(meadow(540, 790, 278, 5))
    b += [sparkle(545, 70), sparkle(790, 92, "tw2"), sparkle(785, 236, "tw3", GOLD), sparkle(548, 240, "tw2", CYAN)]
    b.append(f'<text x="{cx}" y="306" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="2.5" fill="{CYAN}">MAGA ELFA / FRIEREN</text>')
    b.append(f'<text x="44" y="300" font-family="{MONO}" font-size="9.5" letter-spacing="2" fill="{MUTED}">PYTHON · JAVA · SQL · RUST</text>')
    write("hero", W, H, "".join(b), "Federico Martinez, cofundador da Find Be Tech, com a Frieren em pixel art num círculo mágico azul")


# ---------------------------------------------------------------- logo dos elos
def elo_logo(x, y, s=1.0):
    g = (f'<defs><linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="{BLUE_L}"/><stop offset="1" stop-color="#2f6fd6"/></linearGradient></defs>')
    rings = (f'<rect x="0" y="0" width="70" height="96" rx="35" fill="none" stroke="url(#ring)" stroke-width="16"/>'
             f'<rect x="44" y="0" width="70" height="96" rx="35" fill="none" stroke="url(#ring)" stroke-width="16"/>')
    return g + f'<g transform="translate({x} {y}) scale({s})">{rings}</g>'


# ---------------------------------------------------------------- projetos
def head(b, kicker, title):
    b.append(f'<rect class="pulse" x="24" y="30" width="4" height="150" fill="{CYAN}"/>')
    b.append(f'<text x="44" y="46" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{CYAN}">{kicker}</text>')
    b.append(f'<text x="43" y="86" font-family="{SANS}" font-size="32" font-weight="800" fill="{TEXT}">{title}</text>')


def projects():
    W, H = 840, 210
    # Valores Dunamis
    b = [DEFS, card(W, H)]
    head(b, "01 / VALORES / ESTILO DE VIDA", "Valores Dunamis")
    b.append(f'<text x="44" y="116" font-family="{SANS}" font-size="14" font-style="italic" fill="{BLUE_L}">“Mas recebereis poder, ao descer sobre vós o Espírito Santo,</text>')
    b.append(f'<text x="44" y="136" font-family="{SANS}" font-size="14" font-style="italic" fill="{BLUE_L}">e sereis minhas testemunhas…” <tspan font-style="normal" fill="{GOLD}">— Atos 1:8</tspan></text>')
    x = 44
    for c in ["✦ Dunamis life style", "✦ Identidade Dunamis"]:
        wch = 22 + len(c) * 7.4
        b.append(pixel_frame(x, 158, wch, 26, CARD2, LINE, 4))
        b.append(f'<text x="{x + wch/2}" y="175" text-anchor="middle" font-family="{MONO}" font-size="11.5" fill="{TEXT}">{c}</text>')
        x += wch + 10
    b.append(magic_circle(718, 105, 82))
    b.append(frieren("jump", 650, 28, 150))
    b += [sparkle(800, 40), sparkle(640, 180, "tw2", GOLD), sparkle(790, 175, "tw3", CYAN)]
    write("proj-dunamis", W, H, "".join(b), "Valores Dunamis")

    # Find Be Tech
    steps = ["find", "design", "build", "evolve"]
    b = [DEFS, card(W, H)]
    head(b, "02 / ESTÚDIO / COFUNDADOR", "Find Be Tech")
    b.append(f'<text x="44" y="116" font-family="{SANS}" font-size="15" fill="{MUTED}">Estúdio de tecnologia: plataformas digitais que resolvem</text>')
    b.append(f'<text x="44" y="138" font-family="{SANS}" font-size="15" fill="{MUTED}">problemas reais, conectam pessoas e ajudam negócios a crescer.</text>')
    b.append(f'<g class="step"><rect x="40" y="154" width="140" height="34" fill="{BLUE}" opacity=".22"/></g>')
    for i, s in enumerate(steps):
        x = 44 + i * 150
        b.append(pixel_frame(x, 158, 132, 26, "none", LINE, 4))
        b.append(f'<text x="{x+66}" y="175" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{BLUE_L}">{i+1}. {s}</text>')
        if i < 3:
            b.append(f'<text x="{x+141}" y="176" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">›</text>')
    b.append(f'<text x="796" y="46" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{MUTED}">findbetech.com.br</text>')
    b.append(frieren("wave", 668, 52, 140))
    b += [sparkle(660, 80, "tw2"), sparkle(805, 150)]
    write("proj-findbetech", W, H, "".join(b), "Find Be Tech")


# ---------------------------------------------------------------- tecnologias
def tech():
    items = [("Python", "#3776AB", "#FFD43B"), ("Java", "#E76F00", "#5382A1"),
             ("SQL", "#4FA3E0", "#A6E1FF"), ("Rust", "#DEA584", "#B7410E")]
    W, H = 840, 136
    b = [card(W, H)]
    b.append(f'<text x="34" y="38" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{CYAN}">✦ MAGIAS APRENDIDAS</text>')
    for i, (n, c1, c2) in enumerate(items):
        x = 34 + i * 198
        b.append(pixel_frame(x, 56, 180, 52, CARD2, LINE, 6))
        for dx, dy, col in [(0, 0, c1), (8, 0, c2), (0, 8, c2), (8, 8, c1)]:
            b.append(f'<rect x="{x+18+dx}" y="{74+dy}" width="8" height="8" fill="{col}" shape-rendering="crispEdges"/>')
        b.append(f'<text x="{x+50}" y="88" font-family="{SANS}" font-size="17" font-weight="700" fill="{TEXT}">{n}</text>')
        b.append(f'<text x="{x+50}" y="101" font-family="{MONO}" font-size="9" fill="{MUTED}">lv. {[99, 80, 85, 60][i]}</text>')
    write("tech", W, H, "".join(b), "Stack: Python, Java, SQL e Rust")


# ---------------------------------------------------------------- botoes
def button(name, label, w=None, primary=False):
    w = w or int(62 + len(label) * 8.6)
    H = 44
    fill = BLUE if primary else CARD2
    fg = BG if primary else BLUE_L
    b = [pixel_frame(2, 6, w - 4, 32, fill, BLUE_L if primary else LINE, 6),
         f'<text x="18" y="27" font-family="{SANS}" font-size="14" font-weight="600" fill="{fg}">{label}</text>',
         f'<g class="arrow"><path d="M{w-30} 22h12m-5-5 5 5-5 5" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="square"/></g>']
    write(name, w, H, "".join(b), label)


# ---------------------------------------------------------------- rodape
def footer():
    W, H = 840, 130
    b = [stars(W, 80, 30, seed=11)]
    b.append(f'<rect x="0" y="116" width="{W}" height="4" fill="{LINE}" shape-rendering="crispEdges"/>')
    b.append(meadow(0, W, 101, 9))
    b.append(f'<g class="walk">{frieren("run", 0, 30, 90)}</g>')
    b.append(f'<text x="420" y="30" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{MUTED}">VALEU PELA VISITA · ATÉ A PRÓXIMA JORNADA</text>')
    b += [sparkle(240, 26, "tw", CYAN), sparkle(600, 26, "tw2", GOLD)]
    write("footer", W, H, "".join(b), "Frieren correndo por um campo de flores azuis")


README = """<p align="right">
  <a href="{other_md}"><img src="assets/{motion_btn}.svg" alt="{motion_alt}" height="44"></a>
</p>

<p align="center">
  <img src="assets/hero{s}.svg" width="100%" alt="olá, eu sou o Federico: cofundador da Find Be Tech, com a Frieren em pixel art num círculo mágico azul">
</p>

# Federico Martinez

**Cofundador da [Find Be Tech](https://findbetech.com.br) · desenvolvedor**

Construo plataformas digitais que resolvem problemas reais e conectam pessoas.
Vivo e compartilho os **Valores Dunamis**: um estilo de vida guiado pelo poder do Espírito Santo.

<p>
  <a href="#projetos-em-destaque"><img src="assets/nav-projetos{s}.svg" alt="Projetos" height="44"></a>
  <a href="#tecnologias"><img src="assets/nav-tecnologias{s}.svg" alt="Tecnologias" height="44"></a>
  <a href="#contato"><img src="assets/nav-contato{s}.svg" alt="Contato" height="44"></a>
</p>

## Projetos em destaque

### 01 / Valores Dunamis

<img src="assets/proj-dunamis{s}.svg" width="100%" alt="Valores Dunamis: Dunamis life style e Identidade Dunamis. Atos 1:8">

- **Dunamis life style**
- **Identidade Dunamis**

> “Mas recebereis poder, ao descer sobre vós o Espírito Santo, e sereis minhas testemunhas tanto em Jerusalém como em toda a Judeia e Samaria e até aos confins da terra.”
> — **Atos 1:8**

### 02 / Find Be Tech

<a href="https://findbetech.com.br"><img src="assets/proj-findbetech{s}.svg" width="100%" alt="Find Be Tech: estúdio de tecnologia. Find, design, build, evolve"></a>

Estúdio de tecnologia que cria plataformas digitais sob medida, num ciclo de quatro etapas:
**find → design → build → evolve**.

<a href="https://findbetech.com.br"><img src="assets/btn-site-fbt{s}.svg" alt="findbetech.com.br" height="44"></a>

## Tecnologias

<img src="assets/tech{s}.svg" width="100%" alt="Python, Java, SQL e Rust">

## Contato

<p>
  <a href="https://www.linkedin.com/in/federico-agustin-boggio-martinez-7359992a8/"><img src="assets/btn-linkedin{s}.svg" alt="LinkedIn" height="44"></a>
  <a href="https://github.com/FedericoMartinez98"><img src="assets/btn-github{s}.svg" alt="GitHub" height="44"></a>
  <a href="https://findbetech.com.br"><img src="assets/btn-site-fbt{s}.svg" alt="findbetech.com.br" height="44"></a>
</p>

<p align="center">
  <img src="assets/footer{s}.svg" width="100%" alt="Frieren correndo por um campo de flores azuis">
</p>

<sub>Sprite da Frieren: pet "Frieren 4" do <a href="https://codexpetdb.com/en/pets/frieren-4">codexpetdb.com</a> (fan art; Frieren © Kanehito Yamada e Tsukasa Abe).</sub>
"""


def readmes():
    (ROOT / "README.md").write_text(README.format(
        s="", other_md="README.static.md", motion_btn="btn-sem-movimento", motion_alt="Versão sem movimento"),
        encoding="utf-8")
    (ROOT / "README.static.md").write_text(README.format(
        s="-static", other_md="README.md", motion_btn="btn-com-movimento-static", motion_alt="Versão com movimento"),
        encoding="utf-8")


if __name__ == "__main__":
    readmes()
    hero()
    projects()
    tech()
    for n, l, p in [("nav-projetos", "Projetos", True), ("nav-tecnologias", "Tecnologias", False),
                    ("nav-contato", "Contato", False), ("btn-site", "Site", True),
                    ("btn-linkedin", "LinkedIn", True), ("btn-github", "GitHub", False),
                    ("btn-site-fbt", "findbetech.com.br", False),
                    ("btn-sem-movimento", "Sem movimento", False), ("btn-com-movimento", "Com movimento", False)]:
        button(n, l, primary=p)
    footer()
    print("ok:", len(list(ASSETS.glob("*.svg"))), "svgs")
