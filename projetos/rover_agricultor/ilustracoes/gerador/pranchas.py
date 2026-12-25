"""Monta as cinco pranchas técnicas do Agricultover sobre as fotos 3D.

Uso:  python pranchas.py <pasta_das_fotos> <pasta_de_saida> [00 01 02 03 04]
"""

from __future__ import annotations

import math
import os
import sys
import tempfile
from pathlib import Path

from prancha import AZUL, LARANJA, SUAVE, TINTA, VERDE, Prancha

TOTAL = 4
CEU = "linear-gradient(#E3ECE6,#F4F1E8 62%,#EDE6D8)"
FONTE_BRACO = "Braço: reBot Arm B601-DM, modelo 3D oficial da Seeed Studio (licença CERN-OHL-W 2.0)."


def p00(fotos, tmp, saida):
    P = Prancha(0, TOTAL, "Rover Agricultover", "Peças prontas e peças nossas, montadas como um quebra-cabeça.", fotos, larg_titulo=860,
                curto="Visão geral")
    f = P.foto("visao_geral", 330, 34, 1500, some=True)
    # giro da coluna
    c = f("pe")
    P.s.append(f"<path d='M{c[0] - 74:.0f},{c[1] + 8:.0f} A78,28 0 1 0 {c[0] + 66:.0f},{c[1] - 14:.0f}' fill='none' stroke='{LARANJA}' stroke-width='6' "
               f"stroke-linecap='round' marker-end='url(#lb)'/>")
    P.texto(c[0] - 146, c[1] + 4, "360°", 32, LARANJA, 700)
    V, O = VERDE, LARANJA
    d = "d"
    P.chamada(1, f("camera_alta"), (1140, 118), "Câmera alta", "vê a leira inteira", d, 260, cor=V)
    P.chamada(2, f("braco", 10, 0), (1500, 236), "Braço reBot B601-DM", "6 articulações e garra", d, 330, cor=V)
    P.chamada(3, f("camera", 6, 4), (1500, 420), "Câmera do punho", "vê o que os dedos pegam", d, 330, cor=V)
    P.chamada(4, f("dedos", 14, 8), (1500, 604), "Pontas de dedo", "macias, com canaleta para o fitilho", d, 300, cor=O)
    P.chamada(5, f("bandeja", 44, -10), (1500, 790), "Bandeja de mudas", "módulo: o braço pega a muda daqui", d, 310, cor=V)
    P.chamada(6, f("coluna", -14, 40), (500, 330), "Extensor: coluna e lança", "leva a base do braço para o lado e para cima", "e", 380, cor=O)
    P.chamada(7, f("pino", 0, 0), (500, 462), "Pino de trava", "solto muda a altura, travado trabalha", "e", 380, cor=O)
    P.chamada(8, f("rolo", -18, -22), (560, 592), "Rolo de fitilho", "módulo: põe e tira", "e", 300, cor=V)
    P.chamada(9, f("botao", -8, 0), (500, 716), "Botão de parada", "corta a força na hora", "e", 380, cor=V)
    P.chamada(10, f("chassi", -40, 0), (500, 840), "Chassi de metalon", "chapa furada para os módulos", "e", 380, cor=O)
    P.chamada(11, f("bateria", -20, 24), (806, 1080), "Bateria de 24 V e 50 Ah", "no ponto mais baixo", "e", 380, cor=V)
    P.chamada(12, f("roda", 30, 0), (1300, 1080), "Rodas com motor", "2 motores, de cadeira de rodas", d, 480, cor=V)
    # legenda de cores
    P.caixa(1850, 74, 476, 116, "<div style='padding:14px 18px;font-size:28px;line-height:44px'>"
            f"<span class='cor' style='background:{V}'></span>Compra pronto<br><span class='cor' style='background:{O}'></span>A gente faz</div>")
    P.quadro(1850, 214, 476, "O reBot, pelo fabricante", [("Alcance com a garra", "76,7 cm"), ("Carga, sem a garra", "1,5 kg"), ("Abertura dos dedos", "10 cm"), ("Peso", "4,5 kg"),
             ("Giro da base", "300°"), ("Giro do ombro", "220°"), ("Energia", "24 V")])
    P.quadro(1850, 610, 476, "O conjunto, nossas metas", [("Alcance com extensor", "1,10 m"), ("Giro com extensor", "360°"), ("Altura da base", "0,50 a 1 m"),
             ("Altura alcançada", "1,90 m"), ("Largura regulável", "64 a 84 cm"), ("Folga contra tombar", "4 vezes"), ("Peso total", "até 80 kg")])
    # três vistas com cotas
    k = 0.385
    a = P.foto("vista_lateral", 190, 1136, 972 * k)
    b = P.foto("vista_frontal", 780, 1136, 600 * k)
    e = P.foto("vista_superior", 1240, 1180, 972 * k)
    m1 = lambda g, x, z: (g.x + (g.pts["origem"][0] + 600 * x) * k, g.y + (g.pts["origem"][1] - 600 * z) * k)
    P.cota(m1(a, -.55, 0), m1(a, .55, 0), "1,10 m", 24, tam=26)
    P.cota(m1(a, -.60, 0), m1(a, -.60, 1.19), "1,20 m", -4, tam=26)
    P.cota(m1(a, .66, 0), m1(a, .66, .40), "0,40", 16, tam=24)
    P.cota(m1(b, -.36, 0), m1(b, .36, 0), "0,72 m", 24, tam=26)
    P.cota(m1(e, 0, -.36), m1(e, .35, -.36), "0,35", 30, tam=24)
    P.texto(m1(a, -.60, 0)[0] - 28, 1400, "de lado", 25, SUAVE, 600, "right")
    P.texto(m1(b, -.36, 0)[0] - 22, 1400, "de frente", 25, SUAVE, 600, "right")
    P.texto(m1(e, .62, 0)[0], 1400, "de cima", 25, SUAVE, 600)
    P.salvar(saida, tmp, "O formato da base é livre: este é só um exemplo, com 0,72 m de largura. Medidas em metros.<br>" + FONTE_BRACO, 1250)


