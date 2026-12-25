"""Modelo 3D da base do Agricultover, das plantas e da roça, feito em Blender por código. O braço está em rebot.py.

Medidas em metros. X = ao longo da rua, Y = de lado, Z = para cima.
São as metas do PRD.md. O formato da base é livre: este é só um exemplo para visualizar.
"""

from __future__ import annotations

import math
import random

import bmesh
import bpy
import numpy as np
from mathutils import Vector

# ------------------------------------------------------------------ medidas do projeto (PRD)
RODA_R, RODA_L = 0.20, 0.12
BITOLA = 0.60           # de centro a centro das rodas
ENTRE_EIXOS = 0.70
LEIRA_Y = 0.70          # do meio da rua ao meio da leira (leiras a 1,40 m)
LEIRA_H, LEIRA_TOPO, LEIRA_BASE = 0.20, 0.26, 0.60

COR = dict(claro="#E9E6DC", verde="#2F6B3C", laranja="#EE5A0A", ardosia="#27303B", grafite="#3B4754",
           aluminio="#B9BEC4", preto="#121417", borracha="#17181A", folha="#2C6A1E", folha2="#56932C",
           caule="#6E9A48", madeira="#8A6A48", solo="#6A4331", solo2="#866049", solo3="#4E3225",
           tomate="#C8281C", verdet="#7FA83A", amarelo="#F2C230", torrao="#2E211A", raiz="#DDD2B8")


def linear(hexa):
    h = hexa.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ------------------------------------------------------------------ materiais

def _principled(m):
    return next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")


def material(nome, cor, rug=0.5, metal=0.0, coat=0.0, bump=None, var=None, sss=0.0, transl=0.0, emis=0.0, alfa=1.0):
    """bump=(escala, força, distância) e var=(cor2, escala, mistura) usam ruído em coordenadas do objeto."""
    if nome in bpy.data.materials:
        return bpy.data.materials[nome]
    m = bpy.data.materials.new(nome)
    m.use_nodes = True
    nt, p = m.node_tree, _principled(m)
    ent = p.inputs
    ent["Base Color"].default_value = linear(cor)
    ent["Roughness"].default_value = rug
    ent["Metallic"].default_value = metal
    ent["Coat Weight"].default_value = coat
    ent["Coat Roughness"].default_value = 0.12
    ent["Subsurface Weight"].default_value = sss
    if sss:
        ent["Subsurface Radius"].default_value = (0.02, 0.008, 0.004)
    if emis:
        ent["Emission Color"].default_value = linear(cor)
        ent["Emission Strength"].default_value = emis
    ent["Alpha"].default_value = alfa
    if bump or var:
        tc = nt.nodes.new("ShaderNodeTexCoord")
    if var:
        cor2, esc, forca = var
        r = nt.nodes.new("ShaderNodeTexNoise")
        r.inputs["Scale"].default_value = esc
        r.inputs["Detail"].default_value = 6
        rampa = nt.nodes.new("ShaderNodeValToRGB")
        rampa.color_ramp.elements[0].position = 0.5 - 0.5 * forca * 0.5
        rampa.color_ramp.elements[1].position = 0.5 + 0.5 * forca * 0.5
        rampa.color_ramp.elements[0].color = linear(cor)
        rampa.color_ramp.elements[1].color = linear(cor2)
        nt.links.new(tc.outputs["Object"], r.inputs["Vector"])
        nt.links.new(r.outputs[0], rampa.inputs[0])
        nt.links.new(rampa.outputs[0], ent["Base Color"])
    if bump:
        esc, forca, dist = bump
        r = nt.nodes.new("ShaderNodeTexNoise")
        r.inputs["Scale"].default_value = esc
        r.inputs["Detail"].default_value = 5
        b = nt.nodes.new("ShaderNodeBump")
        b.inputs["Strength"].default_value = forca
        b.inputs["Distance"].default_value = dist
        nt.links.new(tc.outputs["Object"], r.inputs["Vector"])
        nt.links.new(r.outputs[0], b.inputs["Height"])
        nt.links.new(b.outputs[0], ent["Normal"])
    if transl:
        t = nt.nodes.new("ShaderNodeBsdfTranslucent")
        t.inputs[0].default_value = linear("#8DBB45")
        mx = nt.nodes.new("ShaderNodeMixShader")
        mx.inputs[0].default_value = transl
        out = next(n for n in nt.nodes if n.type == "OUTPUT_MATERIAL")
        nt.links.new(p.outputs[0], mx.inputs[1])
        nt.links.new(t.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], out.inputs[0])
    return m


