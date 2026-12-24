"""Os bichos do Koala.app em feltro: coala (Phascolarctos cinereus), petauro-do-açúcar (Petaurus breviceps) planando
e vombate (Vombatus ursinus) com avental e touca de padeira. Um só nível de antropomorfismo: postura de bicho de
verdade; de humano, só os acessórios (avental, touca, óculos). Coordenadas locais, origem no centro."""
from feltro import *
from shapely.geometry import box

PELO_CLARO = "#e9e2d5"
GARRA = "#1d1b1f"
GALHO = "#d9cfbf"


def _garras(x, y, lado, n=3, passo=7, comp=10, curva=4):
    """garras curvas que descem por cima da borda do galho"""
    out = ""
    for i in range(n):
        gx = x + (i - (n - 1) / 2) * passo
        out += f'<path d="M{gx:.1f} {y:.1f} q{lado * curva * .4:.1f} {comp * .6:.1f} {lado * curva:.1f} {comp:.1f}" stroke="{GARRA}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return out


def koala_tras(k="f"):
    """parte de trás do coala sentado no galho: orelhas, corpo, cabeça. O galho (y≈96) passa na frente do quadril."""
    s = ""
    # orelhas redondas e felpudas, franja branca por fora
    for lado in (-1, 1):
        o = C(lado * 66, -100, 38)
        franja = o.difference(C(lado * 58, -94, 31))
        s += peca(o, CINZA, k, recuo=8)
        s += peca(franja.buffer(2), BRANCO, k, costura=False)
        s += peca(E(lado * 60, -94, 19, 22), PELO_CLARO, k, costura=False)
        s += fiapos(C(lado * 66, -100, 37), BRANCO, n=46, seed=3 + lado, comp=5)
    # corpo em pera, sentado
    s += peca(U(E(0, 50, 64, 66), E(0, 86, 70, 40)), CINZA, k, recuo=8)
    s += fiapos(E(0, 56, 62, 64), CINZA_E, n=20, seed=17, comp=4)
    # cabeça larga
    s += peca(E(0, -50, 76, 62), CINZA, k, recuo=8)
    s += fiapos(E(0, -50, 74, 60), CINZA_E, n=24, seed=11, comp=4)
    # queixo e peito claros, contínuos a partir do focinho (sem barriga oval de urso)
    peito = U(E(0, -16, 34, 16), E(0, 14, 24, 28), E(0, 40, 14, 16))
    s += peca(peito, "#cfcac2", k, costura=False)
    s += fiapos(E(0, 14, 23, 27), "#e9e4dc", n=26, seed=21, comp=5)
    # nariz de colher: grande, couro escuro, mais largo embaixo
    nariz = U(E(0, -52, 18, 22), E(0, -32, 23, 18))
    s += peca(nariz, NARIZ, k, linha="#5a5660", recuo=5, ponto="5 5", larg=1.8)
    s += '<path d="M-8 -62 q8 -5 16 0" stroke="#77727e" stroke-width="2.2" fill="none" stroke-linecap="round"/>'
    # olhos de conta abertos, com brilho, e um sorriso leve (guia acolhedora)
    for lado in (-1, 1):
        s += conta(lado * 36, -58, 6.5)
        s += f'<path d="M{lado * 46} -74 q{-lado * 10} -6 {-lado * 20} -2" stroke="{CINZA_E}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M-14 -11 q14 12 28 0" stroke="{GARRA}" stroke-width="3.4" fill="none" stroke-linecap="round"/>'
    return s


