"""Monta no Blender o reBot Arm B601-DM a partir do modelo 3D oficial, peça por peça e com as cores de fábrica.

Modelo: Seeed Studio, github.com/Seeed-Projects/reBot-DevArm, licença CERN-OHL-W 2.0.
As peças não ficam neste repositório: baixar_rebot.py traz tudo do endereço oficial.
Peças nossas, desenhadas aqui: extensor da base e pontas de dedo.
"""

from __future__ import annotations

import math
import os

import bpy
import numpy as np
from mathutils import Matrix, Vector

import modelo_3d as m
import rebot_cinematica as rc

PASTA = os.environ.get("REBOT_MESHES", os.path.join(os.path.dirname(os.path.abspath(__file__)), "rebot_meshes"))
LANCA = 0.35            # do meio do rover ao meio da base do braço
BAIXO, ALTO = 0.50, 1.00   # altura da base do braço em relação ao chão

# peças de cada elo: (arquivo, material)
PECAS = {
    0: [("base_link_silver_trim", "prata"), ("base_link_hardware_black", "ferragem"), ("base_link_matte_black", "fosco")],
    1: [("link1_matte_black", "fosco"), ("link1_hardware_black", "ferragem"), ("link1_anodized_grey", "anodizado")],
    2: [("link2_seeed_yellow", "limao"), ("link2_matte_black", "fosco"), ("link2_hardware_black", "ferragem"), ("link2_anodized_grey", "anodizado")],
    3: [("link3_seeed_yellow", "limao"), ("link3_matte_black", "fosco"), ("link3_hardware_black", "ferragem"), ("link3_anodized_grey", "anodizado")],
    4: [("link4_seeed_yellow", "limao"), ("link4_matte_black", "fosco"), ("link4_hardware_black", "ferragem"), ("link4_anodized_grey", "anodizado")],
    5: [("link5_matte_black", "fosco"), ("link5_hardware_black", "ferragem"), ("link5_anodized_grey", "anodizado")],
    6: [("link6_matte_black", "fosco"), ("link6_hardware_black", "ferragem")],
    7: [("gripper_base_seeed_yellow", "limao"), ("gripper_base_hardware_black", "ferragem"), ("gripper_base_metal", "anodizado")],
}
DEDOS = {1: [("left_finger_carriage_grey", "carrinho"), ("left_finger_travel_stop_yellow", "limao"), ("left_finger_rack_metal", "anodizado")],
         -1: [("right_finger_carriage_grey", "carrinho"), ("right_finger_travel_stop_yellow", "limao"), ("right_finger_rack_metal", "anodizado")]}
DEDO_ORIGINAL = {1: "left_finger_finger_black", -1: "right_finger_finger_black"}


def mat(nome):
    receitas = {
        "fosco": lambda: m.material("rb_fosco", "#1B1D1D", 0.62, bump=(1400, 0.10, 0.0003)),
        "ferragem": lambda: m.material("rb_ferragem", "#0B0D0C", 0.38, metal=0.4),
        "anodizado": lambda: m.material("rb_anodizado", "#D2D6D2", 0.42, metal=0.55),
        "prata": lambda: m.material("rb_prata", "#DEE1DD", 0.34, metal=0.7),
        "limao": lambda: m.material("rb_limao", "#C3DC2B", 0.42, coat=0.15),
        "carrinho": lambda: m.material("rb_carrinho", "#565F5D", 0.40, metal=0.7),
        "extensor": lambda: m.material("rb_extensor", "#2B3642", 0.40, metal=0.25, coat=0.25),
    }
    return receitas[nome]()


def _ler_stl(caminho):
    b = open(caminho, "rb").read()
    n = int.from_bytes(b[80:84], "little")
    a = np.frombuffer(b, dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]), count=n, offset=84)["v"].reshape(-1, 3)
    chave = np.round(a * 1e5).astype(np.int64)
    _, prim, inv = np.unique(chave, axis=0, return_index=True, return_inverse=True)
    f = inv.reshape(-1, 3)
    f = f[(f[:, 0] != f[:, 1]) & (f[:, 1] != f[:, 2]) & (f[:, 0] != f[:, 2])]
    return a[prim].astype(np.float64), f


