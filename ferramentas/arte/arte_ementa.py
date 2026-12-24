"""Mapas de feltro da ementa do Koala.app: quatro eucaliptos (as quatro árvores/atos), com um galho-plataforma
costurado embaixo de cada mundo. As posições vêm de conteudo/cenario.json (pontos dos mundos e dos rótulos dos atos).
Uso: python3 arte_ementa.py <cenario.json> <pasta-saida>"""
import sys, os, json, random, math
import feltro
from feltro import *
import bichos

def eucalipto(xt, y_topo, y_chao, larg, k, seed):
    r = random.Random(seed); s = ""
    tronco = galho([(xt, y_chao + 30), (xt + r.uniform(-6, 6), (y_topo + y_chao) / 2), (xt + r.uniform(-4, 4), y_topo)], larg, larg * .6)
    return tronco

def mapa(W, H, pontos, atos, k="m", vertical=False):
    feltro.CAMADA[0] = 1
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs(k)}'
    s += f'<rect width="{W}" height="{H}" fill="{CEU}" filter="url(#{k}-ceu)"/>'
    r = random.Random(5)
    # nuvens
    for i in range(int(H / 260) + 2):
        cx, cy, sc = r.uniform(40, W - 40), r.uniform(30, H - 200), r.uniform(.5, .9)
        nuv = U(E(cx, cy, 70 * sc, 22 * sc), C(cx - 26 * sc, cy - 14 * sc, 26 * sc), C(cx + 20 * sc, cy - 20 * sc, 31 * sc))
        s += peca(nuv, CREME, k, recuo=5, ponto="5 5", larg=1.4, linha="#b9c6cf")
    # morros e chão
    if not vertical:
        m1 = P([(-20, H)] + [(x, H - 170 - 24 * math.sin(x / 150 + 1)) for x in range(-20, W + 21, 20)] + [(W + 20, H)])
        m2 = P([(-20, H)] + [(x, H - 90 - 14 * math.sin(x / 200)) for x in range(-20, W + 21, 20)] + [(W + 20, H)])
        s += peca(m1, "#b7d0bd", k, costura=False) + peca(m2, "#7fa08a", k, costura=False)
    # cada ato: um eucalipto; os mundos do ato ficam em galhos que saem do tronco
    grupos = [pontos[i:i + 3] for i in range(0, len(pontos), 3)]
    feltro.CAMADA[0] = 2
    for a, (ax, ay) in enumerate(atos):
        g = grupos[a]
        if vertical:
            topo, chao = ay + 40, max(p[1] for p in g) + 84
            xt = W / 2
            s += peca(E(xt, chao + 18, 150, 36), "#b7d0bd", k, recuo=6, ponto="5 5", larg=1.4, linha="#e6efe8", camada=0)
            s += peca(E(xt + 10, chao + 26, 110, 22), "#7fa08a", k, costura=False, camada=0)
        else:
            topo, chao = ay + 50, H - 60
            xt = sum(p[0] for p in g) / 3 + (40 if a % 2 else -10)
            xt = ax
        s += sombra_chao(xt, chao + 26, 70, 9, .3)
        tronco = U(galho([(xt, chao + 20), (xt + 4, (topo + chao) / 2), (xt - 3, topo)], 46, 26),
                   P([(xt - 23, chao - 60), (xt - 52, chao + 26), (xt + 56, chao + 26), (xt + 23, chao - 60)]).buffer(6).buffer(-6))
        ramos = []
        for (px, py) in g:
            ramos.append(galho([(xt, py + 58), ((xt + px) / 2, py + 52), (px, py + 46)], 22, 16))
        arv = U(tronco, *ramos).buffer(8).buffer(-8)
        s += peca(arv, bichos.GALHO, k, recuo=7, ponto="6 5", larg=1.8)
        # casca descascando
        for j in range(3):
            yy = topo + 60 + j * (chao - topo - 80) / 3
            faixa = galho([(xt - 8 + j * 6, yy), (xt - 6 + j * 6, yy + 60)], 9, 5).intersection(tronco.buffer(-8))
            if not faixa.is_empty:
                s += peca(faixa, ["#c9b48a", "#a39d93", "#b8ab92"][j], k, miudo=True, costura=False)
        # copa: uma copa larga de feltro com folhas de eucalipto por cima, e cachos pendendo dos galhos
        cw = 120 if not vertical else 110
        copa = U(E(xt, topo + 10, cw, 52), E(xt - cw * .55, topo + 34, cw * .55, 40), E(xt + cw * .55, topo + 30, cw * .55, 42))
        s += peca(copa, "#6f908b", k, recuo=8, ponto="6 5", larg=1.6, linha="#c9d8d2")
        for j in range(60):
            ang = r.uniform(0, 2 * math.pi)
            dx, dy = math.cos(ang) * r.uniform(0, cw), math.sin(ang) * r.uniform(0, 46)
            f = folha_euca(xt + dx, topo + 18 + dy, r.uniform(-70, 70), comp=r.uniform(36, 54), larg=r.uniform(9, 12), curv=r.choice([-.3, .3]))
            s += peca(f, r.choice([EUCA, "#8fb0aa", "#9cbcb5"]), k, costura=False, miudo=True)
        for (px, py) in g:
            lado = 1 if px > xt else -1
            for j in range(7):
                f = folha_euca(px + lado * 46, py + 50, lado * (20 + j * 18), comp=r.uniform(30, 42), larg=9, curv=.3)
                s += peca(f, r.choice([EUCA, "#8fb0aa"]), k, costura=False, miudo=True)
        for (px, py) in g:
            s += peca(R(px - 52, py + 40, 104, 14, 6), "#c79a63", k, recuo=3, ponto="4 3", larg=1.2, linha="#7a5530")
    return s + "</svg>"

