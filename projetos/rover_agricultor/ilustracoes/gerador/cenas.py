"""Monta e fotografa as cenas 3D das pranchas do Agricultover.

Uso:  python cenas.py <pasta_de_saida> [<cena> ...] [--rascunho]     (sem nome de cena, faz todas)
Cada cena gera <nome>.png (fundo transparente) e <nome>.json (posição de cada peça na imagem, para as chamadas).
"""

from __future__ import annotations

import json
import math
import os
import random
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy  # noqa: E402
import numpy as np  # noqa: E402
from bpy_extras.object_utils import world_to_camera_view  # noqa: E402
from mathutils import Vector  # noqa: E402

import modelo_3d as m  # noqa: E402
import rebot as r  # noqa: E402
import rebot_cinematica as rc  # noqa: E402

RASCUNHO = "--rascunho" in sys.argv
NUCLEOS = int(os.environ.get("NUCLEOS", max(2, (os.cpu_count() or 4) - 2)))


# ------------------------------------------------------------------ estúdio

def nova(px, py, amostras=72, mundo=(0.92, 0.95, 1.0), forca=0.55):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = 14 if RASCUNHO else amostras
    s.cycles.use_adaptive_sampling = True
    s.cycles.adaptive_threshold = 0.06 if RASCUNHO else 0.028
    s.cycles.use_denoising = True
    s.cycles.denoiser = "OPENIMAGEDENOISE"
    s.cycles.max_bounces = 6
    s.cycles.transparent_max_bounces = 8
    s.cycles.caustics_reflective = False
    s.cycles.caustics_refractive = False
    s.render.threads_mode = "FIXED"
    s.render.threads = NUCLEOS
    s.render.resolution_x, s.render.resolution_y = px, py
    s.render.resolution_percentage = 42 if RASCUNHO else 100
    s.render.film_transparent = True
    s.render.image_settings.file_format = "PNG"
    s.render.image_settings.color_mode = "RGBA"
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    w = bpy.data.worlds.new("mundo")
    w.use_nodes = True
    bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs[0].default_value = (*mundo, 1)
    bg.inputs[1].default_value = forca
    s.world = w
    return s