def malha(arquivo, material, escala=1.0):
    """Lê a peça uma vez só. As cópias usam a mesma malha."""
    nome = f"rebot_{arquivo}"
    if nome in bpy.data.meshes:
        return bpy.data.meshes[nome]
    cam = os.path.join(PASTA, ("colored_" + arquivo + ".stl") if not arquivo.endswith(".stl") else arquivo)
    v, f = _ler_stl(cam)
    v = v * escala
    if arquivo == "base_link_matte_black":       # tira a base de plástico, de mesa. No rover, os mesmos parafusos prendem o braço no extensor
        f = f[(v[f][:, :, 2] > 0.0141).any(1)]
    me = bpy.data.meshes.new(nome)
    me.vertices.add(len(v))
    me.vertices.foreach_set("co", v.ravel())
    me.loops.add(f.size)
    me.loops.foreach_set("vertex_index", f.ravel())
    me.polygons.add(len(f))
    me.polygons.foreach_set("loop_start", np.arange(0, f.size, 3))
    me.update(calc_edges=True)
    me.validate()
    me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(28))
    me.materials.append(material)
    return me


def por(me, T, nome):
    o = m.ligar(bpy.data.objects.new(nome, me))
    o.matrix_world = Matrix(np.asarray(T).tolist())
    return o


def base_do_braco(giro=90.0, altura=BAIXO, lanca=LANCA, centro=(0, 0), frente=None):
    """Matriz da base do braço na ponta da lança. giro: direção da lança em graus (90 = para a leira da esquerda)."""
    a = math.radians(giro)
    f = math.radians(giro if frente is None else frente)
    return rc.homog(rc.rpy(0, 0, f), (centro[0] + lanca * math.cos(a), centro[1] + lanca * math.sin(a), altura))


def cotovelo_alto(base):
    """Prefere a pose com o cotovelo para cima e longe dos limites."""
    meio, faixa = (rc.BAIXO + rc.CIMA) / 2, (rc.CIMA - rc.BAIXO) / 2

    def nota(q):
        z = rc.cadeia(q)[:, 3, 2, 3]
        return (np.abs((q - meio) / faixa) ** 10).sum(1) - 6.0 * z + 0.15 * np.abs(q[:, 5])
    return nota


def pose(ponta, direcao, abre, base, prefere="alto", seed=0):
    r = rc.resolver(ponta, direcao, abre, base, n=260, passos=80, seed=seed, tol=0.0015, tol_ang=0.02,
                    prefere=cotovelo_alto(base) if prefere == "alto" else prefere)
    if r is None:
        raise ValueError(f"o reBot não alcança {np.round(ponta, 3)} apontando para {np.round(direcao, 2)} a partir de {np.round(base[:3, 3], 2)}")
    return r[0]


def braco(q, base, abertura=0.03, dedo="nosso", camera=True, cabos=True, material=None):
    """Desenha o reBot com os ângulos q (radianos). abertura = vão entre os dedos, de 0 a 0,10 m."""
    T = np.asarray(base) @ rc.cadeia(q)[0]
    for elo, pecas in PECAS.items():
        for arq, mt in pecas:
            por(malha(arq, mat(mt)), T[elo], arq)
    garra(T[7], abertura, dedo)
    if camera:
        lente = camera_do_punho(T[7])
    if cabos:
        _cabos(T)
    P = dict(base=T[0][:3, 3], ombro=T[2][:3, 3], cotovelo=T[3][:3, 3], punho=T[4][:3, 3], punho5=T[5][:3, 3], punho6=T[6][:3, 3],
             ponta=T[7][:3, 3], d=T[7][:3, 0], abre=T[7][:3, 1], lado=T[7][:3, 2], T=T)
    P = {k: (Vector(v) if k != "T" else v) for k, v in P.items()}
    if camera:
        P["camera"] = lente
    return P


