"""Refaz as contas do PRD.md que usam o reBot: alcance, tombamento, esforço no extensor e força para andar e virar.

Usa só as medidas, os pesos e os limites do modelo oficial (rebot_cinematica.py).
Uso:  python contas.py            (cerca de 1 minuto)
"""

from __future__ import annotations

import math
from concurrent.futures import ProcessPoolExecutor

import numpy as np

from rebot_cinematica import JUNTAS, MASSAS, cadeia, homog, resolver, rpy

LEIRA_Y, LEIRA_H, ESTACA = 0.70, 0.20, 1.30      # meio da leira a 70 cm do meio da rua, leira de 20 cm, estaca de 1,30 m
LANCA = 0.35                                     # do eixo da coluna ao meio da base do braço
RAIO_BOM = 0.45                                  # raio de trabalho que o fabricante recomenda, medido no punho
PICO = np.array([27, 27, 27, 7, 7, 7.0])         # N·m, limite de pico de cada junta no URDF oficial
PESO_LANCA, PESO_COLUNA = 3.4, 3.6               # kg, tubo e chapa de aço pelas medidas do pedido do 3D Builds
G = 9.81
g = math.radians


def base(lado, altura):
    """Base do braço a 'lado' metros do meio do rover, virada para a leira."""
    return homog(rpy(0, 0, math.pi / 2), (0, lado, altura))


def raio_do_punho(q):
    T = cadeia(q)[:, 6, :3, 3]
    return np.hypot(T[:, 0], T[:, 1])


def chega(p, direcoes, B, raio):
    for d in direcoes:
        r = resolver(p, d, base=B, n=90, passos=40, tol=0.004, tol_ang=0.05, prefere=raio_do_punho)
        if r and raio_do_punho(np.atleast_2d(r[0]))[0] <= raio:
            return True
    return False


# jeitos possíveis de a mão chegar em cada serviço
DE_CIMA = [(0, math.sin(g(t)), -math.cos(g(t))) for t in (0, 25, 45, -25, -45)] + [(math.sin(g(t)), 0, -math.cos(g(t))) for t in (30, -30)]
NA_FITA = [(0, math.cos(g(t)), -math.sin(g(t))) for t in (0, 30, 60, 90, 110)]
NA_PONTA = [(0, math.cos(g(t)), -math.sin(g(t))) for t in (0, 15, -15)] + [(math.sin(g(t)), math.cos(g(t)), 0) for t in (35, -35)]
VOLTA = [(0.07 * math.cos(g(a)), LEIRA_Y + 0.07 * math.sin(g(a)), LEIRA_H + ESTACA + 0.06) for a in range(0, 360, 60)]
SERVICOS = ("pôr a muda", "tirar mato", "fitilho a 30", "fitilho a 60", "fitilho a 90", "fitilho a 120", "por cima da estaca")


def trecho(caso):
    """Quantos centímetros de leira o braço cobre parado (dos dois lados do ponto em frente)."""
    lado, altura, raio, servico = caso
    B = base(lado, altura)
    ultimo = None
    for x in np.arange(0, 0.80, 0.05):
        if servico == "pôr a muda":
            ok = chega((x, LEIRA_Y, LEIRA_H - 0.01), DE_CIMA, B, raio)
        elif servico == "tirar mato":
            ok = chega((x, LEIRA_Y - 0.15, LEIRA_H), DE_CIMA, B, raio)
        elif servico == "por cima da estaca":
            ok = all(chega((x + a, b, c), NA_PONTA, B, raio) for a, b, c in VOLTA)
        else:
            ok = chega((x, LEIRA_Y - 0.08, LEIRA_H + int(servico.split()[-1]) / 100), NA_FITA, B, raio)
        if not ok:
            break
        ultimo = x
    return "não alcança" if ultimo is None else f"{200 * ultimo:.0f} cm"


def esticado(lado, altura):
    """Posição de cada peça com o braço todo esticado para fora."""
    B = base(lado, altura)
    for a in np.arange(0.78, 0.60, -0.01):
        r = resolver((0, lado + a, altura + 0.14), (0, 1, 0), base=B, n=120, passos=60, tol=0.004, tol_ang=0.05)
        if r:
            return B @ cadeia(r[0])[0]


def folga(lado, altura, bitola=0.60, inclinacao=0.08, puxao=2.0):
    """Vezes que o peso do rover segura o braço esticado para o lado mais baixo."""
    T = esticado(lado, altura)
    itens = [(60.0, 0.0, 0.35), (PESO_COLUNA, 0.0, 0.75), (PESO_LANCA, 0.5 * lado, altura)]          # rover, coluna, lança
    itens += [(m, *(M @ np.append(c, 1))[1:3]) for (m, c), M in zip(MASSAS, T)] + [(puxao, *T[-1][1:3, 3])]
    mom = [m * (bitola / 2 - (y + inclinacao * z)) for m, y, z in itens]
    return sum(x for x in mom if x > 0) / -sum(x for x in mom if x < 0)