def koala_frente(k="f"):
    """o que fica na frente do galho: pés agarrando por baixo, braços descendo e mãos com garras por cima"""
    s = ""
    # pernas penduradas na frente do galho, pés escuros com dedos fechados em volta dele
    for lado in (-1, 1):
        s += peca(galho([(lado * 46, 98), (lado * 52, 120), (lado * 44, 132)], 30, 24), CINZA, k, recuo=6)
        s += peca(E(lado * 40, 134, 17, 11, rot=lado * 10), CINZA_E, k, costura=False)
        s += _garras(lado * 40, 126, -lado, n=3, passo=6, comp=8, curva=-3)
    # ombros: volume do corpo antes dos braços
    for lado in (-1, 1):
        s += peca(E(lado * 50, 14, 24, 22), CINZA, k, costura=False)
    # braços que descem e mãos que agarram o alto do galho
    for lado in (-1, 1):
        s += peca(galho([(lado * 56, 16), (lado * 62, 48), (lado * 52, 80)], 44, 38), CINZA, k, recuo=7)
        s += peca(E(lado * 50, 84, 24, 13), CINZA_E, k, costura=False)
        s += _garras(lado * 50, 86, lado, n=4, passo=8, comp=14, curva=2)
    return s


def koala(k="f", galho_=True, larg_galho=210):
    """coala completo, sentado num galho que sai de um tronco plantado no chão (ficha do elenco)"""
    s = ""
    if galho_:
        s += sombra_chao(150, 236, 70, 10, .25)
        tronco = galho([(150, 236), (146, 120), (152, -10), (146, -150)], 54, 40)
        ramo = galho([(150, 104), (40, 96), (-60, 100), (-150, 108)], 38, 16)
        arv = U(tronco, ramo).buffer(8).buffer(-8)
        s += peca(arv, GALHO, k, recuo=7)
        for i, (y0, y1, dx) in enumerate(((180, 120, -6), (40, -30, 4), (-70, -130, -3))):
            s += peca(galho([(146 + dx, y0), (148 + dx, y1)], 9, 6).intersection(tronco.buffer(-8)), ("#c99b84", "#b5aea2", "#e9e1d2")[i], k, miudo=True, costura=False)
        import random as _r
        r = _r.Random(2)
        for i in range(7):
            a = -60 + i * 20 + r.uniform(-4, 4)
            s += peca(folha_euca(146 + r.uniform(-6, 6), -150, a + 180 if i in (0, 6) else a, comp=r.uniform(46, 60), larg=11, curv=r.choice([-.3, .3])), r.choice([EUCA, "#8fb0aa", "#6f908b"]), k, costura=False, miudo=True)
        for i in range(6):
            a = -36 + i * 14 + r.uniform(-4, 4)
            s += peca(folha_euca(-150 + r.uniform(-6, 6), 108, a, comp=r.uniform(50, 64), larg=11, curv=r.choice([-.3, .3])), r.choice([EUCA, "#8fb0aa", "#6f908b"]), k, costura=False, miudo=True)
        s += koala_tras(k)
        s += f'<clipPath id="{k}-ramo-ficha"><rect x="-90" y="74" width="180" height="50"/></clipPath><g clip-path="url(#{k}-ramo-ficha)">{peca(arv, GALHO, k, recuo=7)}</g>'
        return s + koala_frente(k)
    return koala_tras(k) + koala_frente(k)