def mao_solta(W, q5=0.0, q6=0.0, abertura=0.03, dedo="nosso", camera=True, desde=5):
    """Só o punho e a garra, com a ponta dos dedos na matriz W. Para as fotos de perto."""
    C = rc.cadeia(np.array([0, -math.pi / 2, -math.pi / 2, 0, q5, q6]))[0]
    T = np.asarray(W) @ np.linalg.inv(C[7]) @ C
    for elo in range(desde, 8):
        for arq, mt in PECAS[elo]:
            por(malha(arq, mat(mt)), T[elo], arq)
    garra(T[7], abertura, dedo)
    P = dict(T=T)
    if camera:
        P["camera"] = camera_do_punho(T[7])
    return P


def referencia(ponta, direcao, abre):
    """Matriz da ponta dos dedos: x na direção em que a mão aponta e y na direção em que os dedos abrem."""
    x = np.asarray(direcao, float) / np.linalg.norm(direcao)
    y = np.asarray(abre, float) - x * (x @ np.asarray(abre, float))
    y /= np.linalg.norm(y)
    return rc.homog(np.stack([x, y, np.cross(x, y)], 1), ponta)


def _curva(pts, n=14):
    """Curva suave que passa por todos os pontos (Catmull-Rom)."""
    P = [np.asarray(q, float) for q in pts]
    P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * P[i] + (P[i + 1] - P[i - 1]) * t + (2 * P[i - 1] - 5 * P[i] + 4 * P[i + 1] - P[i + 2]) * t ** 2
                              + (3 * P[i] - P[i - 1] - 3 * P[i + 1] + P[i + 2]) * t ** 3))
    return out + [P[-2]]


def fitilho_no_braco(P, inicio, lado=1, r=0.0028):
    """O fitilho sai do rolo, passa pela argola da coluna, acompanha o braço por argolas e chega entre os dedos."""
    T = P["T"]
    pt = lambda k, q: Vector((T[k] @ np.append(q, 1))[:3])
    z, zf = (0.014, 0.003) if lado > 0 else (-0.080, -0.068)
    onde = [(2, (-0.06, -0.034)), (2, (-0.205, -0.034)), (3, (0.045, -0.092)), (3, (0.200, -0.088))]
    cam = [pt(k, (*q, z)) for k, q in onde]
    fim = [Vector(P["ponta"]) - Vector(P["d"]) * 0.150 + Vector(P["lado"]) * 0.058 * lado, Vector(P["ponta"]) - Vector(P["d"]) * 0.055 + Vector(P["lado"]) * 0.040 * lado,
           Vector(P["ponta"]) - Vector(P["d"]) * 0.0225 + Vector(P["lado"]) * 0.008 * lado, Vector(P["ponta"]) - Vector(P["d"]) * 0.0225]
    m.fio([tuple(q) for q in _curva(list(inicio) + cam + fim)], r, m.M("fitilho"), suave=False)
    for (k, q), c in zip(onde, cam):                 # argola presa no braço por uma haste curta
        nor = Vector((T[k][:3, :3] @ np.array([0, 0, 1.0])))
        cima = Vector((T[k][:3, :3] @ np.array([0, 1.0, 0])))
        m.entre(pt(k, (q[0], q[1] + 0.012, zf)), c + cima * 0.007, 0.0024, m.M("laranja"), chanfro=0)
        m.fio([tuple(c + (cima * math.cos(t) + nor * math.sin(t)) * 0.0075) for t in np.linspace(0, 2 * math.pi, 20)], 0.0021, m.M("laranja"), suave=False)


def garra(T, abertura, dedo="nosso", base=True):
    """Garra oficial (guia linear, dois carrinhos e cremalheira) com o tipo de dedo escolhido."""
    if base is None:
        for arq, mt in PECAS[7]:
            por(malha(arq, mat(mt)), T, arq)
    for s in (1, -1):
        D = np.eye(4)
        D[1, 3] = s * min(0.05, abertura / 2)
        for arq, mt in DEDOS[s]:
            por(malha(arq, mat(mt)), T @ D, arq)
        if dedo == "original":
            por(malha(DEDO_ORIGINAL[s], mat("fosco")), T @ D, "dedo")
        elif dedo == "nosso":
            dedo_nosso(T @ D, s)
        elif dedo == "macio":
            dedo_macio(T @ D, s)