def esforco_no_extensor(puxao=2.0):
    """Momento parado (N·m) na coluna e na ponta da lança, com o braço esticado e a mão puxando para baixo."""
    T = esticado(LANCA, 1.0)
    pecas = [(m, (M @ np.append(c, 1))[1]) for (m, c), M in zip(MASSAS, T)] + [(puxao, T[-1][1, 3])]
    coluna = sum(m * G * y for m, y in pecas) + PESO_LANCA * G * 0.5 * LANCA
    ponta = sum(m * G * (y - LANCA) for m, y in pecas)
    return coluna, ponta


def torques(q, F):
    """Torque em cada junta para sustentar o próprio braço e a força F na ponta."""
    T = cadeia(q)[0]
    tau = np.zeros(6)
    for j in range(6):
        eixo, o = T[j + 1][:3, 2] * JUNTAS[j][2][2], T[j + 1][:3, 3]
        for k in range(j + 1, 8):
            m, c = MASSAS[k]
            tau[j] += eixo @ np.cross((T[k] @ np.append(c, 1))[:3] - o, [0, 0, -G * m])
        tau[j] += eixo @ np.cross(T[7][:3, 3] - o, F)
    return tau


def puxa(p, d):
    q = resolver(p, d, (0, 1, 0), n=200, passos=70, tol=0.004, tol_ang=0.05)[0]
    a, b = 0.0, 200.0
    for _ in range(40):
        f = (a + b) / 2
        a, b = (f, b) if (np.abs(torques(q, np.array([0, 0, -f]))) <= PICO).all() else (a, f)
    return a / G


def ombro(x, carga):
    """Torque no ombro com a mão apontada para a frente, a 'x' metros da base, segurando 'carga' kg."""
    q = resolver((x, 0, 0.14), (1, 0, 0), (0, 1, 0), n=200, passos=70, tol=0.004, tol_ang=0.05)[0]
    return abs(torques(q, np.array([0, 0, -carga * G]))[1])


def forca_na_roda(peso=80.0, bitola=0.60, eixos=0.70, raio=0.20, rolagem=0.20, atrito=0.70, subida=0.08):
    """N·m de cada lado, sem folga: andando reto na subida e virando no lugar, em terra fofa. Conta simplificada."""
    W = peso * G
    reto = (rolagem + subida) * W / 2 * raio
    virando = (atrito * W * eixos / 4 / bitola + rolagem * W / 2) * raio
    return reto, virando


if __name__ == "__main__":
    lugares = (("sem extensor, no meio do rover", 0.0, 0.50), ("extensor embaixo", LANCA, 0.50), ("extensor no alto", LANCA, 1.00))
    casos = [(lado, alt, raio, s) for raio in (RAIO_BOM, 9.0) for _, lado, alt in lugares for s in SERVICOS]
    with ProcessPoolExecutor(4) as pool:
        r = dict(zip(casos, pool.map(trecho, casos)))
    for raio, titulo in ((RAIO_BOM, "NO RAIO QUE O FABRICANTE RECOMENDA"), (9.0, "ESTICANDO TUDO")):
        print(titulo)
        for nome, lado, alt in lugares:
            print(f"  {nome}: " + ", ".join(f"{s}: {r[(lado, alt, raio, s)]}" for s in SERVICOS))
    for bitola in (0.60, 0.52):
        print(f"folga contra tombar, com {100 * (bitola + 0.12):.0f} cm de largura: {folga(LANCA, 1.0, bitola):.1f} vezes")
    coluna, ponta = esforco_no_extensor()
    print(f"esforço parado: {coluna:.0f} N·m na coluna e {ponta:.0f} N·m na ponta da lança")
    print(f"ombro: {ombro(0.45, 1.5):.0f} a {ombro(0.605, 1.5):.0f} N·m no limite recomendado (1,5 kg a 45 cm), {ombro(0.765, 0):.0f} N·m esticado e sem peso")
    print(f"puxa {puxa((0.45, 0, -0.31), (0.4, 0, -0.92)):.1f} kg a 45 cm da base e {puxa((0.77, 0, 0.14), (1, 0, 0)):.1f} kg esticado")
    for bitola in (0.60, 0.52):
        reto, virando = forca_na_roda(bitola=bitola)
        print(f"força em cada lado, com {100 * (bitola + 0.12):.0f} cm de largura: {reto:.0f} N·m andando reto, {virando:.0f} N·m virando no lugar")