def M(nome):
    """Materiais do projeto, criados na primeira vez em que são usados."""
    c = COR
    receitas = {
        "claro": lambda: material("claro", c["claro"], 0.38, coat=0.35),
        "verde": lambda: material("verde", c["verde"], 0.38, coat=0.4),
        "laranja": lambda: material("laranja", c["laranja"], 0.42, coat=0.2),
        "mole": lambda: material("mole", c["laranja"], 0.62, sss=0.12, bump=(900, 0.15, 0.0004)),
        "ardosia": lambda: material("ardosia", c["ardosia"], 0.42, metal=0.25, coat=0.2),
        "grafite": lambda: material("grafite", c["grafite"], 0.45, metal=0.35),
        "aluminio": lambda: material("aluminio", c["aluminio"], 0.30, metal=1.0),
        "aco": lambda: material("aco", "#8E959C", 0.36, metal=0.9),
        "preto": lambda: material("preto", c["preto"], 0.5),
        "borracha": lambda: material("borracha", c["borracha"], 0.82, bump=(260, 0.25, 0.001)),
        "sanfona": lambda: material("sanfona", "#1B1D20", 0.72),
        "vidro": lambda: material("vidro", "#05070A", 0.05, coat=1.0),
        "vermelho": lambda: material("vermelho", "#C81E1E", 0.35, coat=0.5),
        "amarelo": lambda: material("amarelo", c["amarelo"], 0.4, coat=0.3),
        "luz": lambda: material("luz", "#FFF3D6", 0.3, emis=2.5),
        "fitilho": lambda: material("fitilho", "#0F74DB", 0.35, coat=0.3, emis=0.10),
        "mangueira": lambda: material("mangueira", "#0E0F11", 0.45),
        "folha": lambda: material("folha", c["folha"], 0.5, var=(c["folha2"], 9, 0.9), transl=0.28,
                                  bump=(120, 0.25, 0.002)),
        "folhamuda": lambda: material("folhamuda", "#4E9235", 0.45, var=("#79B548", 30, 0.8), transl=0.30),
        "broto": lambda: material("broto", "#A6CF4E", 0.45, transl=0.35),
        "caule": lambda: material("caule", c["caule"], 0.55, var=("#86AE58", 40, 0.8), bump=(300, 0.2, 0.001)),
        "tomate": lambda: material("tomate", c["tomate"], 0.22, coat=0.6, sss=0.1),
        "tomateverde": lambda: material("tomateverde", c["verdet"], 0.28, coat=0.5, sss=0.1),
        "tomatelaranja": lambda: material("tomatelaranja", "#E0661F", 0.25, coat=0.5, sss=0.1),
        "flor": lambda: material("flor", "#F5C518", 0.5, transl=0.2),
        "madeira": lambda: material("madeira", c["madeira"], 0.85, var=("#5C452F", 14, 0.7), bump=(38, 0.9, 0.006)),
        "lenho": lambda: material("lenho", "#C9A477", 0.8, var=("#A8814F", 60, 0.8)),
        "solo": lambda: material("solo", c["solo"], 0.95, var=(c["solo2"], 7, 0.9), bump=(55, 0.7, 0.012)),
        "torrao_solo": lambda: material("torrao_solo", c["solo2"], 0.95, var=(c["solo3"], 30, 0.9), bump=(90, 0.6, 0.004)),
        "corte": lambda: material("corte", "#573728", 0.95, var=("#745040", 5, 0.8), bump=(30, 0.8, 0.012)),
        "torrao": lambda: material("torrao", c["torrao"], 0.95, var=("#4A382B", 90, 0.9), bump=(260, 0.9, 0.002)),
        "raiz": lambda: material("raiz", c["raiz"], 0.7),
        "mato": lambda: material("mato", "#5C8A2A", 0.55, var=("#86AC3C", 20, 0.8), transl=0.25),
        "grama": lambda: material("grama", "#6F8F3F", 0.8, var=("#8FA650", 4, 0.9), bump=(180, 0.8, 0.01)),
        "concreto": lambda: material("concreto", "#B9B6AE", 0.85, var=("#A29F97", 8, 0.8), bump=(120, 0.3, 0.003)),
        "bandeja": lambda: material("bandeja", "#1D2024", 0.55),
        "etiqueta": lambda: material("etiqueta", c["verde"], 0.5),
        "fantasma": lambda: material("fantasma", "#7C93AD", 0.5),
    }
    return receitas[nome]()


# ------------------------------------------------------------------ geometria básica

def ligar(o, pai=None):
    bpy.context.scene.collection.objects.link(o)
    if pai is not None:
        o.parent = pai
    return o


def _finaliza(bm, nome, mats, angulo=35, pesos=False):
    me = bpy.data.meshes.new(nome)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    me.set_sharp_from_angle(angle=math.radians(angulo))
    for m in mats if isinstance(mats, (list, tuple)) else [mats]:
        me.materials.append(m)
    o = bpy.data.objects.new(nome, me)
    if pesos:
        w = o.modifiers.new("pesos", "WEIGHTED_NORMAL")
        w.keep_sharp = True
    return ligar(o)


def orientar(o, centro, eixo_z=(0, 0, 1), eixo_x=None):
    """Coloca o objeto com o Z local em eixo_z e, se der, o X local perto de eixo_x."""
    z = Vector(eixo_z).normalized()
    x = Vector(eixo_x) if eixo_x is not None else (Vector((1, 0, 0)) if abs(z.x) < 0.9 else Vector((0, 1, 0)))
    x = (x - z * x.dot(z)).normalized()
    y = z.cross(x)
    from mathutils import Matrix
    o.matrix_world = Matrix(((x.x, y.x, z.x, centro[0]), (x.y, y.y, z.y, centro[1]), (x.z, y.z, z.z, centro[2]),
                             (0, 0, 0, 1)))
    return o


def caixa(tam, centro, mat, chanfro=0.004, eixo_z=(0, 0, 1), eixo_x=(1, 0, 0), nome="caixa"):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=tam, verts=bm.verts)
    if chanfro:
        ch = min(chanfro, 0.49 * min(tam))
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=ch, segments=3, profile=0.5, affect="EDGES")
    return orientar(_finaliza(bm, nome, mat, 50, pesos=True), centro, eixo_z, eixo_x)


def cilindro(r, h, centro, mat, eixo=(0, 0, 1), chanfro=0.003, seg=56, r2=None, nome="cilindro"):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    if chanfro:
        bordas = [e for e in bm.edges if len(e.link_faces) == 2 and any(len(f.verts) > 4 for f in e.link_faces)]
        bmesh.ops.bevel(bm, geom=bordas, offset=min(chanfro, 0.45 * h, 0.45 * r), segments=2, profile=0.5, affect="EDGES")
    return orientar(_finaliza(bm, nome, mat, 40, pesos=True), centro, eixo)


def entre(p, q, r, mat, **kw):
    p, q = Vector(p), Vector(q)
    return cilindro(r, (q - p).length, (p + q) / 2, mat, eixo=(q - p), **kw)


def esfera(r, centro, mat, escala=(1, 1, 1), sub=4):
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=r)
    bmesh.ops.scale(bm, vec=escala, verts=bm.verts)
    o = _finaliza(bm, "esfera", mat, 180)
    o.location = centro
    return o