def dedo_nosso(T, s):
    """Ponta de dedo do projeto: suporte rígido e ponta macia com canaleta e borda de unha.

    A base copia o encaixe do dedo original: 4 parafusos M3 de cabeça chata, que entram pela frente dela.

    No referencial da garra: x aponta para a frente (ponta em 0), y é a abertura (face de dentro em 0), z é a largura.
    """
    nome = f"dedo_nosso_{s}"
    if nome + "_a" not in bpy.data.meshes:
        def loft(secoes, seg=28, pot=0.42):
            V = []
            for x, y0, y1, w in secoes:
                for k in range(seg):
                    t = 2 * math.pi * k / seg
                    c, sn = math.cos(t), math.sin(t)
                    a = math.copysign(abs(c) ** pot, c)
                    b = math.copysign(abs(sn) ** pot, sn)
                    V.append((x, s * ((y0 + y1) / 2 + a * (y1 - y0) / 2), b * w / 2))
            n = len(secoes)
            F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k) for i in range(n - 1) for k in range(seg)]
            F += [tuple(range(seg))[::-1], tuple((n - 1) * seg + k for k in range(seg))]
            if s < 0:
                F = [f[::-1] for f in F]
            return V, F
        # (x, face de dentro, face de fora, largura)
        rig = [(-0.0600, 0.0006, 0.0106, 0.0372), (-0.0560, 0.0006, 0.0108, 0.0340), (-0.0500, 0.0014, 0.0116, 0.0262),
               (-0.0440, 0.0022, 0.0126, 0.0205), (-0.0380, 0.0030, 0.0130, 0.0170), (-0.0280, 0.0036, 0.0118, 0.0130), (-0.0200, 0.0040, 0.0100, 0.0105)]
        pe = [(-0.0648, 0.0003, 0.0313, 0.0392), (-0.0589, 0.0003, 0.0313, 0.0392)]
        mac = [(-0.0420, 0.0000, 0.0150, 0.0178), (-0.0400, 0.0000, 0.0160, 0.0186), (-0.0262, 0.0000, 0.0134, 0.0168), (-0.0252, 0.0000, 0.0132, 0.0166),
               (-0.0246, 0.0026, 0.0131, 0.0165), (-0.0206, 0.0026, 0.0124, 0.0163), (-0.0200, 0.0000, 0.0122, 0.0162), (-0.0190, 0.0000, 0.0118, 0.0161),
               (-0.0100, 0.0000, 0.0082, 0.0155), (-0.0040, 0.0000, 0.0048, 0.0138), (-0.0010, 0.0000, 0.0026, 0.0112), (0.0, 0.0002, 0.0018, 0.0090)]
        for suf, sec, mt in (("_a", rig, mat("fosco")), ("_b", mac, m.M("mole"))):
            g = m.Malha()
            g.add(*loft(sec))
            if suf == "_a":
                g.add(*loft(pe, pot=0.16))
                for z in (-0.0165, 0.0165):          # nervuras que ligam a base ao pescoço, como no original
                    q = [(x, s * y, z + d) for d in (-0.0020, 0.0020) for x, y in ((-0.0592, 0.0080), (-0.0592, 0.0300), (-0.0565, 0.0300), (-0.0475, 0.0080))]
                    f = [(0, 1, 2, 3), (7, 6, 5, 4)] + [(k, 4 + k, 4 + (k + 1) % 4, (k + 1) % 4) for k in range(4)]
                    g.add(q, f if s < 0 else [w[::-1] for w in f])
            me = g.malha(nome + suf, [mt])
            me.set_sharp_from_angle(angle=math.radians(50))
    por(bpy.data.meshes[nome + "_a"], T, "dedo_suporte")
    por(bpy.data.meshes[nome + "_b"], T, "dedo_ponta")
    R = Matrix(np.asarray(T).tolist())
    ez = R.to_3x3() @ Vector((0, 0, 1))
    ex = R.to_3x3() @ Vector((1, 0, 0))
    for y in (0.0148, 0.0248):
        for z in (-0.0075, 0.0075):
            c = R @ Vector((-0.0587, s * y, z))
            m.cilindro(0.0030, 0.0008, c, m.M("aco"), ex, 0.0002, 20)
            m.cilindro(0.0012, 0.0004, c + ex * 0.0005, m.M("preto"), ex, 0, 6)
    return ez