def p01(fotos, tmp, saida):
    P = Prancha(1, TOTAL, "Alcance do braço", "Preso no meio do rover, o reBot não chega na cova da muda. O extensor resolve pela base.", fotos, larg_titulo=1700)
    # vista de cima
    x0, y0, lg = 74, 300, 960
    f = P.foto("alcance_cima", x0, y0, lg, moldura=True)
    P.foto("alcance_cima_f", x0, y0, lg, opac=.55)
    k = lg / 3.60
    o = f("origem")
    q = lambda x, y: (o[0] + x * k, o[1] - y * k)
    P.circulo(o, 1.117 * k, "#fff", 9, "rgba(255,150,70,.10)", opac=.75)
    P.circulo(o, 1.117 * k, LARANJA, 4.5, trac="16 11")
    P.circulo(o, 0.955 * k, "#fff", 8, opac=.65)
    P.circulo(o, 0.955 * k, VERDE, 4, trac="5 9")
    P.arco(o, 1.117 * k + 26, 118, 166, esp=6, fim="lb", halo=3)
    P.texto(*q(-1.13, .98), "gira 360°", 30, LARANJA, 700)
    P.cota(o, q(1.117 * math.cos(math.radians(-38)), 1.117 * math.sin(math.radians(-38))), "1,10 m", halo=3)
    P.cota(o, q(0.955 * math.cos(math.radians(-142)), 0.955 * math.sin(math.radians(-142))), "95 cm", halo=3, cor=VERDE)
    P.texto(*q(1.02, -1.20), "esticado: 1,10 m", 26, LARANJA, 700)
    P.texto(*q(-1.06, -1.33), "sem forçar: 95 cm", 26, VERDE, 700)
    P.cota(q(1.60, -.70), q(1.60, .70), "1,40 m", halo=3)
    P.cota(q(-1.25, -1.04), q(-.75, -1.04), "50 cm", tam=26, halo=3)
    for x in (-.25, .25):
        P.circulo(q(x, .70), 33, "#fff", 9, opac=.8)
        P.circulo(q(x, .70), 33, VERDE, 5)
    P.texto(*q(0, .935), "2 pés por parada", 27, VERDE, 700)
    P.texto(*q(1.22, .70), "leira", 28, TINTA, 650)
    P.texto(*q(-1.42, 0), "rua", 28, TINTA, 650)
    P.texto(*q(1.22, -.70), "leira", 28, TINTA, 650)
    P.faixa(x0, y0 - 44, "Visto de cima")
    # de frente, embaixo e no alto
    lg2 = 632
    for nome, x, tit, sub in (("alcance_baixo", 1062, "Extensor embaixo", "Pega a muda na bandeja, planta e tira mato."),
                              ("alcance_alto", 1694, "Extensor no alto", "Leva o fitilho por cima da estaca e desbrota.")):
        y = 424
        g = P.foto(nome, x, y, lg2)
        s = lg2 / 2.16
        p = lambda yy, z, g=g: (g("origem")[0] + yy * s, g("origem")[1] - z * s)
        P.faixa(x + 6, y0 - 44, tit)
        P.texto(x + 6, y0 + 30, sub, 27, SUAVE, 400, "left", False, 600)
        if nome == "alcance_baixo":
            P.cota(p(.52, 0), p(.52, .50), "50 cm", 0, tam=27, halo=3)
            P.linha([p(.44, .50), p(.56, .50)], TINTA, 1.6)
            P.cota(p(1.10, 0), p(1.10, .20), "", 0, halo=3)
            P.texto(*p(1.10, -.10), "20 cm", 25, TINTA, 650)
            P.cota(p(.84, .20), p(.84, 1.50), "estaca: 1,30 m", 0, tam=26, halo=3)
            P.linha([p(.72, 1.50), p(.88, 1.50)], TINTA, 1.6)
            P.cota(p(0, -.19), p(.70, -.19), "70 cm", 0, tam=26, halo=3)
            P.texto(*p(.14, -.315), "de meio a meio, as leiras ficam a 1,40 m", 25, SUAVE, 500, fundo=False)
            P.cota(p(0, .69), p(.35, .69), "35 cm", 0, tam=24, halo=3, afasta=-22)
        else:
            P.cota(p(.52, 0), p(.52, 1.0), "1 m", 0, tam=27, halo=3, onde=.36)
            P.linha([p(.44, 1.0), p(.56, 1.0)], TINTA, 1.6)
            P.cota(p(1.06, .20), p(1.06, 1.55), "1,35 m acima da leira", 0, tam=26, halo=3)
            P.linha([p(.80, 1.555), p(1.10, 1.555)], TINTA, 1.6)
            P.texto(*p(-.62, .06), "leira", 26, TINTA, 650)
            P.texto(*p(0, -.12), "rua", 26, TINTA, 650)
            P.texto(*p(.72, .06), "leira", 26, TINTA, 650)
    sim = lambda t: f"<b style='color:{VERDE}'>{t}</b>"
    nao = "<span style='color:#A33A2A'>não</span>"
    P.quadro(74, 1138, 1330, "Quanto de leira o braço cobre com o rover parado", [
        ("Pôr a muda na cova", nao, sim("70 cm"), nao), ("Tirar mato na leira", nao, sim("90 cm"), nao),
        ("Fitilho a 30 e a 60 cm", nao, sim("80 cm"), "só a de 60"), ("Fitilho a 90 e a 120 cm", nao, "só a de 90", sim("80 cm")),
        ("Passar por cima da estaca", nao, nao, sim("70 cm"))],
        cabeca=("Serviço", "Braço no meio, sem extensor", "Extensor embaixo", "Extensor no alto"), centro=True, tam=26, aperta=4)
    P.quadro(1430, 1138, 896, "O extensor", [("Lança, do meio do rover ao braço", "35 cm"), ("Altura da base do braço, com pino", "50 cm, 75 cm ou 1 m"),
             ("Giro da lança, de 70 cm para cima", "360°"), ("Trabalho a 50 cm de altura", "só dos lados"),
             ("Folga contra tombar, com o braço esticado", "4 vezes")], tam=27)
    P.salvar(saida, tmp, "Tabela no raio que o fabricante recomenda: 45 cm da base do braço ao punho. A confirmar em teste.<br>" + FONTE_BRACO, 1250)