def revolucao(perfil, mat, centro=(0, 0, 0), eixo=(0, 0, 1), seg=64, angulo=35, nome="revolucao"):
    """Gira um perfil [(raio, z), ...] em volta do Z local."""
    bm = bmesh.new()
    aneis = []
    for r, z in perfil:
        if r < 1e-6:
            aneis.append([bm.verts.new((0, 0, z))])
        else:
            aneis.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z))
                          for k in range(seg)])
    for a, b in zip(aneis[:-1], aneis[1:]):
        for k in range(seg):
            j = (k + 1) % seg
            if len(a) == 1 and len(b) == 1:
                continue
            if len(a) == 1:
                bm.faces.new((a[0], b[k], b[j]))
            elif len(b) == 1:
                bm.faces.new((a[k], b[0], a[j]))
            else:
                bm.faces.new((a[k], b[k], b[j], a[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return orientar(_finaliza(bm, nome, mat, angulo), centro, eixo)


def chapa(poligono, esp, mat, centro=(0, 0, 0), eixo_z=(0, 0, 1), eixo_x=(1, 0, 0), chanfro=0.002):
    """Chapa recortada: polígono 2D no plano local XY, com espessura em Z."""
    bm = bmesh.new()
    base = [bm.verts.new((x, y, -esp / 2)) for x, y in poligono]
    f = bm.faces.new(base)
    r = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, vec=(0, 0, esp), verts=[v for v in r["geom"] if isinstance(v, bmesh.types.BMVert)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    if chanfro:
        bmesh.ops.bevel(bm, geom=bm.edges[:], offset=chanfro, segments=2, profile=0.5, affect="EDGES")
    return orientar(_finaliza(bm, "chapa", mat, 40, pesos=True), centro, eixo_z, eixo_x)


def fio(pontos, r, mat, suave=True, res=10, nome="fio"):
    cu = bpy.data.curves.new(nome, "CURVE")
    cu.dimensions = "3D"
    cu.bevel_depth = r
    cu.bevel_resolution = 4
    cu.resolution_u = res
    sp = cu.splines.new("NURBS" if suave else "POLY")
    sp.points.add(len(pontos) - 1)
    for p, c in zip(sp.points, pontos):
        p.co = (*c, 1)
    if suave:
        sp.use_endpoint_u = True
        sp.order_u = min(4, len(pontos))
    cu.materials.append(mat)
    return ligar(bpy.data.objects.new(nome, cu))


def texto(t, tam, centro, mat, eixo_z, eixo_x, esp=0.0008, fonte="C:/Windows/Fonts/bahnschrift.ttf"):
    cu = bpy.data.curves.new("texto", "FONT")
    cu.body = t
    cu.size = tam
    cu.extrude = esp
    cu.align_x = "CENTER"
    cu.align_y = "CENTER"
    try:
        cu.font = bpy.data.fonts.load(fonte, check_existing=True)
    except RuntimeError:
        pass
    cu.materials.append(mat)
    return orientar(ligar(bpy.data.objects.new("texto", cu)), centro, eixo_z, eixo_x)


class Malha:
    """Junta muitas formas orgânicas em uma malha só, para a cena ficar leve."""

    def __init__(self):
        self.v, self.f, self.m, self.n = [], [], [], 0

    def add(self, verts, faces, mi=0, rot=None, desl=None):
        v = np.asarray(verts, float)
        if rot is not None:
            v = v @ np.asarray(rot, float).T
        if desl is not None:
            v = v + np.asarray(desl, float)
        self.v.append(v)
        self.f += [tuple(i + self.n for i in f) for f in faces]
        self.m += [mi] * len(faces)
        self.n += len(v)

    def malha(self, nome, mats):
        me = bpy.data.meshes.new(nome)
        me.from_pydata(np.vstack(self.v).tolist(), [], self.f)
        for m in mats:
            me.materials.append(m)
        me.polygons.foreach_set("material_index", self.m)
        me.shade_smooth()
        me.update()
        return me

    def objeto(self, nome, mats):
        return ligar(bpy.data.objects.new(nome, self.malha(nome, mats)))


def norm(v):
    v = np.asarray(v, float)
    return v / (np.linalg.norm(v) + 1e-12)


def tubo(pts, rs, seg=8):
    P = np.asarray(pts, float)
    n = len(P)
    rs = np.broadcast_to(np.asarray(rs, float), (n,))
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1)[:, None] + 1e-12
    a = np.array([0, 0, 1.0]) if abs(T[0][2]) < 0.9 else np.array([1.0, 0, 0])
    u = norm(np.cross(T[0], a))
    ang = np.linspace(0, 2 * np.pi, seg, endpoint=False)
    V = []
    for i in range(n):
        u = norm(u - T[i] * np.dot(u, T[i]))
        w = np.cross(T[i], u)
        V.append(P[i] + rs[i] * (np.cos(ang)[:, None] * u + np.sin(ang)[:, None] * w))
    F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k)
         for i in range(n - 1) for k in range(seg)]
    F += [tuple(range(seg))[::-1], tuple((n - 1) * seg + k for k in range(seg))]
    return np.vstack(V), F


def ruido(x, y, freq, seed):
    """Ruído suave 2D em numpy (interpolação de uma grade aleatória)."""
    g = np.random.default_rng(seed).random((64, 64))
    u, v = x * freq, y * freq
    i, j = np.floor(u).astype(int), np.floor(v).astype(int)
    fu, fv = u - i, v - j
    fu, fv = fu * fu * (3 - 2 * fu), fv * fv * (3 - 2 * fv)
    a, b = g[i % 64, j % 64], g[(i + 1) % 64, j % 64]
    c, d = g[i % 64, (j + 1) % 64], g[(i + 1) % 64, (j + 1) % 64]
    return (a * (1 - fu) + b * fu) * (1 - fv) + (c * (1 - fu) + d * fu) * fv - 0.5


# ------------------------------------------------------------------ rover

def roda(centro, lado, mat_cubo="laranja"):
    c = Vector(centro)
    ex = (0, lado, 0)
    L = RODA_L / 2
    pneu = [(0.112, -L * 0.82), (0.135, -L * 0.98), (0.160, -L), (0.176, -L * 0.90), (0.184, -L * 0.62),
            (0.186, 0), (0.184, L * 0.62), (0.176, L * 0.90), (0.160, L), (0.135, L * 0.98), (0.112, L * 0.82)]
    revolucao(pneu, M("borracha"), c, ex, 72, 60)
    # garras do pneu, em V
    g = Malha()
    n = 15
    for k in range(n):
        for s in (-1, 1):
            a = 2 * math.pi * (k + (0.25 if s > 0 else -0.25)) / n
            er = np.array([math.cos(a), math.sin(a), 0])
            et = np.array([-math.sin(a), math.cos(a), 0])
            ez = np.array([0, 0, 1.0])
            comp, larg, alt = 0.060, 0.015, 0.018
            d = norm(ez * s * 0.82 + et * 0.57)
            w = np.cross(er, d)
            centro_g = er * 0.190 + ez * s * 0.030
            cant = []
            for h, afina in ((-1, 1.0), (1, 0.72)):
                for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    raio_queda = -0.010 if (i * 1 > 0 and h > 0) else 0.0
                    cant.append(centro_g + d * i * comp / 2 + w * j * larg / 2 * afina + er * (h * alt / 2 + raio_queda))
            g.add(cant, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)])
    o = g.objeto("garras", [M("borracha")])
    for p in o.data.polygons:
        p.use_smooth = False
    orientar(o, c, ex)
    aro = [(0.030, 0.012), (0.055, 0.010), (0.078, 0.020), (0.096, 0.040), (0.112, 0.046), (0.116, 0.052),
           (0.112, 0.052), (0.104, 0.046), (0.104, -0.046), (0.112, -0.052)]
    revolucao(aro, M("claro"), c, ex, 72, 30)
    cilindro(0.030, 0.050, c + Vector(ex) * 0.012, M(mat_cubo), ex, 0.004)
    for k in range(5):
        a = 2 * math.pi * k / 5
        p = c + Vector((math.cos(a) * 0.050, 0, math.sin(a) * 0.050)) + Vector(ex) * 0.014
        cilindro(0.0065, 0.010, p, M("aco"), ex, 0.001, seg=6)
    for k in range(5):
        a = 2 * math.pi * (k + 0.5) / 5
        p = c + Vector((math.cos(a) * 0.076, 0, math.sin(a) * 0.076)) + Vector(ex) * 0.0205
        cilindro(0.011, 0.003, p, M("preto"), ex, 0.0005)


