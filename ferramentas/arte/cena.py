"""Cena da amostra: a vila de Kora numa tarde clara, num quadro de feltro costurado. O eucalipto à esquerda (o coala
mora nele), o Pipo planando de um galho para a vila, a Dona Lurdes na frente da padaria dela, a farmácia, o posto de
saúde e o ônibus 110 parado no ponto. Janelas e portas são blocos de cantos redondos, como peças de uma tela de app."""
import sys, random, math
from feltro import *
from shapely import affinity
import bichos
import feltro

W, H = 1440, 900
SANS = "'Nunito Sans', 'Segoe UI', system-ui, sans-serif"
TIT = "'Outfit', 'Trebuchet MS', system-ui, sans-serif"
CALCADA, RUA = "#d6cab3", "#b8a98d"
Y_GRAMA, Y_CALCADA, Y_RUA = 372, 640, 692


def rotulo(cx, cy, t, k, tam=24, cor=MARINHO, fundo=CREME, larg=None):
    """etiqueta de feltro creme costurada, com texto marinho"""
    w = larg or (len(t) * tam * .6 + 38)
    s = peca(R(cx - w / 2, cy - tam * .95, w, tam * 1.9, 10), fundo, k, recuo=4, ponto="4 4", larg=1.6, liso=True)
    return s + bordado(cx, cy + tam * .36, t, tam, cor, k)


def eucalipto(k):
    """tronco e galhos numa peça só (uma costura só em volta), casca que descasca em placas, folhas compridas pendentes"""
    tronco = galho([(196, 646), (206, 520), (200, 420), (214, 330)], 96, 64)
    raiz = U(tronco, galho([(176, 596), (142, 650)], 40, 26), galho([(218, 596), (254, 650)], 40, 26), R(150, 600, 96, 54, 22)).buffer(8).buffer(-8)
    g1 = galho([(214, 352), (320, 314), (420, 294), (500, 284)], 42, 16)
    g2 = galho([(206, 344), (140, 262), (96, 190)], 38, 15)
    g3 = galho([(218, 330), (246, 230), (270, 140)], 38, 14)
    arvore = U(raiz, g1, g2, g3).buffer(10).buffer(-10)
    s = sombra_chao(196, 650, 120, 14, .28)
    s += peca(arvore, bichos.GALHO, k, recuo=8)
    # casca que descasca em faixas compridas (eucalipto)
    r = random.Random(4)
    for (x, y0, y1, c) in ((178, 610, 470, "#c9b48a"), (214, 560, 400, "#a39d93"), (196, 440, 340, "#b8ab92"), (226, 640, 560, "#8f8a82")):
        faixa = galho([(x, y0), (x + r.uniform(-6, 6), (y0 + y1) / 2), (x + r.uniform(-4, 4), y1)], 14, 6).intersection(tronco.buffer(-10))
        if not faixa.is_empty:
            s += peca(faixa, c, k, miudo=True, costura=False)
    return s, arvore


def folhas(k):
    """cachos de folhas de eucalipto: compridas, estreitas, em foice, penduradas para baixo"""
    s = ""
    r = random.Random(7)
    cachos = [(500, 282, 9), (470, 288, 6), (440, 292, 6), (300, 318, 5), (330, 312, 4), (96, 190, 9), (118, 222, 6), (150, 268, 6), (270, 140, 9), (258, 176, 6), (248, 214, 6), (180, 300, 5), (408, 298, 4)]
    for (x, y, n) in cachos:
        for i in range(n):
            a = -38 + i * (76 / max(1, n - 1)) + r.uniform(-6, 6)
            f = folha_euca(x + r.uniform(-8, 8), y + r.uniform(-4, 6), a, comp=r.uniform(54, 72), larg=r.uniform(10, 13), curv=r.choice([-.3, .3]))
            s += peca(f, r.choice([EUCA, "#8fb0aa", "#6f908b"]), k, costura=False, miudo=True)
            nerv = f.centroid
            s += f'<path d="M{x:.0f} {y:.0f} L{nerv.x:.1f} {nerv.y:.1f}" stroke="#4a6560" stroke-width="1.4" stroke-dasharray="3 3" opacity=".8"/>'
    return s


def janela(x, y, w, h, k, cor=CEU):
    s = peca(R(x, y, w, h, 10), cor, k, recuo=4, ponto="4 4", larg=1.6, linha=CREME)
    s += f'<path d="M{x + w/2} {y + 5} V{y + h - 5}" stroke="{CREME}" stroke-width="3" opacity=".75"/>'
    return s