def dedo_macio(T, s):
    """Dedo macio oficial (Soft Gripper), convertido do STEP. Entra no lugar do dedo original, com parafusos."""
    S = np.array([[0, 1, 0, -0.050], [-s, 0, 0, s * 0.0154], [0, 0, s, 0], [0, 0, 0, 1.0]])           # suporte -> garra
    F = np.array([[1, 0, 0, -0.0941], [0, -1, 0, 0.1412], [0, 0, -1, 0], [0, 0, 0, 1.0]])             # dedo -> suporte
    por(malha("macio_suporte.stl", mat("fosco"), 0.001), np.asarray(T) @ S, "macio_suporte")
    por(malha("macio_dedo.stl", m.material("rb_tpu", "#343B42", 0.62), 0.001), np.asarray(T) @ S @ F, "macio_dedo")


def camera_do_punho(T):
    """Câmera simples (32 x 32 mm) no suporte oficial do punho, nas posições do uvc32.urdf."""
    S = np.asarray(T) @ rc.homog(rc.rpy(1.5827, 0.0024, 1.5515), (-0.0941 + AJUSTE_CAMERA, -0.00025, 0.02997))
    C = S @ rc.homog(rc.rpy(-0.60145585568, 0, math.pi), (0, 0.07507025725, -0.0274030491))
    por(malha("UVC32_mount.stl", mat("fosco"), 0.001), S, "suporte_camera")
    for arq, mt in (("board.stl", m.material("rb_placa", "#1E4A32", 0.5)), ("lens.stl", m.M("preto")), ("glass.stl", m.M("vidro"))):
        por(malha(arq, mt, 0.001), C, arq)
    return Vector((C @ np.array([0, 0, 0.012, 1]))[:3])


AJUSTE_CAMERA = 0.0      # o modelo da câmera foi feito para a garra do B601-RS


def _cabos(T):
    """Chicote de fios por fora, como na foto do fabricante."""
    pt = lambda k, p: Vector((np.asarray(T[k]) @ np.append(p, 1))[:3])
    m.fio([pt(4, (0.092, -0.066, -0.036)), pt(4, (0.112, -0.076, -0.052)), pt(5, (-0.030, -0.030, 0.052)), pt(5, (-0.034, -0.020, 0.030)),
           pt(6, (-0.034, 0.0, -0.014)), pt(6, (-0.039, 0.0, 0.010))], 0.0026, m.M("preto"))