def base(modulos=("bandeja", "rolo"), lado_rolo=1):
    """Base ilustrativa: chassi de tubo, bateria embaixo e chapa furada em cima. Os módulos entram e saem."""
    ex2, yb = ENTRE_EIXOS / 2, BITOLA / 2
    # longarinas e travessas de metalon 40 x 40. A travessa do meio segura o pé da coluna do extensor
    for s in (-1, 1):
        caixa((0.92, 0.04, 0.04), (0, s * 0.145, 0.375), M("ardosia"), 0.004)
    for x in (-0.44, -0.16, 0.0, 0.16, 0.44):
        caixa((0.04, 0.25, 0.04), (x, 0, 0.375), M("ardosia"), 0.004)
    # montantes, que ligam o chassi à chapa de cima
    for x in (-0.44, 0.0, 0.44):
        for s in (-1, 1):
            caixa((0.04, 0.04, 0.079), (x, s * 0.145, 0.4345), M("ardosia"), 0.003)
    # um módulo de tração de cada lado: dois tubos que correm no chassi, duas rodas, um motor e uma corrente.
    # os tubos dos dois lados passam um ao lado do outro, para o encaixe ser comprido em qualquer largura
    for s in (-1, 1):
        for x in (-ex2, ex2):
            xt = x + s * 0.028
            caixa((0.052, 0.270, 0.052), (xt, 0, 0.329), M("grafite"), 0.004)
            caixa((0.040, 0.330, 0.040), (xt, s * 0.050, 0.329), M("aluminio"), 0.003)
            for k in range(3):
                cilindro(0.0045, 0.0425, (xt, s * (0.158 + 0.016 * k), 0.329), M("preto"), (1, 0, 0), 0, 16)
            cilindro(0.006, 0.075, (xt, s * 0.122, 0.329), M("aco"), (1, 0, 0), 0.001, 20)
            esfera(0.009, (xt + 0.040, s * 0.122, 0.329), M("laranja"), sub=3)
            # perna até o cubo
            chapa([(-0.060, 0.030), (0.060, 0.030), (0.036, -0.110), (0.022, -0.150), (-0.022, -0.150), (-0.036, -0.110)],
                  0.010, M("claro"), (x, s * 0.2115, 0.329), (0, s, 0), (1, 0, 0))
            roda((x, s * yb, RODA_R), s)
        # motor com redução e tampa da corrente que move as duas rodas do lado. Direita na frente, esquerda atrás
        mx = -s * 0.215
        caixa((0.090, 0.050, 0.090), (mx, s * 0.180, 0.262), M("grafite"), 0.008)
        entre((mx - s * 0.02, s * 0.135, 0.262), (mx - s * 0.20, s * 0.135, 0.262), 0.037, M("preto"))
        tampa = [(-0.400, 0.150), (0.400, 0.150), (0.425, 0.172), (0.425, 0.226), (0.400, 0.248), (0.275, 0.252), (0.245, 0.300),
                 (0.185, 0.300), (0.155, 0.252), (-0.400, 0.248), (-0.425, 0.226), (-0.425, 0.172)]
        pol = [(x, z - 0.200) for x, z in tampa]          # no referencial da tampa, x aponta para a frente do lado direito e para trás do esquerdo
        chapa(pol, 0.020, M("ardosia"), (0, s * 0.2285, 0.200), (0, s, 0), (-s, 0, 0), 0.004)
        for x in (-0.12, 0.0, 0.12):
            cilindro(0.005, 0.003, (x, s * 0.2392, 0.200), M("aco"), (0, s, 0), 0.0008, 6)
    # bateria no ponto mais baixo
    caixa((0.30, 0.215, 0.165), (0, 0, 0.262), M("verde"), 0.012)
    for x in (-0.095, 0.095):
        caixa((0.018, 0.225, 0.172), (x, 0, 0.262), M("ardosia"), 0.003)
    for s in (-1, 1):
        texto("24 V  50 Ah", 0.032, (0, s * 0.1085, 0.298), M("claro"), (0, s, 0), (-s, 0, 0))
    # painéis laterais com o nome
    perfil = [(-0.415, -0.030), (-0.375, -0.055), (0.375, -0.055), (0.415, -0.030), (0.415, 0.030), (0.385, 0.052),
              (-0.385, 0.052), (-0.415, 0.030)]
    for s in (-1, 1):
        pol = [(x, y) if s < 0 else (-x, y) for x, y in perfil]
        chapa(pol if s < 0 else pol[::-1], 0.012, M("claro"), (0, s * 0.182, 0.420), (0, s, 0), (-s, 0, 0), 0.003)
        texto("AGRICULTOVER", 0.058, (0, s * 0.1888, 0.420), M("verde"), (0, s, 0), (-s, 0, 0))
        caixa((0.76, 0.003, 0.006), (0, s * 0.1885, 0.380), M("laranja"), 0.001)
    # frente e traseira
    for s in (-1, 1):
        chapa([(-0.167, -0.055), (0.167, -0.055), (0.182, -0.030), (0.182, 0.030), (0.167, 0.052), (-0.167, 0.052),
               (-0.182, 0.030), (-0.182, -0.030)], 0.012, M("claro"), (s * 0.468, 0, 0.420), (s, 0, 0), (0, 1, 0), 0.003)
        caixa((0.030, 0.37, 0.045), (s * 0.492, 0, 0.345), M("borracha"), 0.012)
        for t in (-1, 1):
            cilindro(0.022, 0.012, (s * 0.476, t * 0.140, 0.425), M("ardosia"), (s, 0, 0))
            cilindro(0.016, 0.004, (s * 0.483, t * 0.140, 0.425), M("luz"), (s, 0, 0), 0.001)
    # câmera de navegação na frente
    caixa((0.030, 0.110, 0.032), (0.488, 0, 0.425), M("ardosia"), 0.008)
    for t in (-0.036, 0, 0.036):
        cilindro(0.0095 if t else 0.007, 0.006, (0.504, t, 0.425), M("vidro"), (1, 0, 0), 0.001)
    # chapa de cima com furos em grade
    caixa((0.94, 0.43, 0.008), (0, 0, 0.478), M("aluminio"), 0.0015)
    furos = Malha()
    for i in range(18):
        for j in range(8):
            x, y = -0.425 + 0.05 * i, -0.175 + 0.05 * j
            a = np.linspace(0, 2 * np.pi, 14, endpoint=False)
            v = np.stack([x + 0.006 * np.cos(a), y + 0.006 * np.sin(a), np.full_like(a, 0.4823)], 1)
            furos.add(v, [tuple(range(14))])
    furos.objeto("furos", [M("preto")])
    # caixa da eletrônica, botão de parada e luz de aviso
    caixa((0.150, 0.250, 0.085), (-0.375, 0, 0.525), M("ardosia"), 0.010)
    for k in range(7):
        caixa((0.085, 0.004, 0.012), (-0.375, -0.090 + 0.030 * k, 0.572), M("grafite"), 0.001)
    caixa((0.062, 0.062, 0.030), (-0.375, -0.155, 0.500), M("amarelo"), 0.006)
    cilindro(0.012, 0.020, (-0.375, -0.155, 0.522), M("preto"))
    revolucao([(0, 0.016), (0.016, 0.015), (0.023, 0.009), (0.024, 0.003), (0.020, 0), (0, 0)], M("vermelho"),
              (-0.375, -0.155, 0.532))
    entre((-0.430, 0.155, 0.482), (-0.430, 0.155, 0.640), 0.006, M("aco"))
    revolucao([(0, 0.045), (0.012, 0.043), (0.019, 0.032), (0.020, 0), (0, 0)], M("laranja"), (-0.430, 0.155, 0.640))
    if "bandeja" in modulos:
        bandeja((0.315, 0, 0.482))
    if "rolo" in modulos:
        rolo((-0.215, lado_rolo * 0.115, 0.560))