def pao(x, y, k, sc=1):
    s = peca(E(x, y, 22 * sc, 11 * sc), "#d9a25f", k, miudo=True, costura=False)
    for i in (-1, 0, 1):
        s += f'<path d="M{x + i*9*sc - 4*sc:.1f} {y - 6*sc:.1f} l{6*sc:.1f} {11*sc:.1f}" stroke="#8a5a2b" stroke-width="2.4" stroke-linecap="round"/>'
    return s


def padaria(x, k):
    w, h = 240, 234
    y = Y_CALCADA - h
    s = sombra_chao(x + w / 2, Y_CALCADA + 2, w * .55, 12)
    s += peca(P([(x - 16, y + 8), (x + w / 2, y - 66), (x + w + 16, y + 8)]), MARINHO, k, recuo=7, linha=CREME)
    s += peca(R(x, y, w, h, 18), CREME, k, recuo=8)
    s += rotulo(x + w / 2, y + 30, "Padaria", k, fundo="#f0d6a8")
    # vitrine com pães
    s += peca(R(x + 100, y + 110, 122, 92, 12), CEU, k, recuo=5, ponto="4 4", linha=CREME)
    s += peca(R(x + 106, y + 170, 110, 8, 3), "#c7b79c", k, miudo=True, costura=False)
    s += pao(x + 134, y + 160, k) + pao(x + 186, y + 160, k) + pao(x + 160, y + 136, k, .8)
    # toldo listrado de bordas em onda, sobre vitrine e porta
    ty = y + 70
    for i in range(8):
        seg = U(R(x + 10 + i * 27.5, ty, 27.5, 26, 0), C(x + 10 + i * 27.5 + 13.75, ty + 26, 13.75))
        s += peca(seg, CORAL if i % 2 == 0 else CREME, k, costura=False, miudo=True)
    s += ponto_corrido([(x + 14, ty + 6), (x + w - 14, ty + 6)], larg=1.6, ponto="5 4", k=k)
    # porta
    s += peca(R(x + 22, y + 104, 60, h - 104, 14), CORAL_E, k, recuo=5, linha=CREME, ponto="4 4")
    s += f'<circle cx="{x + 70}" cy="{y + 176}" r="4" fill="{CREME}"/>'
    return s


def farmacia(x, k):
    w, h = 180, 260
    y = Y_CALCADA - h
    s = sombra_chao(x + w / 2, Y_CALCADA + 2, w * .55, 12)
    s += peca(R(x - 8, y - 22, w + 16, 30, 8), "#2e4472", k, recuo=5, linha=CREME)  # platibanda
    s += peca(R(x, y, w, h, 16), MARINHO, k, recuo=8, linha=CREME)
    s += rotulo(x + w / 2, y + 38, "Farmácia", k)
    # placa da cruz verde (sinal de farmácia), na parede
    s += peca(C(x + w / 2, y + 94, 26), CREME, k, recuo=4, ponto="4 4", larg=1.6)
    s += peca(U(R(x + w / 2 - 7, y + 75, 14, 38, 3), R(x + w / 2 - 19, y + 87, 38, 14, 3)), "#3f9a5e", k, miudo=True, costura=False)
    s += janela(x + 14, y + 140, 44, 56, k) + janela(x + w - 58, y + 140, 44, 56, k)
    s += peca(R(x + 64, y + 130, 52, h - 130, 14), "#efe2c4", k, recuo=5, ponto="4 4")
    s += f'<circle cx="{x + 106}" cy="{y + 200}" r="4" fill="{MARINHO}"/>'
    return s


def posto(x, k):
    w, h = 268, 196
    y = Y_CALCADA - h
    s = sombra_chao(x + w / 2, Y_CALCADA + 2, w * .55, 12)
    s += peca(P([(x - 14, y + 6), (x + 30, y - 38), (x + w - 30, y - 38), (x + w + 14, y + 6)]), CORAL, k, recuo=7, linha=CREME)
    s += peca(R(x, y, w, h, 18), "#eef2ec", k, recuo=8)
    s += rotulo(x + w / 2, y + 30, "Posto de saúde", k)
    s += janela(x + 18, y + 80, 56, 56, k) + janela(x + 84, y + 80, 56, 56, k)
    s += peca(R(x + 154, y + 66, 68, h - 66, 14), SALVIA, k, recuo=5, ponto="4 4", linha=CREME)
    s += f'<circle cx="{x + 210}" cy="{y + 140}" r="4" fill="{CREME}"/>'
    # coração na porta
    cx, cy = x + 188, y + 96
    s += peca(U(C(cx - 9, cy - 6, 11), C(cx + 9, cy - 6, 11), P([(cx - 19, cy - 1), (cx, cy + 18), (cx + 19, cy - 1)])), CORAL, k, miudo=True, costura=False)
    return s