def pipo(k="f"):
    """petauro-do-açúcar planando, visto de frente e de baixo (o rosto para quem olha): braços e pernas abertos, o
    patágio esticado do pulso ao tornozelo com a beira escura, barriga clara, orelhas grandes e escuras, olhos grandes
    contornados de escuro e a listra escura do nariz à testa. Bicho pequeno: usar em escala menor que a Koala."""
    s = ""
    # rabo comprido e felpudo, pendendo atrás, ponta escura
    pts = curva([(0, 34), (12, 80), (-4, 124), (-22, 152)], 12)
    n = len(pts)
    rabo = LineString(pts).buffer(14)
    s += peca(rabo, CINZA, k, costura=False)
    s += fiapos(rabo, "#b8b7bc", n=50, seed=6, comp=5)
    seg = LineString(pts[int(n * .68):]).buffer(14)
    s += peca(seg, "#2e2d33", k, costura=False, miudo=True)
    s += fiapos(LineString(pts[int(n * .64):int(n * .72)]).buffer(13), "#5a595f", n=30, seed=14, comp=6)
    # patágio: uma vela de cada lado, do pulso ao tornozelo, com a beira côncava
    contorno = curva([(-96, -40), (-50, -24), (-22, -32), (22, -32), (50, -24), (96, -40), (70, -14), (60, 8), (70, 32), (84, 48), (46, 38), (20, 44), (-20, 44), (-46, 38), (-84, 48), (-70, 32), (-60, 8), (-70, -14), (-96, -40)], 12)
    vela = P(contorno).buffer(6).buffer(-6)
    s += peca(vela, "#a9a8ae", k, recuo=6, linha="#5d5c63")
    for lado in (-1, 1):
        beira = LineString(curva([(lado * 96, -40), (lado * 70, -14), (lado * 60, 8), (lado * 70, 32), (lado * 84, 48)], 10))
        s += peca(beira.buffer(6).intersection(vela), "#46454c", k, miudo=True, costura=False)
    # barriga clara
    s += peca(E(0, 4, 24, 32), "#e6e0d6", k, costura=False)
    # mãos e pés rosados com dedinhos nas pontas da vela
    for (x, y) in ((-100, -44), (100, -44), (-88, 52), (88, 52)):
        lado = 1 if x > 0 else -1
        s += peca(U(E(x, y, 8, 7), *[C(x + lado * 7, y + i * 4.5, 3.4) for i in (-1, 0, 1)]), ROSA, k, miudo=True, costura=False)
    # orelhas grandes e escuras, em pé
    for lado in (-1, 1):
        s += peca(E(lado * 24, -80, 13, 19, rot=lado * 14), "#3b3a40", k, miudo=True, costura=False)
        s += peca(E(lado * 24, -78, 6, 11, rot=lado * 14), "#7d6f73", k, miudo=True, costura=False)
    # cabeça
    s += peca(E(0, -52, 30, 26), CINZA, k, recuo=5)
    # bochechas claras
    for lado in (-1, 1):
        s += peca(E(lado * 14, -40, 11, 8), "#e6e0d6", k, miudo=True, costura=False)
    # visto de baixo: só o traço curto da listra entre os olhos
    s += peca(galho([(0, -40), (0, -60), (0, -80)], 7, 11), "#1f1e23", k, miudo=True, costura=False)
    # olhos grandes com contorno escuro
    for lado in (-1, 1):
        s += peca(E(lado * 13, -54, 10, 9), "#2e2d33", k, miudo=True, costura=False)
        s += conta(lado * 13, -54, 6.5)
    # nariz rosado e sorriso curioso
    s += peca(E(0, -38, 5, 4), ROSA, k, miudo=True, costura=False)
    s += '<path d="M-6 -31 q6 5 12 0" stroke="#2e2d33" stroke-width="2" fill="none" stroke-linecap="round"/>'
    return s


VOMB = "#8b7d6e"      # pelo cinza-amarronzado do vombate
VOMB_E = "#685c50"
NARIZ_V = "#4a464d"   # nariz nu, cinza-escuro