def bandeja(centro, nx=5, ny=8, mudas=True):
    x0, y0, z0 = centro
    lx, ly = 0.045 * nx + 0.02, 0.045 * ny + 0.02
    caixa((lx, ly, 0.045), (x0, y0, z0 + 0.0225), M("bandeja"), 0.004)
    malhas = [muda_malha(0.075, s) for s in range(4)] if mudas else []
    rnd = random.Random(3)
    for i in range(nx):
        for j in range(ny):
            x, y = x0 + 0.045 * (i - (nx - 1) / 2), y0 + 0.045 * (j - (ny - 1) / 2)
            cilindro(0.017, 0.003, (x, y, z0 + 0.0455), M("torrao"), chanfro=0, seg=20)
            if mudas:
                o = ligar(bpy.data.objects.new("mudinha", rnd.choice(malhas)))
                o.location = (x, y, z0 + 0.046)
                o.rotation_euler = (0, 0, rnd.uniform(0, 6.28))
                e = rnd.uniform(0.8, 1.05)
                o.scale = (e, e, e)


def rolo(centro):
    c = Vector(centro)
    for s in (-1, 1):
        chapa([(-0.030, -0.080), (0.030, -0.080), (0.012, 0.016), (-0.012, 0.016)], 0.005, M("grafite"),
              c + Vector((0, s * 0.062, 0)), (0, 1, 0), (1, 0, 0), 0.001)
        cilindro(0.062, 0.004, c + Vector((0, s * 0.050, 0)), M("claro"), (0, 1, 0), 0.001)
    fita = [(0.018, -0.046)] + [(0.048 + 0.0016 * (k % 2), -0.046 + 0.092 * k / 30) for k in range(31)] + [(0.018, 0.046)]
    revolucao(fita, M("fitilho"), c, (0, 1, 0), 64, 25)
    cilindro(0.008, 0.140, c, M("aco"), (0, 1, 0))


# ------------------------------------------------------------------ plantas

def foliolo(comp, larg, rnd, n=9, lob=3.0, cai=0.55):
    t = np.linspace(0, 1, n)
    w = larg * 0.5 * np.sin(np.pi * t ** 0.72) ** 0.8 * (1 + 0.26 * np.sin(2 * np.pi * lob * t + rnd.uniform(0, 1)))
    w[0], w[-1] = larg * 0.03, 0.0008
    cols = (-1.0, -0.5, 0.0, 0.5, 1.0)
    V = []
    onda = rnd.uniform(0.02, 0.06) * comp
    for i in range(n):
        for c in cols:
            y = c * w[i]
            z = -0.38 * abs(y) - cai * comp * t[i] ** 2 * 0.5 + onda * math.sin(6 * t[i] + 2 * c) * abs(c)
            V.append((comp * t[i] * (1 - 0.10 * cai * t[i]), y, z))
    k = len(cols)
    F = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(n - 1) for j in range(k - 1)]
    return np.array(V), F


