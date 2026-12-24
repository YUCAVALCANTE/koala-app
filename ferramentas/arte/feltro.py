"""Arte do Koala.app: feltro aplicado e costurado. Cada peça é um recorte de feltro (borda felpuda, fibra, espessura com
sombra) preso com ponto corrido de linha. As formas saem de geometria (shapely) para a costura correr por dentro da borda."""
import math, random
from shapely.geometry import Point, Polygon, box, LineString
from shapely import affinity
from shapely.ops import unary_union

LINHA = "#2a2420"      # linha escura
CREME = "#f6efe2"
MARINHO = "#22355e"
CEU = "#9cc0d6"
CORAL = "#e0674e"
CORAL_E = "#a8391f"
SALVIA = "#8fae9a"
EUCA = "#7f9f9a"       # folha de eucalipto, verde-azulado
CINZA = "#9a9a9e"      # pelo do coala
CINZA_E = "#6f6f75"
NARIZ = "#2c2a2e"
BRANCO = "#f4f1ea"
ROSA = "#e6a9a0"
TERRA = "#8a6a4f"
TERRA_E = "#6b4f3a"
AREIA = "#e8d6b5"

def defs(k="f"):
    return f'''<defs>
<filter id="{k}-feltro" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="4.5" xChannelSelector="R" yChannelSelector="G" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.9" numOctaves="3" seed="9" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".42 0 0 0 .66  .42 0 0 0 .66  .42 0 0 0 .66  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="b" operator="in" result="nc"/>
 <feBlend in="nc" in2="b" mode="multiply" result="tex"/>
 <feGaussianBlur in="b" stdDeviation="1.1" result="bl"/>
 <feOffset in="bl" dx="2" dy="2.6" result="so"/>
 <feColorMatrix in="so" type="matrix" values="0 0 0 0 .07  0 0 0 0 .06  0 0 0 0 .1  0 0 0 .5 0" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="tex"/></feMerge>
</filter>
<filter id="{k}-fundo" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="1.5" numOctaves="3" seed="21" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".35 0 0 0 .7  .35 0 0 0 .7  .35 0 0 0 .7  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="SourceGraphic" operator="in" result="nc"/>
 <feBlend in="nc" in2="SourceGraphic" mode="multiply"/>
</filter>
<filter id="{k}-borda" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="4.5" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="{k}-feltro0" x="-10%" y="-10%" width="120%" height="120%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".6" numOctaves="2" seed="13" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="6" xChannelSelector="R" yChannelSelector="G" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="3" seed="31" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".5 0 0 0 .6  .5 0 0 0 .6  .5 0 0 0 .6  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="b" operator="in" result="nc"/>
 <feBlend in="nc" in2="b" mode="multiply" result="tex"/>
 <feGaussianBlur in="b" stdDeviation=".8" result="bl"/>
 <feOffset in="bl" dx="1.5" dy="2" result="so"/>
 <feColorMatrix in="so" type="matrix" values="0 0 0 0 .07  0 0 0 0 .06  0 0 0 0 .1  0 0 0 .3 0" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="tex"/></feMerge>
</filter>
<filter id="{k}-feltro2" x="-15%" y="-15%" width="130%" height="135%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="1.05" numOctaves="2" seed="7" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="4" xChannelSelector="R" yChannelSelector="G" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency="2.6" numOctaves="3" seed="19" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".36 0 0 0 .7  .36 0 0 0 .7  .36 0 0 0 .7  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="b" operator="in" result="nc"/>
 <feBlend in="nc" in2="b" mode="multiply" result="tex"/>
 <feGaussianBlur in="b" stdDeviation="1.6" result="bl"/>
 <feOffset in="bl" dx="2.8" dy="3.6" result="so"/>
 <feColorMatrix in="so" type="matrix" values="0 0 0 0 .07  0 0 0 0 .06  0 0 0 0 .1  0 0 0 .55 0" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="tex"/></feMerge>
</filter>
<filter id="{k}-liso" x="-15%" y="-15%" width="130%" height="130%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="3" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="3.5" xChannelSelector="R" yChannelSelector="G" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency="1.9" numOctaves="2" seed="9" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".14 0 0 0 .89  .14 0 0 0 .89  .14 0 0 0 .89  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="b" operator="in" result="nc"/>
 <feBlend in="nc" in2="b" mode="multiply" result="tex"/>
 <feGaussianBlur in="b" stdDeviation="1.1" result="bl"/>
 <feOffset in="bl" dx="2" dy="2.6" result="so"/>
 <feColorMatrix in="so" type="matrix" values="0 0 0 0 .07  0 0 0 0 .06  0 0 0 0 .1  0 0 0 .45 0" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="tex"/></feMerge>
</filter>
<filter id="{k}-miudo" x="-30%" y="-30%" width="160%" height="160%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="5" result="t"/>
 <feDisplacementMap in="SourceGraphic" in2="t" scale="1.6" xChannelSelector="R" yChannelSelector="G" result="b"/>
 <feTurbulence type="fractalNoise" baseFrequency="2.2" numOctaves="2" seed="9" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".3 0 0 0 .72  .3 0 0 0 .72  .3 0 0 0 .72  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="b" operator="in" result="nc"/>
 <feBlend in="nc" in2="b" mode="multiply" result="tex"/>
 <feOffset in="b" dx="1" dy="1.4" result="so"/>
 <feColorMatrix in="so" type="matrix" values="0 0 0 0 .07  0 0 0 0 .06  0 0 0 0 .1  0 0 0 .55 0" result="sombra"/>
 <feMerge><feMergeNode in="sombra"/><feMergeNode in="tex"/></feMerge>
</filter>
<filter id="{k}-afunda" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="1.2"/></filter>
<filter id="{k}-ceu" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
 <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="41" result="n"/>
 <feColorMatrix in="n" type="matrix" values=".16 0 0 0 .86  .16 0 0 0 .86  .16 0 0 0 .86  0 0 0 0 1" result="nm"/>
 <feComposite in="nm" in2="SourceGraphic" operator="in" result="nc"/>
 <feBlend in="nc" in2="SourceGraphic" mode="multiply"/>
</filter>
<filter id="{k}-bordado" x="-10%" y="-20%" width="120%" height="140%">
 <feDropShadow dx=".8" dy="1.4" stdDeviation=".6" flood-color="#000" flood-opacity=".45"/>
</filter>
<pattern id="{k}-ponto-cheio" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(-38)">
 <rect width="5" height="5" fill="#fff" fill-opacity="0"/><rect width="5" height="1.2" fill="#fff" fill-opacity=".22"/><rect y="2.6" width="5" height=".6" fill="#000" fill-opacity=".12"/>
</pattern>
<filter id="f-sombra-chao"><feGaussianBlur stdDeviation="4"/></filter>
<filter id="{k}-linha" x="-5%" y="-5%" width="110%" height="110%">
 <feDropShadow dx=".6" dy=".9" stdDeviation=".5" flood-color="#000" flood-opacity=".35"/>
</filter>
</defs>'''

