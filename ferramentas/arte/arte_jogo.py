"""Arte das telas do Koala.app, na mesma técnica da amostra aprovada (feltro aplicado e costurado).
Gera SVGs que o render transforma em WebP: os três bichos (fundo transparente), a cena da vila, os medalhões dos
12 mundos e do projeto final, e as texturas de feltro que o CSS usa de fundo.
Uso: python3 arte_jogo.py <pasta-saida>  (escreve <nome>.svg e lista.txt com "nome largura altura transparente")"""
import sys, os, random, math
import feltro
from feltro import *
import bichos, cena

TIT = "'Outfit', 'Trebuchet MS', system-ui, sans-serif"


def svg(w, h, corpo, k="g", fundo=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{defs(k)}'
    if fundo:
        s += f'<rect width="{w}" height="{h}" fill="{fundo}" filter="url(#{k}-fundo)"/>'
    return s + corpo + "</svg>"


# ---------- os bichos, soltos (fundo transparente) ----------
def bicho_koala(k="g"):
    feltro.CAMADA[0] = 2
    corpo = f'<clipPath id="kc"><rect width="480" height="452"/></clipPath><g clip-path="url(#kc)"><g transform="translate(230 260) scale(1.02)">{bichos.koala(k)}</g></g>'
    # o tronco nasce de um tufo de grama costurado, em vez de terminar cortado
    corpo += peca(U(E(360, 452, 96, 20), E(330, 446, 40, 16), E(400, 444, 46, 18)), SALVIA, k, recuo=5, ponto="5 4", larg=1.5, linha="#d9e4d6")
    return svg(480, 480, corpo, k)


def bicho_pipo(k="g"):
    feltro.CAMADA[0] = 2
    return svg(480, 480, f'<g transform="translate(240 190) scale(1.45)">{bichos.pipo(k)}</g>', k)


def bicho_lurdes(k="g"):
    feltro.CAMADA[0] = 2
    s = sombra_chao(180, 322, 110, 10, .25)
    return svg(360, 360, s + f'<g transform="translate(180 {322 - 64 * 1.42:.1f}) scale(1.42)">{bichos.lurdes(k)}</g>', k)


# ---------- objetos de cada mundo ----------
def celular(x, y, w, h, k, tela=CEU, cor=MARINHO):
    s = peca(R(x, y, w, h, w * .16), cor, k, recuo=5, linha="#8ea0c6", ponto="5 4", larg=1.6)
    s += peca(R(x + 8, y + 18, w - 16, h - 36, 8), tela, k, costura=False, miudo=True)
    s += peca(R(x + w / 2 - 10, y + 7, 20, 5, 2.5), "#101a30", k, costura=False, miudo=True)
    return s


def m01(k):  # Pocket: o pedido do posto, celular com lista de requisitos
    s = celular(-50, -84, 100, 168, k, CREME)
    for i in range(4):
        y = -52 + i * 30
        s += peca(R(-30, y, 14, 14, 3), CORAL if i < 2 else "#d6c7ad", k, costura=False, miudo=True)
        if i < 2:
            s += f'<path d="M-27 {y + 7} l4 4 l7 -8" stroke="{CREME}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
        s += peca(R(-10, y + 3, 44 - (i % 2) * 12, 8, 4), "#b9c6d8", k, costura=False, miudo=True)
    s += peca(U(C(56, 50, 26)), CREME, k, recuo=4, ponto="3 3", larg=1.3, linha=CORAL_E)
    s += peca(U(R(50, 34, 12, 32, 2), R(40, 44, 32, 12, 2)), CORAL, k, costura=False, miudo=True)
    return s


def m02(k):  # Screens: a vitrine da padaria em blocos que se rearranjam
    s = peca(R(-96, -70, 120, 150, 14), MARINHO, k, recuo=5, linha="#8ea0c6", ponto="5 4", larg=1.6)
    s += peca(R(-88, -58, 104, 126, 6), CREME, k, costura=False, miudo=True)
    for i in range(3):
        s += peca(R(-80, -50 + i * 40, 88, 32, 5), [CORAL, "#f6d27a", CEU][i], k, recuo=3, ponto="3 3", larg=1.1, linha=CREME, miudo=True)
    s += peca(R(34, -40, 70, 110, 12), MARINHO, k, recuo=4, linha="#8ea0c6", ponto="4 4", larg=1.4)
    s += peca(R(40, -30, 58, 90, 5), CREME, k, costura=False, miudo=True)
    for i in range(2):
        for j in range(2):
            s += peca(R(44 + j * 27, -24 + i * 40, 23, 34, 4), [CORAL, CEU, "#f6d27a", SALVIA][i * 2 + j], k, costura=False, miudo=True)
    return s


def m03(k):  # Dart: caderno de receitas aberto com chaves de código
    s = peca(U(R(-100, -62, 98, 124, 8), R(2, -62, 98, 124, 8)), CREME, k, recuo=6, ponto="5 4", larg=1.6, linha="#b3a697")
    s += f'<path d="M0 -60 V62" stroke="#b3a697" stroke-width="3"/>'
    s += bordado(-52, 22, "{ }", 64, MARINHO, k, fam="'JetBrains Mono', monospace", peso=700)
    for i in range(4):
        s += peca(R(18, -36 + i * 22, 64 - (i % 2) * 18, 8, 4), [CORAL, "#b9c6d8", "#b9c6d8", CORAL][i], k, costura=False, miudo=True)
    s += peca(R(-8, -80, 16, 52, 3), CORAL_E, k, costura=False, miudo=True)
    return s


def m04(k):  # Widgets: a árvore de widgets, blocos ligados por linha
    s = ""
    nos = [(0, -64, 70, CORAL), (-58, 2, 60, CEU), (58, 2, 60, CEU), (-84, 66, 44, "#f6d27a"), (-30, 66, 44, "#f6d27a"), (58, 66, 44, SALVIA)]
    for (a, b) in [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5)]:
        x1, y1 = nos[a][:2]; x2, y2 = nos[b][:2]
        s += ponto_corrido([(x1, y1 + 14), (x2, y2 - 14)], cor=MARINHO, larg=2.4, ponto="5 4", k=k)
    for x, y, w, c in nos:
        s += peca(R(x - w / 2, y - 18, w, 36, 9), c, k, recuo=4, ponto="3 3", larg=1.2, linha=MARINHO if c != CORAL else CREME, miudo=True)
    return s