def _base(T, cima=(0, 0, 1)):
    x = norm(T)
    y = norm(np.cross(np.asarray(cima, float), x)) if abs(np.dot(norm(cima), x)) < 0.98 else np.array([0, 1.0, 0])
    return np.stack([x, y, np.cross(x, y)], 1)


def folha(m, origem, azimute, elev, comp, rnd, mi_folha=1, mi_caule=0, pares=3):
    """Folha composta do tomateiro: talo que cai e folíolos recortados."""
    n = 9
    t = np.linspace(0, 1, n)
    ang = elev - (elev + 0.95) * t ** 1.15
    passo = comp / (n - 1)
    r = np.concatenate([[0], np.cumsum(np.cos(ang[:-1]) * passo)])
    z = np.concatenate([[0], np.cumsum(np.sin(ang[:-1]) * passo)])
    dh = np.array([math.cos(azimute), math.sin(azimute), 0])
    P = np.asarray(origem) + r[:, None] * dh + z[:, None] * np.array([0, 0, 1.0])
    V, F = tubo(P, np.linspace(0.0032, 0.0010, n) * (comp / 0.25) ** 0.6, 5)
    m.add(V, F, mi_caule)
    T = np.gradient(P, axis=0)
    rola = rnd.uniform(-0.45, 0.45)
    cr, sr = math.cos(rola), math.sin(rola)
    gira = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]])
    pos = np.linspace(0.36, 0.84, pares)
    for q, pp in enumerate(pos):
        i = pp * (n - 1)
        i0 = int(i)
        p = P[i0] + (P[min(i0 + 1, n - 1)] - P[i0]) * (i - i0)
        B = _base(T[i0]) @ gira
        for s in (-1, 1):
            a = s * rnd.uniform(0.95, 1.25)
            dirf = B @ np.array([math.cos(a), math.sin(a), rnd.uniform(-0.42, -0.02)])
            c = comp * rnd.uniform(0.38, 0.50) * (0.82 + 0.18 * math.sin(math.pi * (q + 1) / (pares + 1)))
            V, F = foliolo(c, c * rnd.uniform(0.60, 0.72), rnd, cai=rnd.uniform(0.6, 1.2))
            m.add(V, F, mi_folha, _base(dirf), p)
    V, F = foliolo(comp * 0.46, comp * 0.30, rnd)
    m.add(V, F, mi_folha, _base(T[-1]), P[-1])


def fruto(m, c, r, rnd, mi, mi_verde):
    seg, an = 18, 10
    V = []
    for i in range(an + 1):
        f = math.pi * i / an
        for k in range(seg):
            t = 2 * math.pi * k / seg
            rr = r * math.sin(f) * (1 + 0.035 * math.cos(5 * t) * math.sin(f))
            V.append((rr * math.cos(t), rr * math.sin(t), r * 0.86 * math.cos(f) - r * 0.14 * math.exp(-(f / 0.45) ** 2)))
    F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k)
         for i in range(an) for k in range(seg)]
    m.add(V, F, mi, None, c)
    for k in range(5):
        a = 2 * math.pi * k / 5 + rnd.random()
        V, F = foliolo(r * 0.85, r * 0.24, rnd, 5, 0.5, 0.9)
        m.add(V, F, mi_verde, _base((math.cos(a), math.sin(a), 0.12)), np.asarray(c) + (0, 0, r * 0.76))


def pe_malha(altura, seed, frutos=True, afina=1.0):
    """Pé de tomate completo em uma malha só."""
    rnd = random.Random(seed)
    m = Malha()
    n = 12
    z = np.linspace(-0.03, altura, n)
    amp = 0.012 + 0.012 * altura
    x = amp * np.sin(z * 9 + rnd.uniform(0, 6)) * (z / altura)
    y = amp * np.sin(z * 7 + rnd.uniform(0, 6)) * (z / altura)
    P = np.stack([x, y, z], 1)
    V, F = tubo(P, np.linspace(0.0085, 0.0030, n) * afina * (0.6 + 0.5 * altura), 8)
    m.add(V, F, 0)
    hastes = [P]
    if altura > 0.35:
        for w in range(2):
            a = rnd.uniform(0, 1.2) + math.pi * w + 0.4
            i0 = 1 + w
            t = np.linspace(0, 1, 10)
            h = altura * rnd.uniform(0.80, 0.94) - P[i0][2]
            ab = rnd.uniform(0.085, 0.125) * (0.6 + 0.5 * altura)
            Q = np.stack([P[i0][0] + math.cos(a) * ab * np.sin(t * 1.45), P[i0][1] + math.sin(a) * ab * 0.62 * np.sin(t * 1.45),
                          P[i0][2] + h * t ** 1.06], 1)
            V, F = tubo(Q, np.linspace(0.0060, 0.0024, 10) * afina * (0.6 + 0.5 * altura), 7)
            m.add(V, F, 0)
            hastes.append(Q)
    for hq, H in enumerate(hastes):
        nn = len(H)
        q = max(6, int(altura / (0.052 if hq == 0 else 0.066)))
        az = rnd.uniform(0, 6.28)
        for k in range(q):
            f = (k + 0.9) / q
            i = min(f, 0.999) * (nn - 1)
            i0 = min(int(i), nn - 2)
            p = H[i0] + (H[i0 + 1] - H[i0]) * (i - i0)
            az += 2.4 + rnd.uniform(-0.3, 0.3)
            comp = (0.12 + 0.16 * min(1, altura)) * (0.55 + 0.72 * math.sin(math.pi * min(1, 0.18 + 0.80 * f))) * rnd.uniform(0.85, 1.1)
            if f > 0.90:
                comp *= 0.62
            folha(m, p, az, 0.62 + 0.40 * f, comp, rnd)
    if frutos and altura > 0.55:
        for h, mi in ((0.27, 2), (0.44, 3 if altura < 0.9 else 2), (0.62, 4), (0.76, 5)):
            i0 = int(h * (n - 1))
            a = rnd.uniform(0, 6.28)
            d = np.array([math.cos(a), math.sin(a), 0])
            tr = np.array([P[i0], P[i0] + d * 0.035 + (0, 0, 0.004), P[i0] + d * 0.065 + (0, 0, -0.015),
                           P[i0] + d * 0.080 + (0, 0, -0.055), P[i0] + d * 0.082 + (0, 0, -0.10)])
            V, F = tubo(tr, 0.0022, 5)
            m.add(V, F, 0)
            if mi == 5:
                for k in range(4):
                    c = tr[2] + (tr[4] - tr[2]) * k / 3 + d * 0.012
                    for g in range(5):
                        aa = 2 * math.pi * g / 5
                        V, F = foliolo(0.012, 0.005, rnd, 5, 0.5, 0.2)
                        e1, e2 = np.cross(d, (0, 0, 1)), np.array([0, 0, 1.0])
                        m.add(V, F, 5, _base(e1 * math.cos(aa) + e2 * math.sin(aa) + d * 0.35), c)
                continue
            for k in range(rnd.choice((3, 4, 4))):
                lado = np.cross(d, (0, 0, 1)) * (0.024 if k % 2 else -0.024)
                c = tr[2] + (tr[4] - tr[2]) * k / 3 + lado + d * 0.012 + (0, 0, -0.020)
                fruto(m, c, rnd.uniform(0.021, 0.029) * (0.85 if mi == 4 else 1), rnd, mi, 0)
    return m.malha("pe_%d" % seed, [M("caule"), M("folha"), M("tomate"), M("tomatelaranja"), M("tomateverde"), M("flor")])