def E(cx, cy, rx, ry, rot=0):
    g = affinity.scale(Point(0, 0).buffer(1, 64), rx, ry)
    if rot: g = affinity.rotate(g, rot, origin=(0, 0))
    return affinity.translate(g, cx, cy)

def C(cx, cy, r): return E(cx, cy, r, r)
def R(x, y, w, h, r=0): return box(x + r, y + r, x + w - r, y + h - r).buffer(r, 32) if r else box(x, y, x + w, y + h)
def P(pts): return Polygon(pts)
def U(*gs): return unary_union(gs)
def grossa(pts, w, cap=1):
    """linha grossa (galho, braço, rabo) a partir de pontos"""
    return LineString(pts).buffer(w / 2, cap_style=cap, join_style=1)

def curva(pts, n=24):
    """Catmull-Rom pelos pontos"""
    out = []
    p = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1], p[i], p[i + 1], p[i + 2]
        for t in range(n):
            s = t / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * s + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * s * s + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * s ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out

def galho(pts, w0, w1):
    """galho que afina (de w0 para w1)"""
    cs = curva(pts)
    partes = []
    for i in range(len(cs) - 1):
        f = i / (len(cs) - 1)
        partes.append(LineString([cs[i], cs[i + 1]]).buffer((w0 + (w1 - w0) * f) / 2, cap_style=1))
    return unary_union(partes)

def d(g):
    def anel(c):
        xs = list(c.coords)
        return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in xs) + "Z"
    polys = getattr(g, "geoms", [g])
    out = []
    for p in polys:
        if p.is_empty or not hasattr(p, "exterior"): continue
        out.append(anel(p.exterior))
        out += [anel(i) for i in p.interiors]
    return " ".join(out)