def p02(fotos, tmp, saida):
    P = Prancha(2, TOTAL, "A mão faz o trabalho", "A garra do reBot, com pontas de dedo feitas para o tomate.", fotos, larg_titulo=980)
    f = P.foto("mao_destaque", 104, 236, 900)
    P.chamada(1, f("camera", -10, 0), (330, 420), "Câmera", "mira a ponta dos dedos", "e", 220, cor=VERDE)
    P.chamada(2, f("canaleta", -4, 0), (330, 700), "Canaleta", "o fitilho corre aqui sem escapar", "e", 222, cor=LARANJA)
    P.chamada(3, f("motor", 14, 0), (800, 380), "Garra original", "motor próprio, com controle de força", "d", 240, cor=VERDE)
    P.chamada(4, f("guia", -14, 8), (800, 556), "Guia dos dedos", "é um trilho: proteger da poeira", "d", 240, cor=VERDE)
    P.chamada(5, f("macia", 0, -6), (800, 716), "Ponta macia", "impressa em TPU, lavável", "d", 240, cor=LARANJA)
    P.chamada(6, f("unha", 0, 6), (800, 850), "Borda de unha", "belisca, mas não corta", "d", 240, cor=LARANJA)
    # duas vistas com cotas
    a = P.foto("mao_frente", 74, 934, 452)
    b = P.foto("mao_lado", 548, 934, 452 * 1100 / 900)
    s = 452 / 900 * 1000 / 0.24
    pa = lambda x, z: (a("origem")[0] - x * s, a("origem")[1] - z * s)
    pb = lambda y, z: (b("origem")[0] + y * s, b("origem")[1] - z * s)
    P.cota(pa(.030, 0), pa(-.030, 0), "0 a 10 cm", 30, tam=27)
    P.cota(pa(.092, .107), pa(-.092, .107), "18 cm", -158, tam=27)
    P.cota(pb(-.0078, 0), pb(.0078, 0), "", 24)
    P.texto(pb(0, 0)[0], pb(0, 0)[1] + 54, "15 mm", 27, TINTA, 650)
    P.cota(pb(.022, 0), pb(.022, .0226), "", 0)
    P.texto(pb(.030, .012)[0], pb(.030, .012)[1], "23 mm até a canaleta", 25, TINTA, 650, "left", larg=150)
    # quatro gestos
    gx, gy, gl, ga = 1090, 74, 606, 432
    G = [("gesto_muda", "Pôr a muda", "Segura pelo torrão, nunca pelo caule."), ("gesto_fita", "Levar o fitilho", "Em cada estaca, dá uma volta e segue."),
         ("gesto_broto", "Quebrar o broto", "Belisca e dobra. Sem lâmina."), ("gesto_mato", "Arrancar o mato", "Pega rente ao chão, enquanto é pequeno.")]
    for i, (nome, tit, leg) in enumerate(G):
        x, y = gx + (i % 2) * (gl + 24), gy + (i // 2) * (ga + 108)
        sobra = 1 - ga / (gl * 1000 / 1290)
        g = P.foto(nome, x, y - gl * 1000 / 1290 * sobra * .45, gl, recorte=(0, sobra * .45, 0, sobra * .55), moldura=True, fundo=CEU)
        P.bruto(f"<div class='abs passo' style='left:{x}px;top:{y + ga + 12}px;width:{gl}px'><i class='num' style='float:left;margin-top:6px'>{'ABCD'[i]}</i>"
                f"<b>{tit}</b><span style='margin-top:1px'>{leg}</span></div>")
        if nome == "gesto_broto":
            P.texto(*g("caule", -52, -140), "caule principal:<br>não tocar", 24, "#A32A1E", 700, "right", est="line-height:1.1;")
            P.texto(*g("broto", 0, -74), "broto", 25, VERDE, 700)
        if nome == "gesto_muda":
            P.texto(*g("torrao", -46, 14), "torrão", 25, TINTA, 700, "right")
        if nome == "gesto_fita":
            P.texto(*g("fita", 66, -30), "fitilho", 25, AZUL, 700)
            P.texto(*g("estaca", -4, -150), "estaca", 25, TINTA, 700, "right", est="margin-left:-34px;")
    # pinças que trocam
    y = 1166
    P.caixa(gx, y, 1236, 286, "<h3>Pinças que trocam, com parafusos</h3>")
    g = P.foto("garras", gx + 10, y + 46, 640, frente=True)
    tx = gx + 668
    for i, (t, d) in enumerate((("Dedo de fábrica", "rígido, vem com a garra"), ("Nossa ponta", "canaleta e borda de unha"), ("Dedo macio", "aletas flexíveis, US$ 9,90 o par"))):
        P.bruto(f"<div class='abs' style='left:{tx}px;top:{y + 60 + i * 73}px;width:560px;font-size:26px;line-height:1.16'><b style='font-size:29px;font-weight:650'>"
                f"{i + 1}. {t}</b><br><span style='color:{SUAVE}'>{d}</span></div>")
    for i, n in enumerate(("original", "nosso", "macio")):
        c = g(n)
        P.bruto(f"<div class='abs' style='left:{c[0] - 60:.0f}px;top:{y + 244}px;width:120px;text-align:center;font-size:28px;font-weight:700'>{i + 1}</div>")
    P.salvar(saida, tmp, "Bolha verde: compra pronto. Bolha laranja: a gente faz, com medidas a confirmar em teste.<br>" + FONTE_BRACO, 1250)


def p03(fotos, tmp, saida):
    P = Prancha(3, TOTAL, "Fitação com o braço", "O rolo viaja no rover. A mão leva o fitilho e dá a volta em cada estaca.", fotos, larg_titulo=1300)
    f = P.foto("fitacao", 42, 222, 1430)
    P.chamada(1, f("rolo", -26, 4), (372, 930), "Rolo de fitilho", "gira solto e vai soltando a fita", "e", 256)
    P.chamada(2, f("cotovelo", 14, -6), (1316, 300), "Argolas", "levam a fita, como em vara de pesca", "d", 214)
    P.chamada(3, f("mao", 2, 0), (1392, 640), "Mão", "a fita corre na canaleta", "d", 170)
    P.cota(f("e0", 0, -26), f("e1", 0, -26), "uma estaca a cada 3 m", 0, tam=29, onde=.40)
    P.texto(*f("rua", 20, 14), "RUA", 38, "#fff", 700, fundo=False, giro=20.5, est="letter-spacing:6px;opacity:.95;")
    P.texto(*f("leira", 52, 34), "LEIRA", 30, "#fff", 700, fundo=False, giro=20.5, est="letter-spacing:4px;opacity:.95;")
    P.texto(*f("fita60", -40, -58), "fitilho a 60 cm", 26, AZUL, 700, giro=13)
    # corte da leira
    x, y, lg = 1610, 118, 470
    P.faixa(1600, 74, "Corte da leira")
    c = P.foto("corte_leira", x, y, lg)
    s = lg / 900 * 699
    p = lambda yy, z: (c("origem")[0] + yy * s, c("origem")[1] - z * s)
    for h in (30, 60, 90, 120):
        z = .20 + h / 100
        P.linha([p(-.075, z), p(.33 if h < 100 else .30, z)], AZUL, 2.2, trac="7 6", halo=1.5)
        for lado in (-1, 1):
            P.circulo(p(lado * .075, z), 9.5, "#fff", 3.5, AZUL)
        P.texto(p(.34, z)[0], p(.34, z)[1], f"{h} cm", 27, AZUL, 700, "left")
    P.cota(p(-.42, .20), p(-.42, 1.50), "estaca: 1,30 m", 0, tam=27)
    P.linha([p(-.46, 1.50), p(-.02, 1.50)], TINTA, 1.4, trac="5 5")
    P.linha([p(-.46, .20), p(-.14, .20)], TINTA, 1.4, trac="5 5")
    P.cota(p(-.30, -.05), p(.30, -.05), "60 cm", 0, tam=26, halo=2)
    P.cota(p(.40, 0), p(.40, .20), "", 0)
    P.texto(p(.43, .10)[0], p(.43, .10)[1], "20 cm", 26, TINTA, 650, "left")
    P.quadro(1600, 808, 726, "Medidas da fitação", [("Camadas de fitilho", "a cada 30 cm de altura"), ("Fitas por camada", "2, uma de cada lado"),
             ("Pés de tomate", "a cada 50 cm"), ("Começo e fim da linha", "o agricultor amarra"),
             ("Volta na fita de 30 cm", "o agricultor dá")], tam=27)
    # três etapas
    y = 1128
    E = [("etapa1", "Leva", "A mão estica o fitilho até a estaca, na altura da camada."), ("etapa2", "Passa por cima", "Sobe, contorna a ponta da estaca e volta para a frente."),
         ("etapa3", "Baixa e segue", "A laçada desce até a camada, aperta, e o rover anda para a próxima.")]
    for i, (nome, tit, leg) in enumerate(E):
        x = 74 + i * 756
        g = P.foto(nome, x, y, 356, moldura=True, fundo=CEU, recorte=(0, 0, 0, .02))
        P.bruto(f"<div class='abs passo' style='left:{x + 376}px;top:{y + 34}px;width:350px'><i class='num'>{'ABC'[i]}</i>"
                f"<b style='display:inline;vertical-align:middle'>{tit}</b><span style='margin-top:14px'>{leg}</span></div>")
        if nome == "etapa1":
            P.linha([g("mao", 6, 26), g("mao", 62, 26)], LARANJA, 5, fim="lb", halo=3)
        elif nome == "etapa2":
            t = g("topo")
            P.s.append(f"<path d='M{t[0] + 34:.0f},{t[1] + 44:.0f} A44,17 0 1 0 {t[0] - 22:.0f},{t[1] + 46:.0f}' fill='none' stroke='#fff' stroke-width='11' opacity='.7'/>"
                       f"<path d='M{t[0] - 26:.0f},{t[1] + 45:.0f} A44,17 0 1 1 {t[0] + 30:.0f},{t[1] + 47:.0f}' fill='none' stroke='{LARANJA}' stroke-width='5' marker-end='url(#lb)'/>")
        else:
            P.linha([g("topo", 26, 20), g("topo", 26, 92)], LARANJA, 5, fim="lb", halo=3)
            P.linha([g("mao", 14, 26), g("mao", 70, 26)], LARANJA, 5, fim="lb", halo=3)
    P.salvar(saida, tmp, "Passar por cima da estaca é proposta, a confirmar na roça de teste. Medidas da leira são referência.<br>" + FONTE_BRACO, 1250)


def p04(fotos, tmp, saida):
    P = Prancha(4, TOTAL, "Roça de teste", "São José do Rio Preto, 2027. Terreno de 10 × 20 m, com 3 leiras e 2 ruas.", fotos, larg_titulo=1500)
    f = P.foto("roca", 40, 62, 2200)
    P.cota(f("c00", 0, 50), f("c10", 0, 50), "20 m", 26, tam=34)
    P.cota(f("c10", 0, 50), f("c11", 0, 50), "10 m", 26, tam=34)
    P.cota(f("g3a", -14, 30), f("g3b", -14, 30), "leira de 15 m: 30 pés e 6 estacas", 16, tam=29, onde=.42)
    P.cota(f("l1a", -40, 0), f("l2a", -40, 0), "", 0)
    P.texto(*f((556, 452)), "1,40 m", 28, TINTA, 650, "right")
    for n in (1, 2, 3):
        c = f(f"l{n}b", 30, 8)
        P.texto(c[0], c[1], f"LEIRA {n}", 25, "#fff", 700, "left", VERDE)
    for n in (1, 2):
        p, q = f(f"rua{n}"), f(f"rua{n}b")
        P.linha([p, q], "#fff", 5, fim=None, opac=.9)
        P.texto((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, f"RUA {n}", 25, "#fff", 700, fundo="rgba(60,34,22,.82)", giro=27)
    P.chamada("A", f("alface", 60, -6), (1190, 292), "Espaço da segunda cultura", "opcional: prova que o rover é generalista", "d", 480)
    P.chamada("C", f("bancada", 0, -14), (1800, 470), "Bancada", "o braço aprende aqui, ligado na tomada", "d", 480)
    P.chamada("B", f("pista", 50, -30), (1490, 408), "Pista", "a base aprende a andar na terra", "d", 230)
    P.chamada("D", f("ponto", 0, -16), (2010, 598), "Água e energia", "posição a confirmar", "d", 278)
    P.chamada("E", f("rover", 0, 0), (1206, 546), "Rover na rua 1", "", "d", 230, fundo=True)
    P.quadro(1700, 74, 626, "Quantidades", [("Pés de tomate, a cada 50 cm", "90"), ("Estacas, a cada 3 m", "18"), ("Fitilho, em 4 camadas", "360 m"),
             ("Mangueira de gotejo", "45 m"), ("Sementes na mão", "cerca de 200")], tam=28)
    P.caixa(74, 1160, 780, 276, "<h3>Como se chama</h3><div style='padding:12px 18px;font-size:27px;line-height:1.24'>"
            "<b>Leira:</b> a terra levantada onde fica a linha de plantas. O nome técnico é camalhão.<div style='height:9px'></div>"
            "<b>Rua:</b> o espaço entre duas leiras, por onde passam a gente e o rover.<div style='height:9px'></div>"
            "<b>Fitilho:</b> a fita que segura os pés, presa nas estacas.</div>")
    P.salvar(saida, tmp, "Definido pelo Lucas: o terreno, 3 leiras e 2 ruas. As outras medidas são sugestão.", 1250)


PAGINAS = {"00": (p00, "00_visao_geral.png"), "01": (p01, "01_alcance_do_braco.png"), "02": (p02, "02_a_mao_faz_o_trabalho.png"),
           "03": (p03, "03_fitacao_com_o_braco.png"), "04": (p04, "04_roca_de_teste.png")}

if __name__ == "__main__":
    fotos, destino = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    destino.mkdir(parents=True, exist_ok=True)
    tmp = Path(os.environ.get("PRANCHA_TMP", tempfile.gettempdir())) / "agricultover_pranchas"
    for n in sys.argv[3:] or PAGINAS:
        fn, nome = PAGINAS[n]
        fn(fotos, tmp, destino / nome)
