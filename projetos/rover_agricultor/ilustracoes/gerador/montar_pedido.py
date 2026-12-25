"""Monta a pasta de anexos do pedido do 3D Builds: o braço em 3D, o dedo original e as três pranchas.

Uso:  python montar_pedido.py ../../modelos_3d/rover_completo
Antes, rode baixar_rebot.py. O braço vem do modelo oficial da Seeed Studio (licença CERN-OHL-W 2.0).
"""

from __future__ import annotations

import shutil
import sys
import urllib.request
from pathlib import Path

import bpy
import numpy as np

import rebot as r

DEDO = "https://raw.githubusercontent.com/Seeed-Projects/reBot-DevArm/main/hardware/reBot_B601_DM/3D_Printed_Parts/01_Finger.step"
PRANCHAS = ("00_visao_geral.png", "01_alcance_do_braco.png", "02_a_mao_faz_o_trabalho.png")
ALTURA = 0.75            # altura do extensor nos arquivos 3D
FACES = 90_000           # limite de triângulos de cada arquivo, para abrir rápido


def exportar(q, destino):
    """Junta as peças do braço em uma malha só, simplifica e grava em milímetros, na posição dentro do rover."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    r.braco(q, r.base_do_braco(0.0, ALTURA), abertura=0.05, dedo="original", camera=True, cabos=False)
    bpy.context.view_layer.update()
    pecas = [o for o in bpy.data.objects if o.type == "MESH"]
    for o in pecas:
        o.data = o.data.copy()
        o.select_set(True)
    bpy.context.view_layer.objects.active = pecas[0]
    bpy.ops.object.join()
    o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.object.mode_set(mode="EDIT")
    bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.mesh.remove_doubles(threshold=0.000005)
    bpy.ops.mesh.delete_loose()
    bpy.ops.object.mode_set(mode="OBJECT")
    if len(o.data.polygons) > FACES:
        d = o.modifiers.new("simplifica", "DECIMATE")
        d.ratio = FACES / len(o.data.polygons)
        bpy.ops.object.modifier_apply(modifier=d.name)
    v = np.array([p.co[:] for p in o.data.vertices]) * 1000
    bpy.ops.wm.stl_export(filepath=str(destino), export_selected_objects=True, global_scale=1000.0, forward_axis="Y", up_axis="Z")
    print(destino.name, f"{destino.stat().st_size / 1e6:.1f} MB, de", v.min(0).round(1), "a", v.max(0).round(1))


if __name__ == "__main__":
    pasta = Path(sys.argv[1]).resolve()
    pasta.mkdir(parents=True, exist_ok=True)
    trabalho = r.pose((0.85, 0.0, 0.62), (0.45, 0, -0.89), (0, 1, 0), r.base_do_braco(0.0, ALTURA))
    exportar(trabalho, pasta / "braco_trabalhando.stl")
    exportar(np.zeros(6), pasta / "braco_recolhido.stl")
    if not (pasta / "01_Finger.step").exists():
        urllib.request.urlretrieve(DEDO, pasta / "01_Finger.step")
    for n in PRANCHAS:
        shutil.copy2(Path(__file__).resolve().parents[1] / n, pasta / n)