def escurece(cor, f=.32):
    c = cor.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02x%02x%02x" % tuple(int(v * (1 - f)) for v in (r, g, b))

def _pontos(linhas, base, vao, seed):
    """ponto corrido feito à mão: cada ponto e cada vão variam ±15%; devolve os traços e os furos da agulha"""
    r = random.Random(seed)
    tr, furos = [], []
    for ln in linhas:
        L = ln.length
        t = r.uniform(0, vao)
        while t < L:
            a = base * r.uniform(.75, 1.25)
            b = min(L, t + a)
            p, q = ln.interpolate(t), ln.interpolate(b)
            # leve torção da linha
            tr.append(f"M{p.x + r.uniform(-.6, .6):.1f} {p.y + r.uniform(-.6, .6):.1f} L{q.x + r.uniform(-.9, .9):.1f} {q.y + r.uniform(-.9, .9):.1f}")
            furos += [(p.x, p.y), (q.x, q.y)]
            t = b + vao * r.uniform(.7, 1.3)
    return " ".join(tr), furos

def _aneis(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        if p.is_empty: continue
        if hasattr(p, "exterior"):
            out.append(LineString(p.exterior.coords)); out += [LineString(i.coords) for i in p.interiors]
        else:
            out.append(p)
    return out

def costura(linhas, cor=LINHA, larg=2.2, ponto="7 6", k="f", seed=1, furo=None):
    if not isinstance(linhas, list): linhas = _aneis(linhas)
    base, vao = (float(v) for v in ponto.split())
    tr, furos = _pontos(linhas, base, vao, seed)
    if not tr: return ""
    rf = max(.9, larg * .55)
    fs = "".join(f"M{x - rf:.1f} {y:.1f}a{rf:.1f} {rf:.1f} 0 1 0 {2*rf:.1f} 0a{rf:.1f} {rf:.1f} 0 1 0 {-2*rf:.1f} 0" for x, y in furos)
    pts = tr.split(" M")
    fina = " M".join(p for i, p in enumerate(pts) if i % 3 == 1)
    grossa = " M".join(p for i, p in enumerate(pts) if i % 3 != 1)
    if fina and not fina.startswith("M"): fina = "M" + fina
    if grossa and not grossa.startswith("M"): grossa = "M" + grossa
    L = larg * 1.2
    brilho = "#ffffff" if cor not in (CREME, BRANCO, "#8fa3c9") else "#ffffff"
    return (f'<path d="{tr}" fill="none" stroke="#000" stroke-width="{L * 2.4:.2f}" stroke-linecap="round" opacity=".16" filter="url(#{k}-afunda)"/>'
            f'<path d="{fs}" fill="{furo or "#000"}" opacity=".55"/>'
            f'<path d="{grossa}" fill="none" stroke="{cor}" stroke-width="{L:.2f}" stroke-linecap="round" filter="url(#{k}-linha)"/>'
            + (f'<path d="{fina}" fill="none" stroke="{cor}" stroke-width="{L * .78:.2f}" stroke-linecap="round" filter="url(#{k}-linha)"/>' if fina else "")
            + f'<path d="{tr}" fill="none" stroke="{brilho}" stroke-width="{L * .34:.2f}" stroke-linecap="round" opacity=".5" transform="translate(-.5 -.6)"/>')

CAMADA = [1]

def peca(g, cor, k="f", costura_=True, linha=None, recuo=6, ponto="7 6", larg=2.2, extra="", liso=False, miudo=False, costura=None, camada=None):
    """uma peça de feltro: lateral mais escura (espessura), recorte felpudo com sombra e o ponto corrido por dentro.
    camada 0 = fundo (feltro grosso, sombra curta), 1 = meio, 2 = frente (feltro fino, sombra longa)"""
    if costura is not None: costura_ = costura
    if camada is None: camada = CAMADA[0]
    filtro = "miudo" if miudo else ("liso" if liso else ("feltro", "feltro0", "feltro2")[[1, 0, 2].index(camada)])
    dx, dy = (.8, 1.1) if miudo else ((1, 1.4), (1.6, 2.2), (2.2, 3))[camada]
    s = f'<path d="{d(g)}" fill="{escurece(cor)}" transform="translate({dx} {dy})" filter="url(#{k}-{"miudo" if miudo else "borda"})"/>'
    s += f'<path d="{d(g)}" fill="{cor}" filter="url(#{k}-{filtro})" {extra}/>'
    if costura_:
        dentro = g.buffer(-recuo, join_style=1)
        if not dentro.is_empty and dentro.area > 60:
            b = dentro.bounds
            sd = int(b[0] * 7 + b[1] * 13) % 9973
            rr = random.Random(sd)
            pb, pv = (float(v) for v in ponto.split())
            f = rr.uniform(.8, 1.25)
            s += globals()["costura"](dentro, linha or LINHA, larg * rr.uniform(.85, 1.2), f"{pb * f:.1f} {pv * f * rr.uniform(.9, 1.15):.1f}", k, seed=sd, furo=escurece(cor, .7))
    return s

def ponto_corrido(pts, cor=LINHA, larg=2.2, ponto="7 6", k="f", fechado=False):
    cs = curva(pts) if len(pts) > 2 else pts
    if fechado: cs = list(cs) + [cs[0]]
    return costura([LineString(cs)], cor, larg, ponto, k, seed=int(cs[0][0] * 3 + cs[0][1] * 5) % 9973)

def sombra_chao(cx, cy, rx, ry=None, op=.22):
    """sombra de contato no chão"""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry or rx * .16}" fill="#1b1a24" opacity="{op}" filter="url(#f-sombra-chao)"/>'

