"""Refaz as contas do PRD.md que usam o reBot: alcance por serviço, folga contra tombar e força para puxar.

Usa só as medidas e os limites do modelo oficial (rebot_cinematica.py).
Uso:  python contas.py            (cerca de 1 minuto)
"""

from __future__ import annotations

import math

import numpy as np

from rebot_cinematica import JUNTAS, MASSAS, cadeia, homog, resolver, rpy

LEIRA_Y, LEIRA_H, ESTACA = 0.70, 0.20, 1.30      # meio da leira a 70 cm do meio da rua, leira de 20 cm, estaca de 1,30 m
PICO = np.array([27, 27, 27, 7, 7, 7.0])         # N·m, limite de pico de cada junta no URDF oficial
g = math.radians


def base(lado, altura):
    """Base do braço a 'lado' metros do meio do rover, virada para a leira."""
    return homog(rpy(0, 0, math.pi / 2), (0, lado, altura))


def chega(p, direcoes, B):
    return any(resolver(p, d, base=B, n=70, passos=40, tol=0.004, tol_ang=0.05) for d in direcoes)


# jeitos possíveis de a mão chegar em cada serviço
DE_CIMA = [(0, math.sin(g(t)), -math.cos(g(t))) for t in (0, 25, 45, -25, -45)] + [(math.sin(g(t)), 0, -math.cos(g(t))) for t in (30, -30)]
NA_FITA = [(0, math.cos(g(t)), -math.sin(g(t))) for t in (0, 30, 60, 90, 110)]
NA_PONTA = [(0, math.cos(g(t)), -math.sin(g(t))) for t in (0, 15, -15)] + [(math.sin(g(t)), math.cos(g(t)), 0) for t in (35, -35)]
VOLTA = [(0.07 * math.cos(g(a)), LEIRA_Y + 0.07 * math.sin(g(a)), LEIRA_H + ESTACA + 0.06) for a in range(0, 360, 60)]


def trecho(testa):
    """Quantos centímetros de leira o braço cobre parado (dos dois lados do ponto em frente)."""
    ultimo = None
    for x in np.arange(0, 0.80, 0.05):
        if not testa(x):
            break
        ultimo = x
    return "não alcança" if ultimo is None else f"{200 * ultimo:.0f} cm"


def alcance(lado, altura):
    B = base(lado, altura)
    r = {"pôr a muda": trecho(lambda x: chega((x, LEIRA_Y, LEIRA_H - 0.01), DE_CIMA, B)),
         "tirar mato": trecho(lambda x: chega((x, LEIRA_Y - 0.15, LEIRA_H), DE_CIMA, B))}
    for h in (30, 60, 90, 120):
        r[f"fitilho a {h}"] = trecho(lambda x: chega((x, LEIRA_Y - 0.08, LEIRA_H + h / 100), NA_FITA, B))
    r["por cima da estaca"] = trecho(lambda x: all(chega((x + a, b, c), NA_PONTA, B) for a, b, c in VOLTA))
    return r


def folga(lado, altura, bitola=0.60, inclinacao=0.08, puxao=2.0):
    """Vezes que o peso do rover segura o braço esticado para o lado mais baixo."""
    B = base(lado, altura)
    for a in np.arange(0.78, 0.60, -0.01):
        r = resolver((0, lado + a, altura + 0.14), (0, 1, 0), base=B, n=120, passos=60, tol=0.004, tol_ang=0.05)
        if r:
            break
    T = B @ cadeia(r[0])[0]
    itens = [(60.0, 0.0, 0.35), (2.5, 0.0, 0.75), (3.0, lado / 2, altura)]          # rover, coluna, lança
    itens += [(m, *(M @ np.append(c, 1))[1:3]) for (m, c), M in zip(MASSAS, T)] + [(puxao, *T[-1][1:3, 3])]
    mom = [m * (bitola / 2 - (y + inclinacao * z)) for m, y, z in itens]
    return sum(x for x in mom if x > 0) / -sum(x for x in mom if x < 0)


def torques(q, F):
    """Torque em cada junta para sustentar o próprio braço e a força F na ponta."""
    T = cadeia(q)[0]
    tau = np.zeros(6)
    for j in range(6):
        eixo, o = T[j + 1][:3, 2] * JUNTAS[j][2][2], T[j + 1][:3, 3]
        for k in range(j + 1, 8):
            m, c = MASSAS[k]
            tau[j] += eixo @ np.cross((T[k] @ np.append(c, 1))[:3] - o, [0, 0, -9.81 * m])
        tau[j] += eixo @ np.cross(T[7][:3, 3] - o, F)
    return tau


def puxa(p, d):
    q = resolver(p, d, (0, 1, 0), n=200, passos=70, tol=0.004, tol_ang=0.05)[0]
    a, b = 0.0, 200.0
    for _ in range(40):
        f = (a + b) / 2
        a, b = (f, b) if (np.abs(torques(q, np.array([0, 0, -f]))) <= PICO).all() else (a, f)
    return a / 9.81


if __name__ == "__main__":
    for nome, lado, altura in (("sem extensor, no meio do rover", 0.0, 0.50), ("extensor embaixo", 0.35, 0.50), ("extensor no alto", 0.35, 1.00)):
        print(f"{nome}: " + ", ".join(f"{k}: {v}" for k, v in alcance(lado, altura).items()), flush=True)
    print(f"folga contra tombar: {folga(0.35, 1.0):.1f} vezes")
    print(f"puxa {puxa((0.45, 0, -0.31), (0.4, 0, -0.92)):.1f} kg a 45 cm da base e {puxa((0.77, 0, 0.14), (1, 0, 0)):.1f} kg esticado")