def ponto_onibus(x, k):
    """placa do 110 num poste que nasce da calçada, com base própria"""
    s = sombra_chao(x, Y_CALCADA + 36, 26, 5)
    s += peca(R(x - 16, Y_CALCADA + 26, 32, 10, 4), "#4e5c70", k, miudo=True, costura=False)
    s += peca(R(x - 5, Y_CALCADA - 70, 10, 100, 4), "#5b6b80", k, costura=False)
    s += peca(C(x, Y_CALCADA - 92, 30), CORAL, k, recuo=5, linha=CREME)
    s += bordado(x, Y_CALCADA - 84, "110", 24, CREME, k)
    return s


def onibus(x, y, k):
    s = sombra_chao(x + 125, y + 122, 140, 9, .3)
    s += peca(U(R(x, y, 230, 96, 22), P([(x + 200, y), (x + 236, y), (x + 266, y + 60), (x + 266, y + 96), (x + 200, y + 96)]).buffer(8).buffer(-8)), CORAL, k, recuo=7, linha=CREME)
    for i in range(3):
        s += peca(R(x + 18 + i * 50, y + 16, 40, 32, 8), CEU, k, costura=False, miudo=True)
    # porta dupla, logo atrás do para-brisa
    s += peca(R(x + 168, y + 14, 34, 74, 7), "#c8dbe6", k, recuo=3, ponto="3 3", larg=1.4, linha=CORAL_E, miudo=True)
    s += f'<path d="M{x + 185} {y + 18} V{y + 84}" stroke="{CORAL_E}" stroke-width="2.4"/>'
    # para-brisa com o motorista e o farol
    s += peca(P([(x + 212, y + 16), (x + 240, y + 16), (x + 258, y + 56), (x + 212, y + 56)]).buffer(4).buffer(-2), CEU, k, costura=False, miudo=True)
    s += f'<path d="M{x + 222} {y + 48} l14 -26" stroke="#e8f1f6" stroke-width="3" stroke-linecap="round" opacity=".8"/>'
    s += peca(E(x + 254, y + 74, 7, 9), "#f6d27a", k, costura=False, miudo=True)
    s += peca(R(x + 2, y + 62, 9, 18, 4), "#b3261e", k, costura=False, miudo=True)
    s += bordado(x + 82, y + 80, "110 · Kora", 21, CREME, k)
    for cx in (x + 54, x + 196):
        s += peca(C(cx, y + 100, 20), "#2f2b2c", k, recuo=4, ponto="4 3", larg=1.3, linha="#8a8580") + f'<circle cx="{cx}" cy="{y + 100}" r="6" fill="#bdb5a8"/>'
    return s