def extensor(giro=90.0, altura=BAIXO, lanca=LANCA, centro=(0, 0), chapa_z=0.482, topo=1.15, camera=True, olhal=True):
    """Coluna presa no chassi, com lança que gira em volta dela, muda de altura e trava com pino.

    Abaixo de 70 cm a lança só trabalha de lado: de frente ou de trás ela bate nos módulos.
    """
    if altura < 0.70 and round(giro) % 180 != 90:
        raise ValueError("abaixo de 70 cm o extensor só trabalha de lado")
    cx, cy = centro
    a = math.radians(giro)
    er, et = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
    c, ez = Vector((cx, cy, 0)), Vector((0, 0, 1))
    metal, cor = mat("extensor"), m.M("laranja")
    # coluna de 2 polegadas: o pé fica na travessa do chassi e a chapa de cima segura de novo
    m.cilindro(0.060, 0.008, c + ez * 0.399, metal, chanfro=0.0015)
    m.cilindro(0.066, 0.006, c + ez * (chapa_z + 0.003), metal, chanfro=0.0015)
    for k in range(6):
        b = 2 * math.pi * k / 6 + 0.3
        m.cilindro(0.0055, 0.004, c + Vector((0.054 * math.cos(b), 0.054 * math.sin(b), chapa_z + 0.0075)), m.M("aco"), chanfro=0.0008, seg=6)
    m.cilindro(0.0254, topo - 0.395, c + ez * ((topo + 0.395) / 2), m.M("aluminio"), chanfro=0.002)
    m.cilindro(0.0355, 0.0105, c + ez * (chapa_z + 0.0113), metal, chanfro=0.002)          # batente de baixo
    # furos a cada 5 cm. Nos de baixo o pino só entra no comprimento do rover, então a lança só trava de lado
    for k in range(11):
        z = 0.594 + 0.05 * k
        if altura - 0.010 < z < altura + 0.130:
            continue
        for d in ((1, 0), (0, 1)) if z > 0.79 else ((1, 0),):
            e = Vector((*d, 0))
            for s in (-1, 1):
                m.cilindro(0.0050, 0.0012, c + ez * z + e * s * 0.0254, m.M("preto"), e, 0, 16)
    # luva que corre na coluna só com o pino solto, com alça para segurar
    zp = altura + 0.094
    m.cilindro(0.0335, 0.125, c + ez * (altura + 0.0615), metal, chanfro=0.003)
    for z in (altura + 0.006, altura + 0.118):
        m.cilindro(0.0346, 0.006, c + ez * z, cor, chanfro=0.001)
    m.fio([tuple(c - er * x + ez * (altura + z)) for x, z in ((0.030, 0.022), (0.066, 0.024), (0.078, 0.036), (0.078, 0.090), (0.066, 0.102), (0.030, 0.104))], 0.0052, m.M("borracha"))
    # pino de trava com argola e, por baixo da luva, o pino de segurança contra queda
    m.cilindro(0.0050, 0.098, c + ez * zp, m.M("aco"), et, 0.001, 20)
    for s in (-1, 1):
        m.cilindro(0.0085, 0.005, c + ez * zp + et * s * 0.0350, m.M("aco"), et, 0.001, 24)
    pts = [c + ez * (zp - 0.016 + 0.016 * math.cos(t)) - et * 0.050 + er * 0.016 * math.sin(t) for t in np.linspace(0, 2 * math.pi, 24)]
    m.fio([tuple(q) for q in pts], 0.0021, cor)
    if altura > 0.60:
        zs = altura - 0.0065
        m.cilindro(0.0050, 0.078, c + ez * zs, m.M("aco"), et, 0.001, 20)
        pts = [c + ez * (zs - 0.012 + 0.012 * math.cos(t)) - et * 0.040 + er * 0.012 * math.sin(t) for t in np.linspace(0, 2 * math.pi, 24)]
        m.fio([tuple(q) for q in pts], 0.0018, cor)
    # lança de tubo quadrado, soldada em cima da chapa que recebe o braço. Nada fica abaixo da chapa
    m.caixa((lanca - 0.085, 0.050, 0.050), c + er * ((lanca - 0.025) / 2) + ez * (altura + 0.039), metal, 0.004, eixo_x=er)
    m.caixa((0.210, 0.120, 0.00635), c + er * (lanca - 0.045) + ez * (altura + 0.010825), metal, 0.002, eixo_x=er)
    m.cilindro(0.0295, 0.012, c + ez * (topo + 0.004), m.M("preto"), chanfro=0.003)
    P = dict(pino=c + ez * zp - et * 0.050, coluna=c + ez * (topo - 0.10), luva=c + ez * (altura + 0.055), lanca=c + er * (lanca * 0.45) + ez * (altura + 0.064),
             chapa=c + er * lanca + ez * altura, topo=c + ez * topo)
    if olhal:                                    # argola que guia o fitilho do rolo para a mão
        m.cilindro(0.0035, 0.050, c + ez * (topo - 0.012) - er * 0.045, m.M("aco"), er, 0.0005, 16)
        co = c + ez * (topo - 0.012) - er * 0.084
        m.fio([tuple(co + ez * 0.015 * math.cos(t) + et * 0.015 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 28)], 0.0030, m.M("aco"))
        P["olhal"] = co
    if camera:                                   # câmera que vê a leira inteira
        m.caixa((0.030, 0.100, 0.030), c + ez * (topo + 0.027) + er * 0.006, m.M("ardosia"), 0.008, eixo_x=er)
        for t in (-0.033, 0.0, 0.033):
            m.cilindro(0.0088 if t else 0.0065, 0.005, c + ez * (topo + 0.027) + er * 0.022 + et * t, m.M("vidro"), er, 0.001)
        P["camera_alta"] = c + ez * (topo + 0.027) + er * 0.022
    return P