def muda_malha(altura=0.10, seed=0, torrao=False):
    rnd = random.Random(100 + seed)
    m = Malha()
    P = np.array([[0, 0, -0.004], [0.001, 0, altura * 0.35], [-0.001, 0.002, altura * 0.7], [0.001, 0.001, altura * 0.92]])
    V, F = tubo(P, [0.0020, 0.0018, 0.0014, 0.0010], 7)
    m.add(V, F, 0)
    a0 = rnd.uniform(0, 6.28)
    for s in (0, math.pi):
        V, F = foliolo(altura * 0.26, altura * 0.085, rnd, 7, 0.5, 0.5)
        m.add(V, F, 1, _base((math.cos(a0 + s), math.sin(a0 + s), 0.25)), P[1])
    for k in range(3):
        folha(m, P[2] + (P[3] - P[2]) * k / 2, a0 + 1.3 + 2.4 * k, 0.75, altura * (0.72 - 0.12 * k), rnd, pares=2)
    mats = [M("caule"), M("folhamuda")]
    if torrao:
        seg, an = 20, 9
        V = []
        for i in range(an + 1):
            f = i / an
            for k in range(seg):
                t = 2 * math.pi * k / seg
                r = (0.0165 - 0.0070 * f) * (1 + 0.05 * math.sin(3 * t + 9 * f) + 0.04 * rnd.uniform(-1, 1))
                sx = math.copysign(abs(math.cos(t)) ** 0.75, math.cos(t))
                sy = math.copysign(abs(math.sin(t)) ** 0.75, math.sin(t))
                V.append((r * sx, r * sy, -0.048 * f))
        F = [(i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k)
             for i in range(an) for k in range(seg)]
        F += [tuple(range(seg)), tuple(an * seg + k for k in range(seg))[::-1]]
        m.add(V, F, 2)
        for k in range(26):
            t = rnd.uniform(0, 6.28)
            z0 = rnd.uniform(-0.044, -0.006)
            pts = []
            for q in range(7):
                f = -z0 / 0.048
                r = (0.0168 - 0.0070 * min(1, max(0, f))) * 1.03
                pts.append((r * math.cos(t), r * math.sin(t), max(-0.050, z0)))
                t += rnd.uniform(-0.28, 0.34)
                z0 -= rnd.uniform(-0.001, 0.0045)
            V, F = tubo(pts, 0.00042, 4)
            m.add(V, F, 3)
        mats += [M("torrao"), M("raiz")]
    return m.malha("muda_%d" % seed, mats)


def por(malha, pos, giro=0.0, escala=1.0, nome="copia"):
    o = ligar(bpy.data.objects.new(nome, malha))
    o.location = pos
    o.rotation_euler = (0, 0, giro)
    o.scale = (escala,) * 3
    return o


def estaca(x, y, z0, altura, seed, enterra=0.15, r=0.021):
    """Estaca de madeira, torta e de grossura irregular, como galho de verdade."""
    rnd = random.Random(500 + seed)
    n = 26
    z = np.linspace(-enterra, altura, n)
    f1, f2 = rnd.uniform(0, 6.28), rnd.uniform(0, 6.28)
    dx = 0.016 * np.sin(2.6 * z + f1) + 0.006 * np.sin(8 * z + f2)
    dy = 0.014 * np.sin(2.2 * z + f2) + 0.006 * np.sin(9 * z + f1)
    i0 = np.argmin(abs(z))
    P = np.stack([x + dx - dx[i0], y + dy - dy[i0], z0 + z], 1)
    raios = r * np.linspace(1.18, 0.82, n) * (1 + 0.07 * np.sin(17 * z + f1) + 0.05 * np.sin(31 * z + f2))
    m = Malha()
    V, F = tubo(P, raios, 14)
    m.add(V, F[:-1], 0)
    m.add(V, F[-1:], 1)
    for k in range(rnd.choice((2, 3))):
        i = rnd.randint(8, n - 4)
        a = rnd.uniform(0, 6.28)
        d = np.array([math.cos(a), math.sin(a), 0.5])
        V, F = tubo([P[i], P[i] + d * raios[i] * 1.0, P[i] + d * raios[i] * 1.55], [raios[i] * 0.55, raios[i] * 0.45, raios[i] * 0.36], 8)
        m.add(V, F, 0)
    o = m.objeto("estaca", [M("madeira"), M("lenho")])
    return lambda h: tuple(np.array([np.interp(h, z, P[:, 0]), np.interp(h, z, P[:, 1]), z0 + h])), \
        lambda h: float(np.interp(h, z, raios)), o