def cena(k="f", ementa=False):
    """ementa=True: versão para o topo da ementa, com o cartão de texto à direita: sem farmácia e posto (ficariam
    atrás do cartão), sol no canto, ônibus à esquerda, sem moldura e tudo 80 px mais alto, para a onda não cortar a rua."""
    feltro.CAMADA[0] = 0
    s = f'<rect width="{W}" height="{H}" fill="{CEU}" filter="url(#{k}-ceu)"/>'
    if ementa:
        s += '<g transform="translate(0 -80)">'
    sx, sy, ss = (1270, 120, 1) if not ementa else (1378, 172, .62)
    vx = 0 if not ementa else -120  # na ementa a vila anda para a esquerda, para nada ficar sob o cartão de texto
    raios = U(*[affinity.rotate(P([(sx - 9 * ss, sy - 64 * ss), (sx, sy - 92 * ss), (sx + 9 * ss, sy - 64 * ss)]), a, origin=(sx, sy)) for a in range(0, 360, 30)])
    s += peca(raios, "#f2c25c", k, costura=False)
    s += peca(C(sx, sy, 62 * ss), "#f6d27a", k, recuo=7 * ss, ponto="6 5")
    s += peca(C(sx, sy, 36 * ss), "#f9e3a3", k, recuo=5, ponto="4 4", larg=1.6)
    for cx, cy, sc in (((900, 110, 1), (560, 80, .75), (1110, 210, .6)) if not ementa else ((560, 160, .75), (640, 120, .5))):
        nuv = U(E(cx, cy, 80 * sc, 26 * sc), C(cx - 30 * sc, cy - 16 * sc, 30 * sc), C(cx + 22 * sc, cy - 22 * sc, 36 * sc))
        s += peca(nuv, CREME, k, recuo=6, ponto="5 5", larg=1.5, linha="#b9c6cf")
    # morros do fundo e gramado
    m1 = P([(-20, 700)] + [(x, Y_GRAMA - 10 - 26 * math.sin(x / 170 + 1)) for x in range(-20, 1461, 20)] + [(1460, 700)])
    m2 = P([(-20, 700)] + [(x, Y_GRAMA + 50 - 18 * math.sin(x / 230)) for x in range(-20, 1461, 20)] + [(1460, 700)])
    s += peca(m1, "#b7d0bd", k, costura=False, camada=1)
    s += peca(m2, "#7fa08a", k, costura=False, camada=1)
    # calçada em placas e rua
    s += peca(R(-20, Y_CALCADA, W + 40, Y_RUA - Y_CALCADA + 10, 0), CALCADA, k, costura=False)
    for x in range(40, 1440, 120):
        s += f'<path d="M{x} {Y_CALCADA + 8} V{Y_RUA - 2}" stroke="#bfb29a" stroke-width="2"/>'
    s += peca(R(-20, Y_RUA, W + 40, H - Y_RUA + 20, 0), RUA, k, costura=False)
    s += peca(R(-20, 846, W + 40, 60 if not ementa else 140, 0), CALCADA, k, costura=False, camada=0)
    for x in range(40, 1420, 70):
        if 540 + vx < x < 790 + vx: continue
        s += peca(R(x, 820, 38, 7, 3), CREME, k, costura=False, miudo=True)
    for i in range(6):
        s += peca(R(566 + vx + i * 34, 700, 20, 142, 4), CREME, k, recuo=3.5, ponto="4 4", larg=1.3, linha="#a89a84")
    bx = 300 if not ementa else -200  # na ementa o bueiro sai de cena (ficava meio escondido sob o cartão)
    s += peca(E(bx, 760, 34, 12), "#6f6455", k, recuo=4, ponto="3 3", larg=1.4, linha="#a8997f")
    for i in range(-2, 3):
        s += f'<path d="M{bx + i * 10} 752 v16" stroke="#4e463c" stroke-width="2.4" stroke-linecap="round"/>'
    # a vila
    feltro.CAMADA[0] = 1
    s += padaria(500 + vx, k)
    if not ementa:
        s += farmacia(790, k)
        s += posto(1026, k)
    s += ponto_onibus(1376, k)
    # poste de luz na calçada, entre a padaria e a farmácia
    s += f'<g transform="translate({vx * 1.17:.0f} 0)">'
    s += sombra_chao(456, Y_CALCADA + 40, 22, 4)
    s += peca(R(446, Y_CALCADA + 30, 20, 10, 4), "#4e5c70", k, miudo=True, costura=False)
    s += peca(R(450, 452, 12, 222, 4), "#5b6b80", k, recuo=3, ponto="4 4", larg=1.3, linha="#9aa6b8")
    s += peca(galho([(456, 456), (456, 440), (430, 436)], 8, 7), "#5b6b80", k, costura=False)
    s += peca(U(R(404, 432, 34, 13, 5), E(421, 447, 11, 5)), "#f6d27a", k, recuo=3, ponto="3 3", larg=1.2, linha="#b8953a", miudo=True)
    s += '</g>'
    feltro.CAMADA[0] = 2
    if not ementa:
        s += f'<g transform="translate(1010 690) scale(1.18)">{onibus(0, 0, k)}</g>'
    # Dona Lurdes na frente da padaria dela, na calçada
    s += sombra_chao(662 + vx, Y_CALCADA + 42, 56, 6, .34)
    s += f'<g transform="translate({662 + vx} {Y_CALCADA + 42 - 64 * .66:.1f}) scale(.66)">{bichos.lurdes(k)}</g>'
    feltro.CAMADA[0] = 2
    # eucalipto, folhas, e o coala sentado no galho, agarrado nele
    arv_svg, arvore = eucalipto(k)
    s += arv_svg
    kx, ks = 360, .46
    ky = 302 - 98 * ks
    s += f'<g transform="translate({kx} {ky:.1f}) scale({ks})">{bichos.koala_tras(k)}</g>'
    s += f'<clipPath id="galho-coala"><rect x="300" y="280" width="120" height="48"/></clipPath>'
    s += f'<g clip-path="url(#galho-coala)">{peca(arvore, bichos.GALHO, k, recuo=8)}</g>'
    s += f'<g transform="translate({kx} {ky:.1f}) scale({ks})">{bichos.koala_frente(k)}</g>'
    s += folhas(k)
    # Pipo saiu da ponta do galho de cima e plana até a vila
    for i, t in enumerate([i / 9 for i in range(9)]):
        px, py = 290 + t * 330, 150 + 110 * t * t
        s += peca(C(px, py, 3.2 + t * 1.6), CORAL, k, costura=False, miudo=True)
    s += f'<g transform="translate(680 278) rotate(-14) scale(.32)">{bichos.pipo(k)}</g>'
    if ementa:
        feltro.CAMADA[0] = 2
        s += f'<g transform="translate(60 718) scale(.9)">{onibus(0, 0, k)}</g>'
        return s + "</g>"
    feltro.CAMADA[0] = 1
    # moldura costurada
    s += f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="18" fill="none" stroke="{MARINHO}" stroke-width="10"/>'
    s += f'<rect x="30" y="30" width="{W-60}" height="{H-60}" rx="10" fill="none" stroke="{CREME}" stroke-width="2.5" stroke-dasharray="10 8"/>'
    return s