def lurdes(k="f", segura="pao"):
    """vombate sentado sobre a garupa, de frente: barril largo, sem pescoço (a cabeça larga e achatada se emenda no
    corpo), focinho largo e quadrado, escuro e rente; olhos miúdos; orelhas curtas e arredondadas no alto da cabeça;
    patas curtas e grossas com garras de cavar. De humano: avental com alça no pescoço e laço, touca com faixa,
    óculos de leitura. Sobrancelhas franzidas. O chão fica em y=64."""
    s = ""
    # patas de trás, saindo por baixo do barril
    for lado in (-1, 1):
        pe = U(E(lado * 46, 54, 26, 13), R(lado * 46 - 18, 36, 36, 20, 10))
        s += peca(pe, VOMB_E, k, recuo=4, ponto="4 4", larg=1.5)
        s += _garras(lado * 46 - 12, 62, 1, n=4, passo=8, comp=7, curva=2)
    # corpo + cabeça numa peça só (sem pescoço)
    corpo = U(E(0, 20, 74, 48), E(0, -10, 62, 44), R(-58, -78, 116, 70, 34)).buffer(6).buffer(-6)
    s += peca(corpo, VOMB, k, recuo=8)
    s += fiapos(corpo.buffer(-3), VOMB_E, n=60, seed=5, comp=4)
    # orelhas curtas e arredondadas no alto
    for lado in (-1, 1):
        s += peca(E(lado * 44, -76, 12, 11), VOMB_E, k, miudo=True, recuo=3, ponto="3 3", larg=1.2)
        s += peca(E(lado * 44, -75, 6, 5.5), "#a08f7e", k, miudo=True, costura=False)
    # avental: peitilho e saia sobre peito e barriga, alça no pescoço, laço do lado
    av = U(R(-30, -6, 60, 30, 6), E(0, 34, 50, 30)).intersection(corpo.buffer(-5))
    s += peca(av, CORAL, k, recuo=5, linha=CREME, ponto="5 4", larg=1.6)
    for lado in (-1, 1):
        s += peca(galho([(lado * 26, -4), (lado * 34, -22), (lado * 40, -34)], 6, 5), CORAL_E, k, costura=False, miudo=True)
    # patas da frente curtas e grossas, apoiadas na barriga sobre o avental
    for lado in (-1, 1):
        pata = galho([(lado * 56, -2), (lado * 50, 18), (lado * 30, 30)], 22, 18)
        s += peca(pata, VOMB, k, recuo=4, ponto="4 4", larg=1.5)
        s += _garras(lado * 26, 32, -lado, n=4, passo=6, comp=7, curva=2)
    # o que ela segura entre as patas
    if segura == "pao":
        pao = E(0, 30, 24, 11)
        s += peca(pao, "#d9a35b", k, recuo=3, ponto="3 3", larg=1.2, linha="#8a5a26", miudo=True)
        for dx in (-10, 0, 10):
            s += f'<path d="M{dx - 4} 26 l7 6" stroke="#f3d9a4" stroke-width="2.6" stroke-linecap="round"/>'
    elif segura == "celular":
        s += peca(R(-12, 10, 24, 34, 5), "#2f2c33", k, miudo=True, costura=False)
        s += peca(R(-9, 13, 18, 24, 3), "#a9c8e6", k, miudo=True, costura=False)
    # touca assentada na cabeça, com faixa
    s += peca(U(E(-18, -102, 20, 16), E(0, -108, 24, 18), E(18, -102, 20, 16), R(-34, -102, 68, 20, 6)), CREME, k, recuo=4, ponto="4 4", larg=1.5)
    s += peca(R(-36, -88, 72, 14, 5), "#e9dcc4", k, recuo=3, ponto="3 3", larg=1.3)
    # olhos miúdos e sobrancelhas franzidas
    for lado in (-1, 1):
        x = lado * 20
        s += conta(x, -48, 3.4)
        s += f'<path d="M{x + lado * 12} -64 L{x - lado * 8} -57" stroke="{GARRA}" stroke-width="4.2" stroke-linecap="round"/>'
        s += f'<circle cx="{x}" cy="-47" r="11" fill="#cfe3ee" fill-opacity=".35" stroke="{MARINHO}" stroke-width="3.2"/>'
    s += f'<path d="M-9 -49 q9 -5 18 0" stroke="{MARINHO}" stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    s += f'<path d="M-31 -49 L-50 -58 M31 -49 L50 -58" stroke="{MARINHO}" stroke-width="2.4" stroke-linecap="round"/>'
    # focinho largo e quadrado, escuro, rente
    s += peca(R(-24, -36, 48, 24, 10), "#2f2c33", k, miudo=True, costura=False)
    s += '<path d="M-17 -22 q4 3 8 2 M17 -22 q-4 3 -8 2" stroke="#0d0c10" stroke-width="3" fill="none" stroke-linecap="round"/>'
    s += '<path d="M-16 -32 q16 -3 32 0" stroke="#5d5963" stroke-width="2" fill="none" stroke-linecap="round" opacity=".8"/>'
    s += f'<path d="M-8 -4 Q0 -9 8 -4" stroke="{GARRA}" stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    return s
