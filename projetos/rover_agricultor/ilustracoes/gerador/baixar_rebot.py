"""Baixa do endereço oficial as peças 3D do reBot Arm B601-DM usadas nas pranchas.

Fonte: github.com/Seeed-Projects/reBot-DevArm, da Seeed Studio, licença CERN-OHL-W 2.0.
Uso:  python baixar_rebot.py
"""

from __future__ import annotations

import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rebot import DEDO_ORIGINAL, DEDOS, PASTA, PECAS

RAIZ = "https://raw.githubusercontent.com/Seeed-Projects/reBot-DevArm/main/"
DM = "Rebot_Arm_description/DM/meshes/"
CAMERA = "Rebot_Arm_description/Camera/meshes/"
MACIO = "hardware/reBot_B601_DM/3D_Printed_Parts/Soft_Gripper/"


def lista():
    nomes = [a for pecas in PECAS.values() for a, _ in pecas] + [a for pecas in DEDOS.values() for a, _ in pecas] + list(DEDO_ORIGINAL.values())
    for n in nomes:
        pasta = "shared/" if "carriage" in n or "travel_stop" in n else "visual/"
        yield DM + pasta + f"colored_{n}.stl", f"colored_{n}.stl"
    yield CAMERA + "mounts/UVC32_mount.stl", "UVC32_mount.stl"
    for n in ("board", "lens", "glass"):
        yield CAMERA + f"uvc32/{n}.stl", f"{n}.stl"
    yield MACIO + "Soft_Gripper_Finger.step", "macio_dedo.step"
    yield MACIO + "Soft_Gripper_Mount.step", "macio_suporte.step"


def baixar(par):
    origem, nome = par
    destino = Path(PASTA) / nome
    if not destino.exists():
        with urllib.request.urlopen(RAIZ + origem, timeout=60) as r:
            destino.write_bytes(r.read())
    return nome


def converter(nome):
    """STEP para STL, com o gmsh."""
    import gmsh

    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    gmsh.model.occ.importShapes(str(Path(PASTA) / f"{nome}.step"))
    gmsh.model.occ.synchronize()
    for opcao, valor in (("MeshSizeMax", 2.5), ("MeshSizeMin", 0.3), ("MeshSizeFromCurvature", 24), ("Binary", 1)):
        gmsh.option.setNumber("Mesh." + opcao, valor)
    gmsh.model.mesh.generate(2)
    gmsh.write(str(Path(PASTA) / f"{nome}.stl"))
    gmsh.finalize()


if __name__ == "__main__":
    Path(PASTA).mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(8) as pool:
        nomes = list(pool.map(baixar, lista()))
    for n in ("macio_dedo", "macio_suporte"):
        converter(n)
    print(len(nomes), "peças em", PASTA)