def luz_area(pos, alvo, tam, potencia, cor=(1, 1, 1)):
    d = bpy.data.lights.new("area", "AREA")
    d.shape = "DISK"
    d.size = tam
    d.energy = potencia
    d.color = cor
    o = m.ligar(bpy.data.objects.new("area", d))
    o.location = pos
    o.rotation_euler = (Vector(alvo) - Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    return o


def sol(direcao, potencia=3.6, suave=2.5, cor=(1.0, 0.95, 0.87)):
    d = bpy.data.lights.new("sol", "SUN")
    d.energy = potencia
    d.angle = math.radians(suave)
    d.color = cor
    o = m.ligar(bpy.data.objects.new("sol", d))
    o.rotation_euler = Vector(direcao).to_track_quat("-Z", "Y").to_euler()
    return o


def estudio(raio=1.0, alvo=(0, 0, 0.5), k=1.0):
    e = raio * raio * k
    luz_area(Vector(alvo) + Vector((1.6, -2.2, 2.6)) * raio, alvo, 1.7 * raio, 150 * e, (1, 0.97, 0.93))
    luz_area(Vector(alvo) + Vector((-2.6, -0.8, 1.5)) * raio, alvo, 2.2 * raio, 55 * e, (0.90, 0.95, 1))
    luz_area(Vector(alvo) + Vector((-0.6, 2.6, 2.2)) * raio, alvo, 1.6 * raio, 110 * e, (1, 1, 1))


def chao_de_sombra(z=0.0, tam=40):
    o = m.caixa((tam, tam, 0.001), (0, 0, z - 0.0005), m.material("chao", "#FFFFFF", 0.9), 0)
    o.is_shadow_catcher = True
    return o


def camera(pos, alvo, lente=60.0, orto=None, desl=(0, 0), foco=None, abertura=8.0):
    d = bpy.data.cameras.new("cam")
    d.sensor_width = 36
    if orto:
        d.type = "ORTHO"
        d.ortho_scale = orto
    else:
        d.lens = lente
    d.shift_x, d.shift_y = desl
    d.clip_start, d.clip_end = 0.005, 200
    if foco is not None:
        d.dof.use_dof = True
        d.dof.focus_distance = (Vector(foco) - Vector(pos)).length
        d.dof.aperture_fstop = abertura
    o = m.ligar(bpy.data.objects.new("cam", d))
    o.location = pos
    dire = Vector(alvo) - Vector(pos)
    cima = "Y"
    o.rotation_euler = dire.to_track_quat("-Z", cima).to_euler()
    bpy.context.scene.camera = o
    return o


def fotografar(saida, nome, ancoras=None, extra=None):
    s = bpy.context.scene
    bpy.context.view_layer.update()
    pos = {}
    for k, v in (ancoras or {}).items():
        c = world_to_camera_view(s, s.camera, Vector(v))
        pos[k] = [round(c.x * s.render.resolution_x, 1), round((1 - c.y) * s.render.resolution_y, 1)]
    json.dump(dict(largura=s.render.resolution_x, altura=s.render.resolution_y, pontos=pos, **(extra or {})),
              open(os.path.join(saida, nome + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    s.render.filepath = os.path.join(saida, nome + ".png")
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print(f"  {nome}: {time.time() - t:.0f} s", flush=True)


# ------------------------------------------------------------------ cenas

def ceu(forca):
    next(n for n in bpy.context.scene.world.node_tree.nodes if n.type == "BACKGROUND").inputs[1].default_value = forca


def ar_livre():
    """Luz de roça: sol da manhã e céu claro, com sombra macia."""
    sol((0.55, 0.62, -1.0), 4.0, 3.0)
    ceu(0.85)


def fantasmar(objetos):
    f = m.M("fantasma")
    for o in objetos:
        if o.type in {"MESH", "CURVE", "FONT"}:
            for k in range(len(o.data.materials)):
                o.data.materials[k] = f


def mover(antes, desl):
    """Leva para outro lugar tudo o que foi criado depois da lista 'antes'."""
    bpy.context.view_layer.update()
    for o in set(bpy.data.objects) - antes:
        if o.parent is None:
            o.matrix_world.translation = o.matrix_world.translation + Vector(desl)


def plantas(posicoes, alturas=(0.80,), seed=0, frutos=True):
    """Pés de tomate repetidos a partir de poucos modelos, com giro e tamanho variados."""
    rnd = random.Random(seed)
    modelos = [m.pe_malha(h, 20 + 7 * k + seed, frutos) for k, h in enumerate(alturas)]
    for x, y, z in posicoes:
        m.por(rnd.choice(modelos), (x, y, z), rnd.uniform(0, 6.28), rnd.uniform(0.92, 1.06), "pe")


# --- o rover montado

def rover(centro=(0, 0), giro=90.0, altura=r.BAIXO, ponta=None, direcao=(0, 0.3, -0.95), abre=(1, 0, 0), abertura=0.03, modulos=("bandeja", "rolo"),
          frente=None, fitilho=False, lado_fita=1, dedo="nosso", lado_rolo=1, so_braco=False):
    """Base, extensor e reBot, com a ponta dos dedos no lugar pedido. Devolve onde ficou cada peça."""
    C = Vector((centro[0], centro[1], 0))
    if frente is None and ponta is not None:
        B0 = r.base_do_braco(giro, altura, centro=centro)
        frente = math.degrees(math.atan2(ponta[1] - B0[1, 3], ponta[0] - B0[0, 3]))
    B = r.base_do_braco(giro, altura, centro=centro, frente=frente)
    X = {}
    if not so_braco:
        antes = set(bpy.data.objects)
        m.base(modulos=modulos, lado_rolo=lado_rolo)
        mover(antes, C)
        X = r.extensor(giro, altura, centro=centro)
    q = r.pose(ponta, direcao, abre, B)
    P = r.braco(q, B, abertura, dedo)
    P.update(X)
    P["q"] = np.degrees(q)
    if fitilho:
        rolo = C + Vector((-0.215, lado_rolo * 0.115, 0.612))
        r.fitilho_no_braco(P, [rolo, rolo + Vector((0.02, 0, 0.16)), X["olhal"]], lado_fita)
    return P


def ancoras(P, *nomes, **extra):
    return {**{k: P[k] for k in nomes}, **extra}


# --- prancha 00

def visao_geral(saida):
    nova(2200, 1800, 72)
    estudio(1.35, (0.1, 0, 0.65), 0.80)
    chao_de_sombra()
    P = rover(giro=0, altura=0.75, ponta=(0.80, -0.27, 0.67), direcao=(0.60, -0.16, -0.78), abre=(0.25, 0.97, 0), abertura=0.05)
    camera((2.75, -3.65, 1.95), (0.19, -0.02, 0.60), 84, desl=(0, -0.052))
    T = P["T"]
    g = lambda k, q: Vector((T[k] @ np.append(q, 1))[:3])
    fotografar(saida, "visao_geral", ancoras(P, "ponta", "camera", "pino", "lanca", "camera_alta", "coluna",
        braco=g(2, (-0.15, 0.0, -0.065)), garra=g(7, (-0.09, -0.07, 0.0)), dedos=g(7, (-0.018, -0.03, 0.0)), cotovelo=g(3, (0, 0, -0.07)),
        motor=(0.215, -0.239, 0.275), bateria=(0.0, -0.108, 0.262), roda=(0.35, -0.36, 0.13), bandeja=(0.40, -0.19, 0.51), rolo=(-0.215, 0.06, 0.60),
        botao=(-0.375, -0.155, 0.548), chassi=(-0.30, -0.189, 0.41), chapa=(-0.12, -0.15, 0.483), pe=(0, 0, 0.485), eletronica=(-0.40, -0.125, 0.54), pneu=(-0.35, -0.36, 0.33)))


def _vista(saida, nome, pos, alvo, orto, px, py):
    nova(px, py, 64)
    estudio(1.35, (0, 0, 0.5), 0.75)
    rover(giro=0, altura=0.75, ponta=(0.80, 0.0, 0.62), direcao=(0.45, 0, -0.89), abre=(0, 1, 0), abertura=0.05)
    camera(pos, alvo, orto=orto)
    fotografar(saida, nome, dict(origem=(0, 0, 0), x1=(1, 0, 0), y1=(0, 1, 0), z1=(0, 0, 1)))


def vista_lateral(saida):
    _vista(saida, "vista_lateral", (0, -6, 0.62), (0.13, 0, 0.62), 1.62, 972, 780)


def vista_frontal(saida):
    _vista(saida, "vista_frontal", (6, 0, 0.62), (0, 0, 0.62), 1.30, 600, 780)


def vista_superior(saida):
    _vista(saida, "vista_superior", (0.13, 0, 6), (0.13, 0.00001, 0), 1.62, 972, 540)


# --- prancha 01

def alcance_cima(saida):
    nova(1700, 1445, 64)
    sol((0.45, -0.40, -1.0), 3.8, 4.0)
    ceu(0.9)
    m.bloco_de_terra(-1.80, 1.80, -1.53, 1.53, 0.016, -0.2, trilhas=((-0.30, -1.8, 0.35), (0.30, -1.8, 0.35)))
    m.torroes(-1.75, 1.75, -1.48, 1.48, 1500)
    z = m.LEIRA_H
    plantas([(x, y, z) for y in (-0.70, 0.70) for x in np.arange(-1.75, 1.8, 0.5) if not (y > 0 and x > 0.2)], (0.30, 0.26, 0.33), 3, False)
    plantas([(-0.25, 0.70, z)], (0.13,), 4, False)
    P = rover(giro=90, altura=r.BAIXO, ponta=(0.25, 0.70, z + 0.02), direcao=(0.10, 0.36, -0.93), abre=(1, 0, 0), abertura=0.034)
    m.por(m.muda_malha(0.11, 2, True), (0.25, 0.70, z + 0.035), 0.4)
    camera((0, 0, 9), (0, 0.00001, 0), orto=3.60)
    fotografar(saida, "alcance_cima", ancoras(P, "ponta", "base", origem=(0, 0, 0), x1=(1, 0, 0), y1=(0, 1, 0)))


def alcance_cima_f(saida):
    nova(1700, 1445, 32)
    estudio(1.5, (0, 0, 1), 0.8)
    for g, av in ((0, 0.70), (180, 0.72), (270, 0.70)):
        c, sn = math.cos(math.radians(g)), math.sin(math.radians(g))
        rover(giro=g, altura=0.80, ponta=((0.35 + av) * c, (0.35 + av) * sn, 0.80), direcao=(c, sn, -0.35), abre=(-sn, c, 0), so_braco=True)
        m.caixa((0.265, 0.05, 0.05), (0.1625 * c, 0.1625 * sn, 0.839), m.M("fantasma"), 0.004, eixo_x=(c, sn, 0))
    fantasmar(bpy.data.objects)
    camera((0, 0, 9), (0, 0.00001, 0), orto=3.60)
    fotografar(saida, "alcance_cima_f")


def _alcance_lado(saida, nome, alto):
    nova(1400, 1400, 72)
    sol((-0.75, 0.45, -0.95), 3.4, 4.0)
    ceu(0.95)
    m.bloco_de_terra(-0.95, 0.55, -1.02, 1.30, 0.016, -0.24)
    m.torroes(-0.9, 0.5, -0.98, 1.26, 700)
    z = m.LEIRA_H
    topo = None
    if alto:
        plantas([(x, y, z) for y in (-0.70, 0.70) for x in (-0.80, -0.30)], (1.02, 0.95), 2)
    else:
        plantas([(x, y, z) for y in (-0.70, 0.70) for x in (-0.80, -0.32)], (0.13, 0.12), 2, False)
    m.estaca(-0.52, -0.70, z, 1.30, 1)
    if alto:
        pos, raio, _ = m.estaca(0.0, 0.70, z, 1.30, 4)
        topo = Vector(pos(1.30))
        P = rover(giro=90, altura=r.ALTO, ponta=(topo.x, topo.y + 0.045, topo.z + 0.055), direcao=(0, 0.97, -0.20), abre=(0, 0.20, 0.97), abertura=0.004, modulos=("rolo",), fitilho=True, lado_fita=1)
        # a fita vem da estaca anterior, sobe em volta desta e chega na mão, por cima da ponta
        cam, h = [(-0.93, 0.635, z + 0.90), (-0.30, 0.637, z + 0.90)], 0.90
        for k in range(41):
            zk = h + (1.27 - h) * (k / 40) ** 1.15
            q, a, rr = pos(zk), -math.pi / 2 - 0.35 + 2 * math.pi * 0.70 * k / 40, raio(zk) + 0.004
            cam.append((q[0] + rr * math.cos(a), q[1] + rr * math.sin(a), q[2]))
        m.fita(cam + [tuple(P["ponta"] - P["d"] * 0.0225)], 0.0040)
    else:
        m.estaca(-0.52, 0.70, z, 1.30, 4)
        P = rover(giro=90, altura=r.BAIXO, ponta=(0, 0.70, z + 0.02), direcao=(0, 0.34, -0.94), abre=(1, 0, 0), abertura=0.034, modulos=("bandeja",))
        m.por(m.muda_malha(0.13, 2, True), (0, 0.70, z + 0.035), 0.9)
    camera((8, 0, 0.84), (0, 0.14, 0.84), orto=2.16)
    fotografar(saida, nome, ancoras(P, "ponta", "base", "ombro", "cotovelo", origem=(0, 0, 0), y1=(0, 1, 0), z1=(0, 0, 1)))


def alcance_baixo(saida):
    _alcance_lado(saida, "alcance_baixo", False)


def alcance_alto(saida):
    _alcance_lado(saida, "alcance_alto", True)


# --- prancha 02

def mao_destaque(saida):
    nova(1700, 1500, 80)
    estudio(0.26, (0, 0, 0.09), 0.80)
    luz_area((0.10, -0.50, -0.16), (0, 0, 0.07), 0.34, 1.2, (1, 0.98, 0.95))
    W = r.referencia((0, 0, 0), (0, 0, -1), (1, 0, 0))
    P = r.mao_solta(W, 0.0, 0.0, 0.046, "nosso", True, desde=5)
    camera((0.36, -0.66, -0.075), (0.004, 0, 0.082), 74)
    T = P["T"]
    g = lambda q: Vector((T[7] @ np.append(q, 1))[:3])
    fotografar(saida, "mao_destaque", dict(ponta=(0, 0, 0), camera=P["camera"], canaleta=g((-0.0225, -0.0235, -0.002)), unha=g((-0.002, 0.024, 0.0)),
        macia=g((-0.012, 0.033, 0.0)), suporte=g((-0.052, 0.049, 0.0)), guia=g((-0.088, 0.088, 0.0)), motor=g((-0.135, 0.030, 0.0)), carrinho=g((-0.074, 0.050, 0.018))))


def _mao_vista(saida, nome, pos, larg=900, alvo=(0, 0, 0.082)):
    nova(larg, 1000, 64)
    estudio(0.26, (0, 0, 0.09), 0.72)
    r.mao_solta(r.referencia((0, 0, 0), (0, 0, -1), (1, 0, 0)), 0.0, 0.0, 0.060, "nosso", True, desde=6)
    camera(pos, alvo, orto=0.24 * max(1.0, larg / 1000))
    fotografar(saida, nome, dict(origem=(0, 0, 0), x1=(0.1, 0, 0), y1=(0, 0.1, 0), z1=(0, 0, 0.1)))


def mao_frente(saida):
    _mao_vista(saida, "mao_frente", (0, 1.5, 0.082))


def mao_lado(saida):
    _mao_vista(saida, "mao_lado", (1.5, -0.024, 0.082), 1100, (0, -0.024, 0.082))


def garras(saida):
    """As três opções de dedo na mesma garra: a de fábrica, a nossa e a macia."""
    nova(1800, 700, 90)
    estudio(0.30, (0, 0, 0.02), 0.80)
    pts = {}
    for k, dd in enumerate(("original", "nosso", "macio")):
        x = -0.27 + 0.27 * k
        r.mao_solta(r.referencia((x, 0, 0), (0, 0, -1), (1, 0, 0)), 0, 0, 0.044, dd, False, desde=6)
        pts[dd] = (x, 0, -0.035)
        pts[dd + "_ponta"] = (x + 0.03, 0, 0.01)
    camera((0.0, -1.30, 0.20), (0, 0, 0.052), 64)
    fotografar(saida, "garras", pts)


def gesto_muda(saida):
    nova(1290, 1000, 80)
    sol((-0.35, 0.80, -1.0), 3.6, 5.0)
    kw = dict(leiras=(0,), covas=((0, 0, 0.036, 0.055),), rugoso=0.45)
    m.bloco_de_terra(-0.40, 0.40, -0.28, 0.34, 0.004, 0.08, **kw)
    m.torroes(-0.39, 0.39, -0.27, 0.33, 1600, tam=(0.0012, 0.0085), **kw)
    topo = m.LEIRA_H + 0.030
    m.por(m.muda_malha(0.125, 2, True), (0, 0, topo), 0.9)
    B = rc.homog(rc.rpy(0, 0, math.atan2(-0.35, -0.30)), (0.30, 0.35, 0.50))
    d = Vector((-0.52, -0.38, -0.76)).normalized()
    pt = Vector((0, 0, topo - 0.026)) + d * 0.010
    r.braco(r.pose(pt, d, d.cross(Vector((0, 0, 1))), B), B, 0.031)
    camera((-0.12, -0.86, 0.54), (0.055, 0, m.LEIRA_H + 0.090), 58)
    fotografar(saida, "gesto_muda", dict(torrao=(0, 0, topo - 0.02), muda=(0, 0, topo + 0.07), cova=(-0.045, -0.02, m.LEIRA_H)))


def gesto_fita(saida):
    nova(1290, 1000, 80)
    sol((-0.35, 0.80, -1.0), 3.6, 5.0)
    pos, raio, _ = m.estaca(0, 0, 0, 1.30, 7, enterra=0.10, r=0.020)
    h = 0.60
    c = Vector(pos(h))
    fim = Vector((0.155, -0.070, h + 0.006))
    m.fita([(-0.62, -0.075, h - 0.004), (-0.30, -0.066, h - 0.002)] + m.volta(c, raio(h) + 0.0035, -math.pi / 2 - 0.35, 1.12, 0.016) + [tuple(fim)], 0.0030)
    plantas([(-0.33, 0.17, 0.0), (0.34, 0.20, 0.0), (0.02, 0.36, 0.0)], (0.80, 0.74), 5, True)
    B = rc.homog(rc.rpy(0, 0, math.atan2(0.28, -0.30)), (0.46, -0.35, 0.80))
    d = Vector((-0.16, 0.30, -0.94)).normalized()
    P = r.braco(r.pose(fim + d * 0.0225, d, (0, 1, 0.3), B), B, 0.003)
    r.fitilho_no_braco(P, [(0.46, -0.45, 0.70), (0.46, -0.44, 0.86)], 1 if P["lado"].x > 0 else -1, 0.0030)
    camera((-0.02, -1.00, h + 0.24), (0.058, 0, h + 0.050), 62)
    fotografar(saida, "gesto_fita", dict(estaca=c, fita=(-0.2, -0.066, h), mao=fim))


def gesto_broto(saida):
    nova(1290, 1000, 80)
    sol((-0.5, 0.75, -1.0), 3.6, 5.0)
    rnd = random.Random(4)
    g = m.Malha()
    z = np.linspace(-0.30, 0.34, 16)
    P = np.stack([0.006 * np.sin(5 * z), 0.004 * np.cos(6 * z), z], 1)
    V, F = m.tubo(P, np.linspace(0.0082, 0.0062, 16), 14)
    g.add(V, F, 0)
    for h, a, c in ((0.0, 0.10, 0.27), (-0.12, 2.7, 0.24), (0.135, 3.5, 0.23), (0.235, 0.4, 0.20), (-0.20, 0.2, 0.22)):
        m.folha(g, (0.004 * math.cos(a), 0.004 * math.sin(a), h), a, 0.75, c, rnd)
    # broto na axila da folha
    B = np.array([[0.006, 0, 0.004], [0.014, -0.002, 0.024], [0.023, -0.003, 0.050], [0.029, -0.004, 0.074]])
    V, F = m.tubo(B, [0.0034, 0.0032, 0.0026, 0.0018], 9)
    g.add(V, F, 2)
    for k in range(4):
        m.folha(g, B[2] + (B[3] - B[2]) * k / 3, 0.5 + 2.3 * k, 1.05, 0.052 - 0.006 * k, rnd, mi_folha=2, mi_caule=2, pares=2)
    g.objeto("galho", [m.M("caule"), m.M("folha"), m.M("broto")])
    d = Vector((-0.86, 0.10, -0.50)).normalized()
    pt = Vector((0.013, -0.002, 0.021)) + d * 0.010
    Bs = rc.homog(rc.rpy(0, 0, math.pi), (0.50, 0.02, 0.02))
    r.braco(r.pose(pt, d, (0.16, 0.98, 0), Bs), Bs, 0.0062)
    camera((-0.30, -0.52, 0.40), (0.052, 0.010, 0.018), 62, foco=(0.02, 0, 0.02), abertura=18)
    fotografar(saida, "gesto_broto", dict(caule=(0.0, 0, -0.10), broto=(0.026, -0.004, 0.066), base=(0.013, 0, 0.02)))


def gesto_mato(saida):
    nova(1290, 1000, 80)
    sol((-0.5, 0.75, -1.0), 3.6, 5.0)
    kw = dict(leiras=(), covas=((0, 0, 0.026, 0.030),), rugoso=0.55)
    m.bloco_de_terra(-0.40, 0.40, -0.28, 0.34, 0.004, -0.10, **kw)
    m.torroes(-0.39, 0.39, -0.27, 0.33, 1700, tam=(0.0012, 0.0085), **kw)
    zc = 0.036
    m.mato(0, 0, zc, 3, 0.105)
    rnd = random.Random(8)
    g = m.Malha()
    for k in range(16):
        a, p = rnd.uniform(0, 6.28), np.array([0, 0, zc + 0.002])
        pts = [p]
        for q in range(7):
            a += rnd.uniform(-0.5, 0.5)
            p = p + np.array([math.cos(a) * 0.0030, math.sin(a) * 0.0030, -rnd.uniform(0.004, 0.0085)])
            pts.append(p)
        V, F = m.tubo(pts, np.linspace(0.0011, 0.0004, len(pts)), 5)
        g.add(V, F, 0)
    g.objeto("raizes", [m.M("raiz")])
    for x, y, k, t in ((-0.17, 0.10, 11, 0.055), (0.21, 0.02, 12, 0.06), (0.15, -0.13, 14, 0.045)):
        m.mato(x, y, float(m.altura_solo(np.array([x]), np.array([y]), **kw)[0]) - 0.004, k, t)
    B = rc.homog(rc.rpy(0, 0, math.atan2(-0.40, -0.22)), (0.22, 0.40, 0.30))
    d = Vector((-0.36, -0.36, -0.86)).normalized()
    pt = Vector((0, 0, zc + 0.006)) + d * 0.010
    r.braco(r.pose(pt, d, d.cross(Vector((0, 0, 1))), B), B, 0.010)
    camera((0.02, -0.86, 0.42), (0.035, 0, 0.082), 60)
    fotografar(saida, "gesto_mato", dict(raiz=(0, 0, 0.015), solo=(0.15, -0.2, 0)))


# --- prancha 03

def fitacao(saida):
    nova(2400, 1500, 84)
    ceu(0.85)
    sol((0.55, 0.62, -1.0), 4.0, 3.0)
    kw = dict(leiras=(0.70,), trilhas=((-0.30, -0.6, 2.75), (0.30, -0.6, 2.75)))
    m.bloco_de_terra(-0.58, 3.62, -0.62, 1.22, 0.018, -0.24, **kw)
    m.torroes(-0.55, 3.58, -0.58, 1.18, 2600, **kw)
    z = m.LEIRA_H
    m.gotejo(-0.56, 3.60, 0.70, -0.13, **kw)
    plantas([(x, 0.70, z) for x in np.arange(-0.25, 3.4, 0.5)], (0.80, 0.74, 0.84), 6)
    est = [m.estaca(x, 0.70, z, 1.30, k) for x, k in ((0.0, 1), (3.0, 7))]
    # camada de 30 cm pronta dos dois lados
    for lado in (-1, 1):
        pts = [(-0.56, 0.70 + lado * 0.062, z + 0.30)]
        for pos, raio, _ in est:
            c = Vector(pos(0.30))
            v = m.volta(c, raio(0.30) + 0.004, -math.pi / 2 - 0.2, 1.0, 0.014)
            pts += v if lado < 0 else [(q[0], 2 * c.y - q[1], q[2]) for q in v]
        m.fita(pts + [(3.60, 0.70 + lado * 0.062, z + 0.30)], 0.0044)
    # camada de 60 cm em andamento: a mão leva o fitilho até a segunda estaca
    c = Vector(est[0][0](0.60))
    alvo = Vector((2.78, 0.575, z + 0.60))
    m.fita([(-0.56, 0.632, z + 0.60)] + m.volta(c, est[0][1](0.60) + 0.004, -math.pi / 2 - 0.2, 1.0, 0.014) + [tuple(alvo)], 0.0044)
    d = Vector((0.40, 0.52, -0.75)).normalized()
    P = rover((2.32, 0), 90, r.ALTO, alvo + d * 0.0225, d, (0, 0.80, 0.55), 0.004, modulos=("rolo",), fitilho=True, lado_fita=1)
    camera((5.20, -4.90, 2.85), (1.60, 0.23, 0.33), 47)
    fotografar(saida, "fitacao", ancoras(P, "pino", "coluna", "olhal", "cotovelo", "lanca", mao=alvo, rolo=Vector((2.105, 0.115, 0.61)),
        rua=(0.55, -0.22, 0.0), leira=(-0.58, 0.70, 0.10), estaca=(3.0, 0.70, z + 1.20), estaca0=(0, 0.70, z + 1.20),
        fita30=(0.98, 0.638, z + 0.30), fita60=(0.98, 0.615, z + 0.60), e0=(0, 0.70, z + 1.30), e1=(3.0, 0.70, z + 1.30), gotejo=(0.55, 0.57, z),
        p1=(0.75, 0.70, z), p2=(1.25, 0.70, z), frente0=(-0.58, -0.62, 0), frente1=(3.62, -0.62, 0), base_z=(3.0, 0.70, z)))


def _etapa(saida, n):
    """As três etapas na estaca, vistas da rua. 1 leva, 2 passa por cima da ponta, 3 baixa a laçada e segue."""
    nova(1100, 1000, 72)
    sol((-0.35, 0.80, -1.0), 3.6, 5.0)
    topo, h = 0.90, 0.50                       # a leira está em z = -0,40: estaca de 1,30 m e camada de 90 cm
    pos, raio, _ = m.estaca(0, 0, 0, topo, 7, enterra=0.40, r=0.020)
    plantas([(-0.36, 0.16, -0.36), (0.36, 0.18, -0.36), (0.02, 0.38, -0.36)], (0.80, 0.74), 5, False)
    c = Vector(pos(h))
    a0 = -math.pi / 2 - 0.35
    ini = [(-0.85, -0.075, h - 0.004), (-0.30, -0.064, h - 0.002)]
    if n == 1:
        fim, d, eixo, bx = Vector((-0.175, -0.062, h)), Vector((0.10, 0.40, -0.91)), (0, 0.9, 0.4), -0.56
        cam = []
    elif n == 2:
        cam = []
        for k in range(41):
            zk = h + (topo - 0.03 - h) * (k / 40) ** 1.15
            q, a = pos(zk), a0 + 2 * math.pi * 0.70 * k / 40
            rr = raio(zk) + 0.0036
            cam.append((q[0] + rr * math.cos(a), q[1] + rr * math.sin(a), zk))
        t = pos(topo - 0.001)
        fim, d, eixo, bx = Vector((t[0] - 0.030, t[1] + 0.045, topo + 0.050)), Vector((0.50, 0.85, -0.12)), (0.05, 0.12, 0.99), -0.30
    else:
        cam = m.volta(c, raio(h) + 0.0035, a0, 1.12, 0.016)
        fim, d, eixo, bx = Vector((0.200, -0.074, h + 0.008)), Vector((-0.10, 0.40, -0.91)), (0, 0.9, 0.4), 0.55
    d = d.normalized()
    m.fita(ini + cam + [tuple(fim)], 0.0034)
    B = rc.homog(rc.rpy(0, 0, math.atan2(fim.y + 0.35, fim.x - bx)), (bx, -0.35, 0.40))
    P = r.braco(r.pose(fim + d * 0.0225, d, eixo, B), B, 0.003)
    m.caixa((0.120, 0.210, 0.00635), (bx, -0.395, 0.410825), r.mat("extensor"), 0.002)          # ponta da lança, que segura o braço
    lado = 1 if P["T"][2][1, 2] < 0 else -1               # do lado de quem olha
    r.fitilho_no_braco(P, [(bx, -0.45, 0.30), (bx, -0.44, 0.46)], lado, 0.0032)
    camera((0.05, -1.75, h + 0.60), (0.0, 0, h + 0.18), 52)
    fotografar(saida, f"etapa{n}", dict(estaca=c, mao=fim, topo=(pos(topo)[0], pos(topo)[1], topo), camada=(-0.30, -0.064, h),
                                        dir=(0.10, -0.03, topo + 0.02), esq=(-0.10, -0.03, topo + 0.02), alto=(0, 0, topo + 0.16)))


def etapa1(saida):
    _etapa(saida, 1)


def etapa2(saida):
    _etapa(saida, 2)


def etapa3(saida):
    _etapa(saida, 3)


def corte_leira(saida):
    nova(900, 1300, 64)
    sol((-0.75, 0.45, -0.95), 3.4, 4.0)
    ceu(0.95)
    kw = dict(leiras=(0,))
    m.bloco_de_terra(-0.5, 0.30, -0.55, 0.55, 0.015, -0.22, **kw)
    m.torroes(-0.45, 0.28, -0.52, 0.52, 320, **kw)
    z = m.LEIRA_H
    plantas([(0.0, 0, z)], (1.12,), 9)
    m.estaca(-0.28, 0.0, z, 1.30, 2)
    m.gotejo(-0.48, 0.29, 0, -0.13, **kw)
    for h in (0.30, 0.60, 0.90, 1.20):
        for s in (-1, 1):
            m.fita([(-0.48, s * 0.075, z + h), (0.29, s * 0.075, z + h)], 0.0060)
    camera((6, 0, 0.66), (0, 0, 0.66), orto=1.86)
    fotografar(saida, "corte_leira", dict(origem=(0, 0, 0), y1=(0, 1, 0), z1=(0, 0, 1), topo=(0, 0, z)))


# --- prancha 04

def roca(saida):
    nova(2400, 1500, 84)
    ar_livre()
    ceu(0.8)
    ys = (1.6, 3.0, 4.4)
    kw = dict(leiras=ys, fim=(2.5, 17.5), rugoso=1.0)
    m.bloco_de_terra(0, 20, 0, 5.7, 0.045, -0.55, **kw)
    kv = dict(leiras=(), rugoso=0.6)
    g = m.bloco_de_terra(0, 20, 5.7, 10, 0.06, -0.55, **kv)
    g.data.materials[0] = m.M("grama")
    m.torroes(0.2, 19.8, 0.2, 5.6, 3000, tam=(0.008, 0.040), **kw)
    z = m.LEIRA_H
    pos = [(2.75 + 0.5 * k, y, z) for y in ys for k in range(30)]
    plantas(pos, (0.56, 0.50, 0.60, 0.53), 12, False)
    for i, y in enumerate(ys):
        est = [m.estaca(2.5 + 3.0 * k, y, z, 1.30, 10 * i + k, r=0.030) for k in range(6)]
        for s in (-1, 1):
            for h in (0.30, 0.60):
                pts = []
                for p, raio, _ in est:
                    c = Vector(p(h))
                    pts.append((c.x, c.y + s * (raio(h) + 0.03), c.z))
                m.fita(pts, 0.0100)
        m.gotejo(2.6, 18.75, y, -0.17, **kw)
    # água: da torneira até as três linhas de gotejo
    m.fio([(19.25, 9.05, 0.05), (18.75, 8.80, 0.05), (18.75, 5.5, 0.05), (18.75, 1.43, 0.05)], 0.020, m.M("mangueira"), False)
    # segunda cultura (opcional): alface em dois canteiros
    rnd = random.Random(5)
    for y in (7.2, 8.6):
        m.caixa((8.4, 0.90, 0.18), (5.6, y, 0.07), m.M("solo"), 0.06)
        for k in range(20):
            for s in (-0.26, 0.0, 0.26):
                a = m.Malha()
                for q in range(11):
                    t = 2.4 * q
                    c = 0.140 * (0.72 + 0.35 * rnd.random())
                    V, F = m.foliolo(c, c * 0.95, rnd, 7, 0.8, 0.2)
                    a.add(V, F, 0, m._base((math.cos(t), math.sin(t), 0.35 + 0.09 * q)), (1.8 + 0.4 * k, y + s, 0.16))
                a.objeto("alface", [m.M("folhamuda")])
    # pista de terra batida e bancada do braço de mesa, perto da tomada
    m.caixa((7.0, 3.3, 0.05), (14.75, 7.85, 0.03), m.M("solo"), 0.02)
    for y in (6.95, 7.55):
        g = m.Malha()
        for k in range(110):
            x = 11.7 + 0.055 * k
            g.add([(x, y - 0.06, 0.058), (x + 0.028, y - 0.06, 0.058), (x + 0.028, y + 0.06, 0.058), (x, y + 0.06, 0.058)], [(0, 1, 2, 3)])
        g.objeto("rastro", [m.M("corte")])
    bx, by = 16.4, 8.75
    m.caixa((2.2, 0.90, 0.06), (bx, by, 0.90), m.M("lenho"), 0.01)
    for sx in (-1.0, 1.0):
        for sy in (-0.37, 0.37):
            m.caixa((0.09, 0.09, 0.86), (bx + sx, by + sy, 0.45), m.M("madeira"), 0.006)
    # braço de mesa (SO-101), simplificado
    base = Vector((bx - 0.45, by, 0.93))
    j = [base + Vector(v) for v in ((0, 0, 0.05), (0.03, -0.02, 0.17), (0.15, -0.09, 0.15), (0.21, -0.12, 0.08))]
    m.caixa((0.09, 0.09, 0.05), base + Vector((0, 0, 0.025)), m.M("preto"), 0.006)
    for u, v in zip(j[:-1], j[1:]):
        m.entre(u, v, 0.016, m.M("claro"))
    for u in j[:-1]:
        m.esfera(0.026, u, m.M("preto"), sub=3)
    m.cilindro(0.065, 1.55, (19.35, 9.30, 0.77), m.M("concreto"))
    m.caixa((0.18, 0.28, 0.36), (19.35, 9.12, 1.25), m.M("claro"), 0.02)
    m.cilindro(0.026, 0.26, (19.35, 9.14, 0.70), m.M("aco"), (0, 1, 0))
    # rover na rua 1
    desl = Vector((12.0, 3.7, 0.0))
    rover((desl.x, desl.y), 90, 0.75, (desl.x + 0.15, desl.y + 0.68, 0.72), (0.15, 0.55, -0.82), (0, 0.8, 0.55), 0.02)
    camera((28.6, -20.5, 25.5), (10.45, 4.35, 0.0), 57)
    pts = dict(c00=(0, 0, 0), c10=(20, 0, 0), c11=(20, 10, 0), c01=(0, 10, 0), rover=desl + Vector((0, 0, 0.9)),
               rua1=(4.6, 3.7, 0), rua2=(4.6, 2.3, 0), rua1b=(7.6, 3.7, 0), rua2b=(7.6, 2.3, 0), ponto=(19.35, 9.2, 1.4), bancada=(bx, by, 1.0),
               alface=(5.6, 7.9, 0.2), pista=(13.2, 7.25, 0.06), agua=(18.75, 6.2, 0.05), estaca=(17.5, 1.6, z + 1.3), estaca2=(14.5, 1.6, z + 1.3))
    for k, y in enumerate(ys[::-1], 1):
        pts[f"l{k}a"], pts[f"l{k}b"] = (2.5, y, z), (17.5, y, z)
        pts[f"g{k}a"], pts[f"g{k}b"] = (2.5, y, 0), (17.5, y, 0)
    fotografar(saida, "roca", pts)


CENAS = (visao_geral, vista_lateral, vista_frontal, vista_superior, alcance_cima, alcance_cima_f, alcance_baixo, alcance_alto,
         mao_destaque, mao_frente, mao_lado, garras, gesto_muda, gesto_fita, gesto_broto, gesto_mato,
         fitacao, etapa1, etapa2, etapa3, corte_leira, roca)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    destino, nomes = os.path.abspath(args[0]), args[1:]
    os.makedirs(destino, exist_ok=True)
    for cena in CENAS:
        if not nomes or cena.__name__ in nomes:
            cena(destino)