def cartao(ceu, k="c"):
    feltro.CAMADA[0] = 1
    W, H = 300, 230
    s = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{defs(k)}'
    s += f'<clipPath id="cc"><rect x="4" y="4" width="{W-8}" height="{H-8}" rx="40"/></clipPath><g clip-path="url(#cc)">'
    s += f'<rect width="{W}" height="{H}" fill="{ceu}" filter="url(#{k}-ceu)"/>'
    nuv = U(E(70, 52, 36, 12), C(56, 44, 14), C(80, 40, 17))
    s += peca(nuv, CREME, k, recuo=4, ponto="4 4", larg=1.2, linha="#b9c6cf")
    m = P([(-10, 240)] + [(x, 160 - 10 * math.sin(x / 50)) for x in range(-10, 311, 10)] + [(310, 240)])
    s += peca(m, "#b7d0bd", k, costura=False)
    s += peca(R(-10, 186, 320, 60, 0), "#7fa08a", k, costura=False)
    s += '</g>'
    s += f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="40" fill="none" stroke="{MARINHO}" stroke-width="7"/>'
    s += f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="31" fill="none" stroke="{CREME}" stroke-width="2.2" stroke-dasharray="8 6"/>'
    return s + '</svg>'

if __name__ == "__main__":
    cen = json.load(open(sys.argv[1])); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    m = cen["mapa"]; mc = m["celular"]
    open(os.path.join(out, "mapa.svg"), "w").write(mapa(m["w"], m["h"], m["pontos"], m["atos"]))
    open(os.path.join(out, "mapa-celular.svg"), "w").write(mapa(mc["w"], mc["h"], mc["pontos"], mc["atos"], vertical=True))
    lista = f"mapa {m['w']} {m['h']} 0\nmapa-celular {mc['w']} {mc['h']} 0\n"
    for nome, ceu in (("cartao-koala", CEU), ("cartao-pipo", CEU), ("cartao-lurdes", CEU)):
        open(os.path.join(out, nome + ".svg"), "w").write(cartao(ceu))
        lista += f"{nome} 300 230 1\n"
    import arte_jogo
    open(os.path.join(out, "cena-ementa.svg"), "w").write(arte_jogo.cena_vila(ementa=True))
    lista += "cena-ementa 1440 860 0\n"
    open(os.path.join(out, "lista.txt"), "w").write(lista)
