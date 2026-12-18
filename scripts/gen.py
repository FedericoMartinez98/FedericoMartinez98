"""Gera todos os SVGs do README de perfil (animados + versao sem movimento).

Uso:  python scripts/gen.py
Saida: assets/*.svg  (cada arte tem a versao  -static.svg)

Tudo e SVG puro com animacao em CSS: o GitHub mostra SVG como <img>,
entao nada de JavaScript nem fonte externa (usa fontes do sistema).
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# ---------------------------------------------------------------- paleta
# Noite de inverno, magia azul: tema maga elfa em pixel art.
BG = "#070b1f"
CARD = "#0b1230"
CARD2 = "#111b45"
LINE = "#28377a"
MINT = "#5aa8ff"     # azul magia (nome mantido pra reaproveitar o resto)
MINT_L = "#b4dcff"   # azul claro
TEXT = "#eef4ff"
MUTED = "#8c9dcc"
AMBER = "#f2d27a"    # dourado
ORANGE = "#6fe3ff"   # ciano do cristal
CYAN = "#6fe3ff"

SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"

PIX = {
    "K": "#0a0f2a",  # contorno
    "H": "#eef1ff",  # cabelo branco
    "h": "#aab6dc",  # sombra do cabelo
    "S": "#f7dfcc",  # pele
    "s": "#e3b9a2",  # sombra da pele / boca
    "E": "#3fbf86",  # olhos verdes
    "W": "#f3f5fc",  # manto branco
    "w": "#bfc8e6",  # sombra do manto
    "G": "#e8c25a",  # dourado
    "N": "#232a52",  # roupa escura
    "J": "#6fe3ff",  # cristal
    "j": "#e4f9ff",  # brilho do cristal
    "T": "#7a5a3a",  # cajado
}

# ---------------------------------------------------------------- maga elfa
# 24 x 28. Cabelo branco em duas marias-chiquinhas, orelhas pontudas,
# olhos verdes, manto branco com detalhe dourado, cajado com cristal azul.
MAGE = [
    "....................KjK.",
    "........KKKKKKK....KJjJK",
    "......KKHHHHHHHKK..KJJJK",
    ".....KHHHHHHHHHHHK..KJK.",
    "....KHHHHHHHHHHHHHK.KGK.",
    "....KHHhHHHHHHHhHHK.KTK.",
    "....KHhSSSSSSSSShHK.KTK.",
    "KK..KHSSSSSSSSSSSHK.KTK.",
    "KSSKKHSEESSSSSEESHKKKTK.",
    ".KSSSHSEESSSSSEESHSSKTK.",
    "..KKKHSSSSSSSSSSSHKKKTK.",
    "....KHSSSSSssSSSSHK.KTK.",
    "...KHHKSSSSSSSSSKHHKKTK.",
    "...KHHKNKSSSSSKNKHHKKTK.",
    "..KHHKWWGNNNNNGWWKHKKTK.",
    "..KHHKWWWGNNNGWWWKKSSTK.",
    "..KHHKWWWWGGGWWWWWKSSTK.",
    ".KHHKWWWWWWJWWWWWWKKKTK.",
    ".KHhKWWWWWWWWWWWWWKhKTK.",
    ".KHhKwWWWWWWWWWWWwKhKTK.",
    ".KhK.KwWWWWWWWWWwK.KKTK.",
    "..K..KwWWWWWWWWWwK...KTK",
    ".....KwWWWWWWWWWwK...KTK",
    "....KwwWWWWWWWWWwwK..KTK",
    "....KGGGGGGGGGGGGGK..KTK",
    ".....KNNK.....KNNK...KTK",
    "....KKNNK.....KNNKK..KTK",
    "....KKKKK.....KKKKK..KKK",
]
for i, r in enumerate(MAGE):
    assert len(r) == 24, (i, len(r), r)
MAGE_W, MAGE_H = 24, len(MAGE)
EYES = {(7, 8), (8, 8), (14, 8), (15, 8), (7, 9), (8, 9), (14, 9), (15, 9)}


def rects(grid, only=None, skip=None, rows=None):
    out = []
    w = len(grid[0])
    for y, row in enumerate(grid):
        if rows and y not in rows:
            continue
        x = 0
        while x < w:
            ch = row[x]
            if ch == "." or (only and ch not in only) or (skip and ch in skip):
                x += 1
                continue
            x2 = x
            while x2 + 1 < w and row[x2 + 1] == ch:
                x2 += 1
            out.append(f'<rect x="{x}" y="{y}" width="{x2 - x + 1}" height="1" fill="{PIX[ch]}"/>')
            x = x2 + 1
    return "".join(out)


def mage(x, y, s, cls="capy"):
    """Maga em (x, y) com pixel de tamanho s. Cristal brilha, olhos piscam."""
    body = rects(MAGE, skip="Jj")
    gem = rects(MAGE, only="Jj")
    lids = "".join(f'<rect x="{ex}" y="{ey}" width="1" height="1" fill="{PIX["S"]}"/>' for ex, ey in EYES)
    return (
        f'<g transform="translate({x} {y}) scale({s})" shape-rendering="crispEdges">'
        f'<g class="{cls}">'
        f"{body}"
        f'<g class="gem">{gem}</g>'
        f'<rect class="glint" x="19" y="-1" width="5" height="5" fill="{CYAN}" opacity=".35"/>'
        f'<g class="blink">{lids}</g>'
        f"</g></g>"
    )


capy = mage  # compat


FLOWER = [".B.", "BYB", ".B.", ".L.", ".L."]


def flower(x, y, s=3, cls="sway", petal="#7fb8ff"):
    col = {"B": petal, "Y": AMBER, "L": "#2f6a8a"}
    r = []
    for yy, row in enumerate(FLOWER):
        for xx, ch in enumerate(row):
            if ch != ".":
                r.append(f'<rect x="{xx}" y="{yy}" width="1" height="1" fill="{col[ch]}"/>')
    return (f'<g transform="translate({x} {y}) scale({s})" shape-rendering="crispEdges">'
            f'<g class="{cls}">{"".join(r)}</g></g>')


def stars(w, h, n, seed=7, y0=0):
    import random
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        x, y = rnd.randint(8, w - 8), rnd.randint(y0 + 6, h - 6)
        sz = rnd.choice([2, 2, 2, 3])
        cls = rnd.choice(["tw", "tw2", "tw3", ""])
        out.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{sz}" height="{sz}" fill="{rnd.choice([MINT_L, TEXT, CYAN])}" opacity=".7"/>')
    return f'<g shape-rendering="crispEdges">{"".join(out)}</g>'


def magic_circle(cx, cy, r, cls="spin"):
    import math
    pts = lambda k, off: " ".join(f"{cx + r*.78*math.cos(off + 2*math.pi*i/k):.1f},{cy + r*.78*math.sin(off + 2*math.pi*i/k):.1f}" for i in range(k))
    runes = "".join(
        f'<rect x="{cx + r*.9*math.cos(2*math.pi*i/16) - 2:.1f}" y="{cy + r*.9*math.sin(2*math.pi*i/16) - 2:.1f}" width="4" height="4" fill="{MINT_L}"/>'
        for i in range(16))
    return (f'<g class="{cls}" style="transform-origin:{cx}px {cy}px">'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{MINT}" stroke-width="2" opacity=".8"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.82:.1f}" fill="none" stroke="{MINT}" stroke-width="1" stroke-dasharray="3 5" opacity=".8"/>'
            f'<polygon points="{pts(3, -math.pi/2)}" fill="none" stroke="{CYAN}" stroke-width="1.5" opacity=".7"/>'
            f'<polygon points="{pts(3, math.pi/2)}" fill="none" stroke="{CYAN}" stroke-width="1.5" opacity=".7"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r*.4:.1f}" fill="none" stroke="{MINT_L}" stroke-width="1" opacity=".6"/>'
            f'<g shape-rendering="crispEdges">{runes}</g></g>')


# ---------------------------------------------------------------- CSS
MOTION = """
.capy{animation:bob 1.6s steps(2,jump-none) infinite}
.hop{animation:hop 3.2s steps(1) infinite}
.glint{animation:glint 4s steps(1) infinite}
.tw{animation:tw 3s ease-in-out infinite}
.tw2{animation:tw 3s ease-in-out 1.5s infinite}
.cover{animation:type 7s steps(30,end) infinite}
.done{animation:done 7s steps(1) infinite}
.caret{animation:caret 1s steps(1) infinite}
.arrow{animation:nudge 8s ease-in-out infinite}
.pulse{animation:pulse 8s ease-in-out infinite}
.step{animation:step 8s steps(1) infinite}
.walk{animation:walk 14s linear infinite}
.walkbob{animation:bob .5s steps(2,jump-none) infinite}
@keyframes bob{0%,100%{transform:translateY(0)}50%{transform:translateY(-1px)}}
@keyframes hop{0%,80%,100%{transform:translateY(0)}84%,92%{transform:translateY(-2px)}}
@keyframes glint{0%,70%,100%{opacity:0}74%,82%{opacity:1}}
@keyframes tw{0%,100%{opacity:.25}50%{opacity:1}}
@keyframes type{0%{transform:translateX(0)}45%,100%{transform:translateX(330px)}}
@keyframes done{0%,52%{opacity:0}55%,96%{opacity:1}100%{opacity:0}}
@keyframes caret{0%,49%{opacity:1}50%,100%{opacity:0}}
@keyframes nudge{0%,80%,100%{transform:translateX(0)}86%,92%{transform:translateX(3px)}}
@keyframes pulse{0%,100%{opacity:.35}50%{opacity:1}}
@keyframes step{0%,24%{transform:translateX(0)}25%,49%{transform:translateX(150px)}50%,74%{transform:translateX(300px)}75%,100%{transform:translateX(450px)}}
@keyframes walk{0%{transform:translateX(-80px)}100%{transform:translateX(900px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.cover{display:none}}
"""
STATIC = "*{animation:none!important}.cover{display:none}.done{opacity:1}"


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


def sparkle(x, y, cls="tw", c=MINT_L):
    return (f'<g class="{cls}" fill="{c}"><rect x="{x}" y="{y-3}" width="2" height="8"/>'
            f'<rect x="{x-3}" y="{y}" width="8" height="2"/></g>')


def card(w, h, r=18):
    return (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="{CARD}" stroke="{LINE}" stroke-width="1.5"/>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="{r}" fill="url(#grid)" opacity=".5"/>')


GRID_DEF = (f'<defs><pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">'
            f'<path d="M24 0H0V24" fill="none" stroke="{LINE}" stroke-width=".5" opacity=".6"/></pattern></defs>')


# ---------------------------------------------------------------- hero
def hero():
    W, H = 840, 300
    b = [GRID_DEF, card(W, H, 22)]
    b.append(f'<text x="420" y="30" text-anchor="middle" font-family="{MONO}" font-size="10" letter-spacing="3" fill="{MUTED}">CAPIVARA OS / PORTFÓLIO</text>')
    b.append(f'<line x1="24" y1="44" x2="816" y2="44" stroke="{LINE}"/>')
    # texto
    b.append(f'<text x="44" y="82" font-family="{MONO}" font-size="11" letter-spacing="2.5" fill="{MINT}">FIND BE TECH // MODO DEV</text>')
    b.append(f'<text x="42" y="124" font-family="{SANS}" font-size="38" font-weight="800" fill="{TEXT}">olá, eu sou o Federico</text>')
    b.append(f'<text x="44" y="152" font-family="{SANS}" font-size="15" fill="{MUTED}">Federico Martinez · fundador da Find Be Tech</text>')
    b.append(f'<text x="44" y="180" font-family="{SANS}" font-size="16" fill="{MINT_L}">tecnologia que conecta pessoas e soluções.</text>')
    # terminal
    tx, ty, tw, th = 44, 198, 420, 70
    b.append(f'<rect x="{tx}" y="{ty}" width="{tw}" height="{th}" rx="10" fill="{BG}" stroke="{LINE}"/>')
    b.append(f'<text x="{tx+14}" y="{ty+20}" font-family="{MONO}" font-size="11" fill="{MUTED}">federico@capivara-os:~</text>')
    b.append(f'<text x="{tx+14}" y="{ty+40}" font-family="{MONO}" font-size="13" fill="{MINT}">❯ <tspan fill="{TEXT}">elo01 --gerar-escala domingo</tspan></text>')
    # "digitacao": um retangulo da cor do terminal desliza e revela o comando;
    # o clip impede que ele apareca fora do terminal.
    b.append(f'<clipPath id="term"><rect x="{tx+1}" y="{ty+1}" width="{tw-2}" height="{th-2}" rx="9"/></clipPath>')
    b.append(f'<g clip-path="url(#term)"><g class="cover"><rect x="{tx+30}" y="{ty+27}" width="380" height="18" fill="{BG}"/></g></g>')
    b.append(f'<text class="done" x="{tx+14}" y="{ty+59}" font-family="{MONO}" font-size="12" fill="{AMBER}">✓ escala pronta · bom culto!</text>')
    b.append(f'<rect class="caret" x="{tx+tw-26}" y="{ty+30}" width="8" height="14" fill="{MINT}"/>')
    # mascote
    cx, cy = 660, 160
    b.append(f'<circle cx="{cx}" cy="{cy}" r="100" fill="{CARD2}" stroke="{LINE}"/>')
    b.append(capy(cx - 12 * 7, cy - 14 * 7 - 4, 7))
    b += [sparkle(545, 80), sparkle(780, 100, "tw2"), sparkle(770, 240), sparkle(560, 250, "tw2", AMBER)]
    b.append(f'<text x="{cx}" y="285" text-anchor="middle" font-family="{MONO}" font-size="9.5" letter-spacing="2.5" fill="{MINT}">MASCOTE / CAPIVARA DEV</text>')
    b.append(f'<text x="44" y="289" font-family="{MONO}" font-size="9.5" letter-spacing="2" fill="{MUTED}">PYTHON · JAVA · SQL · RUST</text>')
    write("hero", W, H, "".join(b), "Federico Martinez, fundador da Find Be Tech, com a capivara dev de óculos escuros")


# ---------------------------------------------------------------- logo dos elos
def elo_logo(x, y, s=1.0):
    g = (f'<defs><linearGradient id="ring" x1="0" y1="0" x2="1" y2="1">'
         f'<stop offset="0" stop-color="{MINT_L}"/><stop offset="1" stop-color="#2fa77a"/></linearGradient></defs>')
    rings = (f'<rect x="0" y="0" width="70" height="96" rx="35" fill="none" stroke="url(#ring)" stroke-width="16"/>'
             f'<rect x="44" y="0" width="70" height="96" rx="35" fill="none" stroke="url(#ring)" stroke-width="16"/>')
    return g + f'<g transform="translate({x} {y}) scale({s})">{rings}</g>'


# ---------------------------------------------------------------- projetos
def project_card(name, kicker, title, lines, chips, art):
    W, H = 840, 210
    b = [GRID_DEF, card(W, H)]
    b.append(f'<rect class="pulse" x="22" y="28" width="4" height="154" rx="2" fill="{MINT}"/>')
    b.append(f'<text x="44" y="44" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{MINT}">{kicker}</text>')
    b.append(f'<text x="43" y="84" font-family="{SANS}" font-size="32" font-weight="800" fill="{TEXT}">{title}</text>')
    for i, ln in enumerate(lines):
        b.append(f'<text x="44" y="{114 + i*22}" font-family="{SANS}" font-size="15" fill="{MUTED}">{ln}</text>')
    x = 44
    for c in chips:
        wch = 16 + len(c) * 7.4
        b.append(f'<rect x="{x}" y="160" width="{wch}" height="24" rx="12" fill="{CARD2}" stroke="{LINE}"/>')
        b.append(f'<text x="{x + wch/2}" y="176" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{MINT_L}">{c}</text>')
        x += wch + 8
    b.append(art)
    write(name, W, H, "".join(b), title)


def projects():
    art_elo = (f'<rect x="640" y="30" width="160" height="150" rx="28" fill="#0c1a15" stroke="{LINE}"/>'
               + elo_logo(663, 52, 1.0) + sparkle(790, 44) + sparkle(650, 170, "tw2", AMBER))
    project_card(
        "proj-elo01", "01 / PRODUTO / EM CONSTRUÇÃO", "Elo01",
        ["Plataforma web e mobile de escalas para igrejas:",
         "ministérios e voluntários organizados num só lugar."],
        ["web", "mobile", "acesso antecipado"], art_elo)

    # Find Be Tech: trilho find -> design -> build -> evolve com destaque andando
    steps = ["find", "design", "build", "evolve"]
    W, H = 840, 210
    b = [GRID_DEF, card(W, H)]
    b.append(f'<rect class="pulse" x="22" y="28" width="4" height="154" rx="2" fill="{MINT}"/>')
    b.append(f'<text x="44" y="44" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{MINT}">02 / ESTÚDIO / FUNDADOR</text>')
    b.append(f'<text x="43" y="84" font-family="{SANS}" font-size="32" font-weight="800" fill="{TEXT}">Find Be Tech</text>')
    b.append(f'<text x="44" y="114" font-family="{SANS}" font-size="15" fill="{MUTED}">Estúdio de tecnologia: plataformas digitais que resolvem</text>')
    b.append(f'<text x="44" y="136" font-family="{SANS}" font-size="15" fill="{MUTED}">problemas reais, conectam pessoas e ajudam negócios a crescer.</text>')
    # trilho
    b.append(f'<g class="step"><rect x="40" y="154" width="140" height="34" rx="17" fill="{MINT}" opacity=".22"/></g>')
    for i, s in enumerate(steps):
        x = 44 + i * 150
        b.append(f'<rect x="{x}" y="158" width="132" height="26" rx="13" fill="none" stroke="{LINE}"/>')
        b.append(f'<text x="{x+66}" y="175" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MINT_L}">{i+1}. {s}</text>')
        if i < 3:
            b.append(f'<text x="{x+141}" y="176" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{MUTED}">›</text>')
    b.append(f'<text x="796" y="44" text-anchor="end" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="{MUTED}">findbetech.com.br</text>')
    b.append(capy(700, 66, 3.4))
    b += [sparkle(680, 80, "tw2"), sparkle(800, 150)]
    write("proj-findbetech", W, H, "".join(b), "Find Be Tech")


# ---------------------------------------------------------------- tecnologias
def tech():
    items = [("Python", "#3776AB", "#FFD43B"), ("Java", "#E76F00", "#5382A1"),
             ("SQL", "#4FA3E0", "#A6E1FF"), ("Rust", "#DEA584", "#B7410E")]
    W, H = 840, 130
    b = [GRID_DEF, card(W, H)]
    b.append(f'<text x="34" y="36" font-family="{MONO}" font-size="10.5" letter-spacing="2.5" fill="{MINT}">STACK PRINCIPAL</text>')
    for i, (n, c1, c2) in enumerate(items):
        x = 34 + i * 198
        b.append(f'<rect x="{x}" y="54" width="180" height="50" rx="12" fill="{CARD2}" stroke="{LINE}"/>')
        # icone pixel 4x4 em duas cores
        for dx, dy, col in [(0, 0, c1), (8, 0, c2), (0, 8, c2), (8, 8, c1)]:
            b.append(f'<rect x="{x+16+dx}" y="{71+dy}" width="8" height="8" fill="{col}" shape-rendering="crispEdges"/>')
        b.append(f'<text x="{x+48}" y="85" font-family="{SANS}" font-size="17" font-weight="700" fill="{TEXT}">{n}</text>')
    write("tech", W, H, "".join(b), "Stack: Python, Java, SQL e Rust")


# ---------------------------------------------------------------- botoes
def button(name, label, w=None, primary=False):
    w = w or int(58 + len(label) * 8.6)
    H = 44
    fill = MINT if primary else CARD2
    fg = BG if primary else MINT_L
    b = [f'<rect x="1" y="6" width="{w-2}" height="32" rx="16" fill="{fill}" stroke="{MINT if primary else LINE}" stroke-width="1.5"/>',
         f'<text x="18" y="27" font-family="{SANS}" font-size="14" font-weight="600" fill="{fg}">{label}</text>',
         f'<g class="arrow"><path d="M{w-30} 22h12m-5-5 5 5-5 5" fill="none" stroke="{fg}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></g>']
    write(name, w, H, "".join(b), label)


# ---------------------------------------------------------------- rodape
def footer():
    W, H = 840, 110
    b = [f'<line x1="0" y1="96" x2="{W}" y2="96" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 6"/>']
    b.append(f'<g class="walk"><g class="walkbob">{capy(0, 14, 2.9)}</g></g>')
    b.append(f'<text x="420" y="40" text-anchor="middle" font-family="{MONO}" font-size="11" letter-spacing="3" fill="{MUTED}">VALEU PELA VISITA · ATÉ A PRÓXIMA</text>')
    b += [sparkle(250, 34), sparkle(600, 34, "tw2", AMBER)]
    write("footer", W, H, "".join(b), "Capivara dev andando pelo rodapé")


README = """<p align="right">
  <a href="{other_md}"><img src="assets/{motion_btn}.svg" alt="{motion_alt}" height="44"></a>
</p>

<p align="center">
  <img src="assets/hero{s}.svg" width="100%" alt="olá, eu sou o Federico: fundador da Find Be Tech, com a capivara dev de óculos escuros">
</p>

# Federico Martinez

**Fundador da [Find Be Tech](https://findbetech.com.br) · desenvolvedor**

Construo plataformas digitais que resolvem problemas reais e conectam pessoas.
Hoje o foco é o **Elo01**, uma plataforma de escalas para igrejas.

<p>
  <a href="#projetos-em-destaque"><img src="assets/nav-projetos{s}.svg" alt="Projetos" height="44"></a>
  <a href="#tecnologias"><img src="assets/nav-tecnologias{s}.svg" alt="Tecnologias" height="44"></a>
  <a href="#contato"><img src="assets/nav-contato{s}.svg" alt="Contato" height="44"></a>
</p>

## Projetos em destaque

### 01 / Elo01

<a href="https://findbetech.com.br"><img src="assets/proj-elo01{s}.svg" width="100%" alt="Elo01: plataforma web e mobile de escalas para igrejas"></a>

Plataforma web e mobile de escalas para igrejas: ministérios e voluntários organizados num só lugar.

**Status:** em construção, com acesso antecipado · repositório privado

<a href="https://findbetech.com.br"><img src="assets/btn-site{s}.svg" alt="Ver o site" height="44"></a>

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
  <img src="assets/footer{s}.svg" width="100%" alt="">
</p>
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