def mato(x, y, z, seed, tam=0.10):
    rnd = random.Random(900 + seed)
    m = Malha()
    for k in range(rnd.randint(9, 14)):
        a = rnd.uniform(0, 6.28)
        c = tam * rnd.uniform(0.7, 1.25)
        V, F = foliolo(c, c * rnd.uniform(0.10, 0.17), rnd, 9, 0.3, rnd.uniform(0.6, 1.6))
        m.add(V, F, 0, _base((math.cos(a), math.sin(a), rnd.uniform(0.7, 2.2))), (x, y, z))
    return m.objeto("mato", [M("mato")])


# ------------------------------------------------------------------ terra

def altura_solo(x, y, leiras=(-LEIRA_Y, LEIRA_Y), seed=1, rugoso=1.0, fim=None, trilhas=(), covas=()):
    """Altura da terra em cada ponto: ruas planas e leiras levantadas."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    h = np.zeros(np.broadcast(x, y).shape)
    for c in leiras:
        t = np.clip((abs(y - c) - LEIRA_TOPO / 2) / ((LEIRA_BASE - LEIRA_TOPO) / 2), 0, 1)
        perfil = LEIRA_H * (1 - t * t * (3 - 2 * t))
        if fim is not None:
            tx = np.clip((np.maximum(fim[0] - x, x - fim[1]) + 0.18) / 0.36, 0, 1)
            perfil = perfil * (1 - tx * tx * (3 - 2 * tx))
        h = np.maximum(h, perfil)
    r = 0.030 * ruido(x + 9, y + 9, 5, seed) + 0.022 * ruido(x + 9, y + 9, 13, seed + 1) + 0.014 * ruido(x + 9, y + 9, 34, seed + 2)
    suave = np.where(h > 0.03, 1.0, 0.55)
    for yt, x0, x1 in trilhas:
        dentro = (abs(y - yt) < 0.055) & (x > x0) & (x < x1)
        h = np.where(dentro, h - 0.012 - 0.007 * (np.sin(x * 78 + np.sign(y - yt) * (y - yt) * 40) > 0.2), h)
    h = h + r * rugoso * suave
    for cx, cy, raio, prof in covas:
        d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / raio
        h = h - prof * np.exp(-d ** 4) + 0.22 * prof * np.exp(-((d - 1.45) / 0.35) ** 2)
    return h


def bloco_de_terra(x0, x1, y0, y1, passo=0.02, fundo=-0.30, **kw):
    """Bloco de terra em corte, como maquete: superfície com leiras e laterais cortadas."""
    nx, ny = int(round((x1 - x0) / passo)) + 1, int(round((y1 - y0) / passo)) + 1
    X, Y = np.meshgrid(np.linspace(x0, x1, nx), np.linspace(y0, y1, ny), indexing="ij")
    Z = altura_solo(X, Y, **kw)
    m = Malha()
    V = np.stack([X.ravel(), Y.ravel(), Z.ravel()], 1)
    F = [(i * ny + j, (i + 1) * ny + j, (i + 1) * ny + j + 1, i * ny + j + 1) for i in range(nx - 1) for j in range(ny - 1)]
    m.add(V, F, 0)
    # laterais do corte
    bordas = [[(i, 0) for i in range(nx)], [(nx - 1, j) for j in range(ny)], [(i, ny - 1) for i in range(nx)][::-1],
              [(0, j) for j in range(ny)][::-1]]
    for b in bordas:
        topo = np.array([(X[i, j], Y[i, j], Z[i, j]) for i, j in b])
        nv = 7
        niveis = [topo * (1, 1, 0) + np.stack([np.zeros(len(b)), np.zeros(len(b)), topo[:, 2] + (fundo - topo[:, 2]) * k / (nv - 1)], 1)
                  for k in range(nv)]
        F2 = [(k * len(b) + i, (k + 1) * len(b) + i, (k + 1) * len(b) + i + 1, k * len(b) + i + 1)
              for k in range(nv - 1) for i in range(len(b) - 1)]
        m.add(np.vstack(niveis), F2, 1)
    o = m.objeto("terra", [M("solo"), M("corte")])
    o.data.set_sharp_from_angle(angle=math.radians(60))
    return o


def torroes(x0, x1, y0, y1, qtd, seed=5, tam=(0.003, 0.012), **kw):
    """Torrões de terra: pedaços quebrados de vários tamanhos, a maioria miúda, meio enterrados."""
    rng = np.random.default_rng(seed)
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    bv = np.array([v.co[:] for v in bm.verts])
    bf = [tuple(v.index for v in f.verts) for f in bm.faces]
    bm.free()
    formas = []
    for _ in range(24):
        v = bv * rng.uniform(0.75, 1.15, 3)
        for _ in range(9):                      # cada corte plano tira uma lasca
            n = rng.normal(size=3)
            n /= np.linalg.norm(n)
            t = v @ n
            lim = rng.uniform(0.42, 0.80)
            v = v - np.where(t > lim, t - lim, 0)[:, None] * n
        formas.append(v)
    m = Malha()
    x, y = rng.uniform(x0, x1, qtd), rng.uniform(y0, y1, qtd)
    z = altura_solo(x, y, **kw)
    for i in range(qtd):
        r = tam[0] + (tam[1] - tam[0]) * rng.random() ** 4.5
        a = rng.uniform(0, 6.28)
        R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
        m.add(formas[i % 24] * r, bf, 0, R, (x[i], y[i], z[i] + r * 0.05))
    o = m.objeto("torroes", [M("torrao_solo")])
    o.data.set_sharp_from_angle(angle=math.radians(38))
    return o


def gotejo(x0, x1, yc, lado=-0.085, **kw):
    x = np.linspace(x0, x1, max(8, int((x1 - x0) / 0.06)))
    y = np.full_like(x, yc + lado) + 0.006 * np.sin(x * 4)
    z = altura_solo(x, y, **kw) + 0.010
    return fio(list(zip(x, y, z)), 0.0075, M("mangueira"), res=3)


def fita(pontos, r=0.0032):
    return fio(pontos, r, M("fitilho"), suave=False)


def volta(centro, r, a0, voltas=1.0, sobe=0.012, n=36):
    """Pontos de uma volta do fitilho em torno da estaca."""
    c = Vector(centro)
    return [(c.x + r * math.cos(a0 + 2 * math.pi * voltas * k / n), c.y + r * math.sin(a0 + 2 * math.pi * voltas * k / n),
             c.z + sobe * (k / n - 0.5)) for k in range(n + 1)]