def amostra():
    k = "f"
    out = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="1290" viewBox="0 0 {W} 1290">{defs(k)}'
    out += f'<rect width="{W}" height="1290" fill="{CREME}" filter="url(#{k}-fundo)"/>'
    out += f'<clipPath id="quadro"><rect x="10" y="10" width="{W-20}" height="{H-20}" rx="20"/></clipPath><g clip-path="url(#quadro)">{cena(k)}</g>'
    feltro.CAMADA[0] = 2
    fichas = ((260, f'<g transform="translate(-30 -6) scale(.56)">{bichos.koala(k)}</g>', "Koala", "mascote · coala", True),
              (720, f'<g transform="translate(14 -24) scale(.5)">{bichos.pipo(k)}</g>', "Pipo", "aprendiz · petauro-do-açúcar", "galho"),
              (1180, f'<g transform="translate(-6 36) scale(.72)">{bichos.lurdes(k)}</g>', "Dona Lurdes", "padeira · vombate", True))
    for i, (x, svg, nome, papel, chao) in enumerate(fichas):
        cy = 1060
        out += peca(C(x, cy, 128), MARINHO, k, costura=False)
        out += f'<clipPath id="med{i}"><circle cx="{x}" cy="{cy}" r="118"/></clipPath><g clip-path="url(#med{i})">'
        out += f'<rect x="{x - 130}" y="{cy - 130}" width="260" height="260" fill="{CEU}" filter="url(#{k}-ceu)"/>'
        if chao:
            out += peca(R(x - 140, cy + 80, 280, 80, 0), SALVIA, k, costura=False, camada=0)
        if chao == "galho":
            out += peca(galho([(x - 140, cy - 60), (x - 90, cy - 70), (x - 50, cy - 78)], 26, 12), bichos.GALHO, k, recuo=5, ponto="5 4", larg=1.6)
            rr2 = random.Random(3)
            for j in range(5):
                out += peca(folha_euca(x - 52 + rr2.uniform(-3, 3), cy - 76, -40 + j * 20, comp=38, larg=9, curv=.3), rr2.choice([EUCA, "#8fb0aa"]), k, costura=False, miudo=True)
        out += f'<g transform="translate({x} {cy})">{svg}</g></g>'
        out += f'<circle cx="{x}" cy="{cy}" r="122" fill="none" stroke="{CREME}" stroke-width="2.4" stroke-dasharray="8 6"/>'
        out += f'<text x="{x}" y="1232" text-anchor="middle" font-family="{TIT}" font-size="28" font-weight="800" fill="{MARINHO}">{nome}</text>'
        out += f'<text x="{x}" y="1262" text-anchor="middle" font-family="{SANS}" font-size="20" font-weight="700" fill="#5a4a3e">{papel}</text>'
    return out + "</svg>"


if __name__ == "__main__":
    open(sys.argv[1], "w").write(amostra())