def m05(k):  # State: o contador do carrinho com − e +
    s = peca(R(-96, -50, 192, 100, 50), CREME, k, recuo=6, ponto="5 4", larg=1.6, linha="#b3a697")
    for x, sinal, c in ((-56, "−", "#b9c6d8"), (56, "+", CORAL)):
        s += peca(C(x, 0, 30), c, k, recuo=4, ponto="3 3", larg=1.2, linha=CREME if c == CORAL else MARINHO, miudo=True)
        s += bordado(x, 13, sinal, 40, CREME if c == CORAL else MARINHO, k)
    s += bordado(0, 18, "3", 52, MARINHO, k)
    return s


def m06(k):  # Routes: placa de caminho com duas setas
    s = peca(R(-8, -70, 16, 160, 4), TERRA, k, recuo=3, ponto="4 4", larg=1.2, linha="#c9a983")
    s += peca(P([(-90, -68), (50, -68), (78, -46), (50, -24), (-90, -24)]).buffer(5).buffer(-3), CORAL, k, recuo=5, linha=CREME, ponto="4 4", larg=1.4)
    s += peca(P([(90, -10), (-50, -10), (-78, 12), (-50, 34), (90, 34)]).buffer(5).buffer(-3), CEU, k, recuo=5, linha=MARINHO, ponto="4 4", larg=1.4)
    s += peca(R(-40, 0, 80, 4, 2), MARINHO, k, costura=False, miudo=True) if False else ""
    for i in range(3):
        s += peca(C(-50 + i * 26, -46, 6), CREME, k, costura=False, miudo=True)
        s += peca(R(-20, -4 + i * 10, 76 - i * 16, 5, 2.5), MARINHO, k, costura=False, miudo=True)
    return s