def folha_euca(x, y, ang, comp=64, larg=11, curv=.25):
    """folha de eucalipto adulta: comprida, estreita, em foice, pendurada pelo pecíolo em (x, y)"""
    pts_e, pts_d = [], []
    n = 16
    for i in range(n + 1):
        t = i / n
        cx = math.sin(t * math.pi) * comp * curv * .5
        cy = t * comp
        w = larg * math.sin(t * math.pi) ** .8 * (1 - .35 * t)
        pts_e.append((cx - w / 2, cy)); pts_d.append((cx + w / 2, cy))
    g = Polygon(pts_e + pts_d[::-1]).buffer(.3)
    return affinity.translate(affinity.rotate(g, ang, origin=(0, 0)), x, y)

def no_frances(x, y, cor=LINHA, r=3.2):
    """nó francês: o ponto bordado que vira olho pequeno ou pinta"""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{cor}"/><circle cx="{x - r*.35:.1f}" cy="{y - r*.35:.1f}" r="{r*.3:.1f}" fill="#fff" opacity=".55"/>'

def conta(x, y, r=6):
    """olho de conta (miçanga preta com brilho)"""
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#141217"/>'
            f'<circle cx="{x - r*.35:.1f}" cy="{y - r*.4:.1f}" r="{r*.32:.1f}" fill="#fff" opacity=".85"/>')

def fiapos(g, cor, n=40, seed=1, comp=7):
    """fiapos soltos na borda (pelo felpudo do coala, franja branca da orelha)"""
    r = random.Random(seed)
    b = g.exterior
    out = []
    for i in range(n):
        p = b.interpolate(r.random(), normalized=True)
        c = g.centroid
        ang = math.atan2(p.y - c.y, p.x - c.x) + r.uniform(-.5, .5)
        L = comp * r.uniform(.6, 1.3)
        out.append(f'<path d="M{p.x:.1f} {p.y:.1f} q{math.cos(ang)*L*.5 + r.uniform(-2,2):.1f} {math.sin(ang)*L*.5 + r.uniform(-2,2):.1f} {math.cos(ang)*L:.1f} {math.sin(ang)*L:.1f}" stroke="{cor}" stroke-width="{r.uniform(1.2, 2.4):.1f}" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def bordado(x, y, t, tam, cor, k="f", fam="'Nunito Sans', system-ui, sans-serif", anc="middle", peso=900):
    """letreiro bordado em ponto cheio: a cor da linha, a trama diagonal dos pontos e o relevo sobre o feltro"""
    t = t.replace("&", "&amp;")
    base = f'x="{x}" y="{y}" text-anchor="{anc}" font-family="{fam}" font-size="{tam}" font-weight="{peso}"'
    return (f'<g filter="url(#{k}-bordado)"><text {base} fill="{cor}" stroke="{cor}" stroke-width="{tam * .025:.2f}" stroke-linejoin="round">{t}</text>'
            f'<text {base} fill="url(#{k}-ponto-cheio)">{t}</text></g>')
