"""Cinemática do reBot Arm B601-DM, com as medidas e os limites do URDF oficial (Seeed Studio, CERN-OHL-W 2.0)."""

from __future__ import annotations

import math

import numpy as np

# (origem xyz, rpy, eixo, limite de baixo, limite de cima) de cada junta, copiados do ReBot_Arm_DM.urdf
JUNTAS = [((-8.416e-05, 0, 0.08465), (0, 0, 0), (0, 0, 1), -math.radians(150), math.radians(150)),
          ((0.020084, 0.031625, 0.05555), (-math.pi / 2, 0, 0), (0, 0, -1), -math.pi, 0.0),
          ((-0.264, 0, 0), (0, 0, 0), (0, 0, 1), -math.pi, 0.0),
          ((0.2426, -0.054, -0.001625), (0, 0, 0), (0, 0, 1), -math.pi / 2, math.pi / 2),
          ((0.078308, -0.0375, -0.03), (-math.pi / 2, 0, 0), (0, 0, 1), -math.pi / 2, math.pi / 2),
          ((0.028008, 0, 0.04), (0, math.pi / 2, 0), (0, 0, 1), -math.pi, math.pi)]
PONTA = ((0, 0, 0.15539), (0, -math.pi / 2, math.pi))
MASSAS = [(0.8366, (0, 0, 0.0298)), (0.1613, (0, -0.0006, 0.0236)), (1.3266, (-0.1323, -0.0031, -0.0308)), (0.8353, (0.1210, -0.0536, -0.0310)),
          (0.5200, (0.0608, -0.0512, -0.0303)), (0.3830, (-0.0050, 0, 0.0386)), (0.3663, (0, 0, 0.0253)), (0.5000, (-0.0739, 0, 0))]
BAIXO = np.array([j[3] for j in JUNTAS])
CIMA = np.array([j[4] for j in JUNTAS])


def rpy(r, p, y):
    cr, sr, cp, sp, cy, sy = math.cos(r), math.sin(r), math.cos(p), math.sin(p), math.cos(y), math.sin(y)
    return np.array([[cy * cp, cy * sp * sr - sy * cr, cy * sp * cr + sy * sr],
                     [sy * cp, sy * sp * sr + cy * cr, sy * sp * cr - cy * sr], [-sp, cp * sr, cp * cr]])


def homog(R, t):
    T = np.eye(4)
    T[:3, :3], T[:3, 3] = R, t
    return T


FIXAS = [homog(rpy(*j[1]), j[0]) for j in JUNTAS]
T_PONTA = homog(rpy(*PONTA[1]), PONTA[0])


def cadeia(Q):
    """Q: (n,6). Devolve as matrizes (n,8,4,4): base, elos 1 a 6 e ponta dos dedos."""
    Q = np.atleast_2d(Q)
    n = len(Q)
    T = np.broadcast_to(np.eye(4), (n, 4, 4)).copy()
    out = [T]
    for k, (_, _, eixo, _, _) in enumerate(JUNTAS):
        s = eixo[2]
        c, sn = np.cos(Q[:, k] * s), np.sin(Q[:, k] * s)
        R = np.zeros((n, 4, 4))
        R[:, 0, 0], R[:, 0, 1], R[:, 1, 0], R[:, 1, 1], R[:, 2, 2], R[:, 3, 3] = c, -sn, sn, c, 1, 1
        T = T @ FIXAS[k] @ R
        out.append(T)
    out.append(T @ T_PONTA)
    return np.stack(out, 1)


def resolver(p, d, abre=None, base=np.eye(4), n=240, passos=70, seed=0, tol=0.002, tol_ang=0.02, prefere=None):
    """Acha os ângulos para a ponta chegar em p apontando em d (e abrindo os dedos na direção 'abre').

    Devolve (melhor q, erro de posição em m, erro de ângulo em rad) ou None se não alcançar.
    """
    inv = np.linalg.inv(base)
    p = (inv @ np.append(np.asarray(p, float), 1))[:3]
    d = inv[:3, :3] @ (np.asarray(d, float) / np.linalg.norm(d))
    if abre is not None:
        abre = inv[:3, :3] @ np.asarray(abre, float)
        abre = abre - d * (abre @ d)
        abre /= np.linalg.norm(abre)
    rng = np.random.default_rng(seed)
    Q = rng.uniform(BAIXO, CIMA, (n, 6))
    peso = 0.25

    def residuo(Q):
        T = cadeia(Q)[:, -1]
        e = [T[:, :3, 3] - p, peso * np.cross(T[:, :3, 0], d) + peso * 0.0]
        e.append(peso * (1 - T[:, :3, 0] @ d)[:, None])
        if abre is not None:
            s = np.sign(T[:, :3, 1] @ abre)
            s[s == 0] = 1
            e.append(0.5 * peso * np.cross(T[:, :3, 1] * s[:, None], abre))
        return np.concatenate(e, 1)

    lam = np.full(n, 1e-2)
    R = residuo(Q)
    C = (R ** 2).sum(1)
    for _ in range(passos):
        J = np.stack([(residuo(Q + 1e-5 * np.eye(6)[k]) - R) / 1e-5 for k in range(6)], 2)
        H = np.einsum("nki,nkj->nij", J, J)
        g = np.einsum("nki,nk->ni", J, R)
        dq = -np.linalg.solve(H + lam[:, None, None] * np.eye(6), g[..., None])[..., 0]
        Q2 = np.clip(Q + np.clip(dq, -0.5, 0.5), BAIXO, CIMA)
        R2 = residuo(Q2)
        C2 = (R2 ** 2).sum(1)
        ok = C2 < C
        Q, R, C = np.where(ok[:, None], Q2, Q), np.where(ok[:, None], R2, R), np.where(ok, C2, C)
        lam = np.where(ok, lam * 0.5, lam * 4).clip(1e-9, 1e3)
    T = cadeia(Q)[:, -1]
    ep = np.linalg.norm(T[:, :3, 3] - p, axis=1)
    ea = np.arccos(np.clip(T[:, :3, 0] @ d, -1, 1))
    if abre is not None:
        ea = np.maximum(ea, np.arccos(np.clip(np.abs(T[:, :3, 1] @ abre), -1, 1)))
    bom = (ep < tol) & (ea < tol_ang)
    if not bom.any():
        return None
    q = Q[bom]
    # entre as soluções, a mais folgada: longe dos limites, com o cotovelo para cima
    meio, faixa = (BAIXO + CIMA) / 2, (CIMA - BAIXO) / 2
    nota = (np.abs((q - meio) / faixa) ** 6).sum(1) if prefere is None else prefere(q)
    k = int(np.argmin(nota))
    return q[k], float(ep[bom][k]), float(ea[bom][k])