def m07(k):  # Forms: prancheta com campos e o ✓
    s = peca(R(-70, -84, 140, 172, 12), TERRA, k, recuo=5, ponto="5 4", larg=1.5, linha="#c9a983")
    s += peca(R(-56, -66, 112, 142, 6), CREME, k, costura=False, miudo=True)
    s += peca(R(-26, -92, 52, 20, 6), "#5b6b80", k, costura=False, miudo=True)
    for i in range(3):
        y = -50 + i * 36
        s += peca(R(-44, y, 88, 24, 6), "#fffdf8", k, recuo=3, ponto="3 3", larg=1.1, linha=MARINHO if i != 1 else CORAL_E, miudo=True)
    s += peca(C(50, 64, 24), SALVIA, k, recuo=3, ponto="3 3", larg=1.1, linha=CREME, miudo=True)
    s += f'<path d="M40 64 l7 7 l13 -15" stroke="{CREME}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return s


def m08(k):  # Storage: gaveteiro com etiquetas
    s = peca(R(-80, -84, 160, 172, 12), "#c79a63", k, recuo=6, ponto="5 4", larg=1.6, linha="#7a5530")
    for i in range(3):
        y = -70 + i * 52
        s += peca(R(-66, y, 132, 44, 7), "#e0b57f", k, recuo=4, ponto="3 3", larg=1.1, linha="#7a5530", miudo=True)
        s += peca(R(-24, y + 14, 48, 16, 4), CREME, k, costura=False, miudo=True)
        s += peca(C(0, y + 36, 4), MARINHO, k, costura=False, miudo=True)
    return s


def m09(k):  # Network: a placa do 110 recebendo sinal
    s = peca(R(-6, -30, 12, 120, 4), "#5b6b80", k, costura=False)
    s += peca(C(0, -40, 46), CORAL, k, recuo=5, linha=CREME)
    s += bordado(0, -26, "110", 36, CREME, k)
    for i, r in enumerate((70, 92)):
        s += f'<path d="M{r * math.cos(math.radians(-60)):.1f} {-40 + r * math.sin(math.radians(-60)):.1f} A{r} {r} 0 0 1 {r * math.cos(math.radians(-15)):.1f} {-40 + r * math.sin(math.radians(-15)):.1f}" stroke="{MARINHO}" stroke-width="7" fill="none" stroke-linecap="round" opacity="{.9 - i * .25}"/>'
    return s


def m10(k):  # Permissions: cadeado e chave
    s = peca(galho([(-34, -10), (-34, -56), (0, -78), (34, -56), (34, -10)], 16, 16), "#8a8f99", k, costura=False)
    s += peca(R(-62, -14, 124, 100, 16), "#f6d27a", k, recuo=6, ponto="5 4", larg=1.6, linha="#9a7a28")
    s += peca(U(C(0, 26, 13), P([(-7, 30), (7, 30), (10, 60), (-10, 60)])), MARINHO, k, costura=False, miudo=True)
    return s


def m11(k):  # Inclusive: óculos sobre a letra grande
    s = bordado(0, 52, "Aa", 120, MARINHO, k, fam=TIT, peso=800)
    for x in (-40, 40):
        s += f'<circle cx="{x}" cy="-50" r="30" fill="#cfe3ee" fill-opacity=".5" stroke="{CORAL_E}" stroke-width="7"/>'
    s += f'<path d="M-10 -52 q10 -8 20 0" stroke="{CORAL_E}" stroke-width="6" fill="none"/>'
    return s


def m12(k):  # Release: caixa entregue com laço, pronta para a loja
    s = peca(R(-80, -30, 160, 112, 8), "#c79a63", k, recuo=6, ponto="5 4", larg=1.6, linha="#7a5530")
    s += peca(R(-88, -52, 176, 30, 8), "#d8ab73", k, recuo=4, ponto="4 4", larg=1.3, linha="#7a5530")
    s += peca(R(-12, -52, 24, 134, 3), CORAL, k, costura=False, miudo=True)
    s += peca(U(E(-24, -64, 24, 13, rot=20), E(24, -64, 24, 13, rot=-20)), CORAL, k, recuo=3, ponto="3 3", larg=1.1, linha=CREME, miudo=True)
    s += peca(C(0, -60, 9), CORAL_E, k, costura=False, miudo=True)
    return s


def projeto(k):  # Projeto final: o app da vila, com as quatro casas na tela
    s = celular(-62, -96, 124, 192, k, CREME)
    cores = [(CORAL, "#f6d27a"), (MARINHO, SALVIA), ("#d9e4ee", CORAL), (CORAL, CEU)]
    for i in range(4):
        x, y = -46 + (i % 2) * 48, -66 + (i // 2) * 72
        a, b = cores[i]
        s += peca(R(x, y, 44, 60, 8), a, k, recuo=3, ponto="3 3", larg=1, linha=CREME, miudo=True)
        s += peca(R(x + 13, y + 30, 18, 30, 4), b, k, costura=False, miudo=True)
    s += peca(C(70, -70, 26), "#f6d27a", k, recuo=4, ponto="3 3", larg=1.2, linha="#9a7a28", miudo=True)
    s += bordado(70, -60, "★", 30, CORAL_E, k)
    return s


MUNDOS = [m01, m02, m03, m04, m05, m06, m07, m08, m09, m10, m11, m12]


def medalhao(obj, k="g", cor_fundo=CEU):
    feltro.CAMADA[0] = 2
    s = peca(C(150, 150, 140), MARINHO, k, costura=False)
    s += f'<clipPath id="mc"><circle cx="150" cy="150" r="130"/></clipPath><g clip-path="url(#mc)">'
    s += f'<rect x="10" y="10" width="280" height="280" fill="{cor_fundo}" filter="url(#{k}-ceu)"/>'
    s += peca(R(0, 236, 300, 80, 0), SALVIA, k, costura=False, camada=0)
    s += f'<g transform="translate(150 146)">{obj(k)}</g></g>'
    s += f'<circle cx="150" cy="150" r="134" fill="none" stroke="{CREME}" stroke-width="2.6" stroke-dasharray="8 6"/>'
    return svg(300, 300, s, k)


# ---------- texturas do CSS ----------
def textura(cor, k="t", tam=360):
    return svg(tam, tam, "", k, fundo=cor)


def cena_vila(k="f", ementa=False):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{cena.W}" height="{cena.H}" viewBox="0 0 {cena.W} {cena.H}">{defs(k)}'
    return s + f'<clipPath id="q"><rect width="{cena.W}" height="{cena.H}"/></clipPath><g clip-path="url(#q)">{cena.cena(k, ementa)}</g></svg>'


if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    itens = [("koala", bicho_koala(), 480, 480, 1), ("pipo", bicho_pipo(), 480, 480, 1), ("lurdes", bicho_lurdes(), 360, 360, 1),
             ("cena-kora", cena_vila(), cena.W, cena.H, 0), ("projeto", medalhao(projeto, cor_fundo="#f2d3a5"), 300, 300, 1),
             ("feltro-creme", textura(CREME), 360, 360, 0), ("feltro-papel", textura("#fbf5ea"), 360, 360, 0), ("feltro-marinho", textura(MARINHO), 360, 360, 0)]
    for i, f in enumerate(MUNDOS):
        itens.append((f"mundo-{i + 1:02d}", medalhao(f), 300, 300, 1))
    with open(os.path.join(out, "lista.txt"), "w") as l:
        for nome, s, w, h, tr in itens:
            open(os.path.join(out, nome + ".svg"), "w").write(s)
            l.write(f"{nome} {w} {h} {tr}\n")
    print(len(itens), "peças")
