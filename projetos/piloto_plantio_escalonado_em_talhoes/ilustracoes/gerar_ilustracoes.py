"""Gera as ilustrações do projeto de plantio escalonado (PNG, prontas para Markdown e .docx).

Uso, na raiz do repositório:
    .venv/Scripts/python projetos/piloto_plantio_escalonado_em_talhoes/ilustracoes/gerar_ilustracoes.py

Requer matplotlib no ambiente: .venv/Scripts/python -m pip install matplotlib

Todas as figuras são desenhos esquemáticos feitos aqui, sem imagens de terceiros.
Medidas e números vêm dos arquivos do projeto (fontes Embrapa citadas lá).
"""

from __future__ import annotations

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
from matplotlib.patches import (  # noqa: E402
    Circle,
    Ellipse,
    FancyArrowPatch,
    FancyBboxPatch,
    Polygon,
    Rectangle,
)

PASTA = Path(__file__).resolve().parent
DPI = 150

VERDE = "#2F5D3A"
VERDE_CLARO = "#7FAE6E"
FOLHA = "#4E8A3E"
TERRA = "#8C5A2B"
TERRA_CLARA = "#C79A6B"
SOLO = "#A9784A"
SOLO_FUNDO = "#7A5230"
AREIA = "#F4EFE6"
CEU = "#E3F0F8"
AGUA = "#4A90C2"
CINZA = "#6B7280"
TEXTO = "#1F2933"
ERRO = "#B23A3A"
CERTO = "#2E7D32"
PALHA = "#D9B86C"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 9,
    "axes.edgecolor": CINZA,
    "axes.labelcolor": TEXTO,
    "xtick.color": TEXTO,
    "ytick.color": TEXTO,
    "figure.facecolor": "white",
})


# ------------------------------------------------------------------ utilidades

def nova(larg=6.3, alt=3.6, titulo=None):
    fig, ax = plt.subplots(figsize=(larg, alt))
    ax.set_aspect("equal")
    ax.axis("off")
    if titulo:
        fig.suptitle(titulo, fontsize=12, fontweight="bold", color=VERDE, x=0.02, ha="left", y=0.98)
    return fig, ax


def salvar(fig, nome):
    fig.savefig(PASTA / nome, dpi=DPI, bbox_inches="tight", pad_inches=0.12, facecolor="white")
    plt.close(fig)
    print("  ", nome)


def seta(ax, a, b, cor=TEXTO, estilo="-|>", lw=1.3, ms=10, **kw):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=ms, color=cor, lw=lw, **kw))


def cota(ax, a, b, texto, desloc=(0, 0), cor=TERRA, fs=9):
    seta(ax, a, b, cor=cor, estilo="<|-|>", lw=1.1, ms=8)
    mx, my = (a[0] + b[0]) / 2 + desloc[0], (a[1] + b[1]) / 2 + desloc[1]
    fundo = SOLO_FUNDO if cor == "white" else "white"
    ax.text(mx, my, texto, color=cor, fontsize=fs, ha="center", va="center", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.15", fc=fundo, ec="none"))


def selo(ax, x, y, ok, tam=0.35):
    cor = CERTO if ok else ERRO
    ax.add_patch(Circle((x, y), tam, color=cor, zorder=6))
    ax.text(x, y, "✓" if ok else "✗", color="white", ha="center", va="center", fontsize=11,
            fontweight="bold", zorder=7)


def muda(ax, x, y, alt=1.0, cor=FOLHA, z=5):
    """Mudinha simples: caule e folhas (base em y)."""
    ax.plot([x, x], [y, y + alt], color=TERRA, lw=1.6, zorder=z)
    for i, f in enumerate(np.linspace(0.35, 0.95, 4)):
        lado = 1 if i % 2 else -1
        ax.add_patch(Ellipse((x + lado * 0.16 * alt, y + f * alt), 0.32 * alt, 0.13 * alt,
                             angle=lado * 25, color=cor, zorder=z))
    ax.add_patch(Ellipse((x, y + alt + 0.04 * alt), 0.16 * alt, 0.22 * alt, color=cor, zorder=z))


def arvore_topo(ax, x, y, r=0.45, cor=VERDE_CLARO):
    ax.add_patch(Circle((x, y), r, color=cor, ec=VERDE, lw=0.6, zorder=4))
    ax.add_patch(Circle((x, y), r * 0.18, color=TERRA, zorder=5))


def caixa(ax, x, y, w, h, texto, fc=AREIA, ec=TERRA, fs=8.5, cor=TEXTO, negrito=False):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=fc, ec=ec, lw=1))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va="center", fontsize=fs, color=cor,
            fontweight="bold" if negrito else "normal", wrap=True)


# ------------------------------------------------------------------ figuras

def fig_calendario():
    meses = ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun", "Jul", "Ago", "Set", "Out", "Nov", "Dez"]
    chuva = [139, 98, 119, 56, 16, 8, 6, 4, 12, 64, 181, 196]  # Climatempo, média de 30 anos
    fig = plt.figure(figsize=(6.6, 4.6))
    ax = fig.add_axes([0.20, 0.56, 0.78, 0.36])
    cores = [AGUA if c >= 50 else TERRA_CLARA for c in chuva]
    ax.bar(range(12), chuva, color=cores, edgecolor="white")
    for i, c in enumerate(chuva):
        ax.text(i, c + 4, str(c), ha="center", fontsize=7.5, color=TEXTO)
    ax.set_xticks(range(12), meses)
    ax.set_ylabel("Chuva (mm)")
    ax.set_ylim(0, 225)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("Chuva média por mês em Caetité (série de 30 anos, Climatempo)", fontsize=9, color=CINZA,
                 loc="left")
    ax.axvspan(3.5, 8.5, color=TERRA_CLARA, alpha=0.15)
    ax.text(6, 200, "SECA", ha="center", color=TERRA, fontweight="bold")
    ax.axvspan(10.5, 11.5, color=VERDE_CLARO, alpha=0.25)
    ax.text(11, 212, "PLANTIO", ha="center", color=VERDE, fontweight="bold", fontsize=8)

    ax2 = fig.add_axes([0.20, 0.05, 0.78, 0.42])
    tarefas = [
        ("Licença e pesquisa de preço", 0, 6, CINZA),
        ("Escolher talhão e testar sementes", 2, 6, CINZA),
        ("Abrir área, cerca e aceiro", 6, 10, TERRA),
        ("Viveiro (semear 15/ago a 10/set)", 7.5, 11, VERDE_CLARO),
        ("Covas e formigas", 10, 11, TERRA),
        ("Plantio (Lucas e Denis)", 11, 12, VERDE),
        ("Replantio e coroamento", 0, 4, VERDE_CLARO),
        ("Vigiar a seca e o aceiro", 4, 9, TERRA_CLARA),
    ]
    for i, (nome, ini, fim, cor) in enumerate(tarefas):
        yy = len(tarefas) - i
        ax2.barh(yy, fim - ini, left=ini - 0.5, color=cor, height=0.62, edgecolor="white")
        ax2.text(-0.7, yy, nome, ha="right", va="center", fontsize=7.8)
    ax2.set_xlim(-0.5, 11.5)
    ax2.set_xticks(range(12), meses)
    ax2.set_yticks([])
    ax2.spines[["top", "right", "left"]].set_visible(False)
    ax2.text(-0.5, len(tarefas) + 0.9, "Tarefas do ano (as duas últimas valem a partir do ano seguinte ao plantio)",
             fontsize=8, color=CINZA)
    salvar(fig, "01_calendario_chuva_e_tarefas.png")


def fig_escalonamento():
    anos = list(range(2027, 2052))
    n_talhoes = 8
    fig, ax = plt.subplots(figsize=(6.8, 4.4))
    for t in range(n_talhoes):
        plantio = 2027 + t
        for a in anos:
            idade = a - plantio
            if idade < 0:
                continue
            if idade == 0:
                cor = VERDE
            elif idade % 8 == 0:
                cor = TERRA
            elif idade > 8:
                cor = "#A8C99A"
            else:
                cor = VERDE_CLARO
            ax.add_patch(Rectangle((a - 0.5, n_talhoes - t - 0.45), 0.95, 0.9, color=cor, lw=0))
    ax.set_xlim(2026.5, 2051.5)
    ax.set_ylim(0.3, n_talhoes + 1.9)
    ax.set_yticks(range(1, n_talhoes + 1), [f"T{n_talhoes + 1 - i}" for i in range(1, n_talhoes + 1)])
    ax.set_xticks(range(2027, 2052, 2))
    ax.tick_params(axis="x", labelsize=7.5, rotation=45)
    ax.tick_params(axis="y", labelsize=7)
    ax.spines[["top", "right"]].set_visible(False)
    ax.axvline(2034.5, color=CINZA, ls="--", lw=0.8)
    ax.text(2034.7, n_talhoes + 1.4, "1ª colheita (T1, em 2035)", fontsize=7.5, color=CINZA)
    ax.text(2034.7, n_talhoes + 0.85, "daí em diante, 1 talhão de 3 ha colhido todo ano", fontsize=7.5, color=CINZA)
    from matplotlib.patches import Patch
    ax.legend(handles=[Patch(color=VERDE, label="Plantio"), Patch(color=VERDE_CLARO, label="Crescimento"),
                       Patch(color=TERRA, label="Colheita (8 anos)"), Patch(color="#A8C99A", label="Rebrota")],
              loc="lower left", fontsize=7.5, frameon=True, ncol=2, bbox_to_anchor=(0.0, -0.36))
    ax.set_title("8 talhões de 3 ha (24 ha): um plantado por ano, cada um colhido a cada 8 anos",
                 fontsize=9, color=TEXTO, loc="left")
    salvar(fig, "02_escalonamento_dos_talhoes.png")


def fig_mapa_esquema():
    fig, ax = nova(6.4, 4.2, "Onde colocar os talhões (esquema, não é mapa real)")
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 10)
    ax.add_patch(Rectangle((0, 0), 16, 10, color="#E7E2CF"))
    # morros (curvas de nível)
    for r, cor in [(3.6, "#CFC6A6"), (2.6, "#BDB28C"), (1.6, "#A99C72")]:
        ax.add_patch(Ellipse((11.8, 6.8), r * 2.0, r * 1.5, color=cor, ec="#8f845f", lw=0.6))
        ax.add_patch(Ellipse((4.0, 8.6), r * 1.4, r * 0.9, color=cor, ec="#8f845f", lw=0.6))
    ax.text(11.8, 6.8, "MORRO\n(mata)", ha="center", va="center", fontsize=8, color=TEXTO, fontweight="bold")
    ax.text(4.0, 8.6, "MORRO\n(mata)", ha="center", va="center", fontsize=7.5, color=TEXTO, fontweight="bold")
    # grota / APP
    xs = np.linspace(7.5, 16, 50)
    ax.plot(xs, 1.4 + 0.5 * np.sin(xs), color=AGUA, lw=2)
    ax.fill_between(xs, 0.6 + 0.5 * np.sin(xs), 2.2 + 0.5 * np.sin(xs), color="#9CC3A0", alpha=0.7)
    ax.text(14.2, 0.35, "APP / grota (não mexer)", fontsize=7.5, color=VERDE, ha="center")
    # talhões nas partes suaves
    tal = [(0.6, 1.0), (2.7, 1.0), (4.8, 1.0), (0.6, 3.1), (2.7, 3.1), (4.8, 3.1), (6.9, 3.6), (0.6, 5.2)]
    for i, (x, y) in enumerate(tal):
        ax.add_patch(Rectangle((x, y), 1.9, 1.9, fc=VERDE_CLARO, ec=VERDE, lw=1.2))
        ax.text(x + 0.95, y + 0.95, f"T{i + 1}", ha="center", va="center", fontsize=8, color="white",
                fontweight="bold")
    ax.add_patch(Rectangle((0.45, 0.85), 8.55, 6.45, fill=False, ec=TERRA, lw=1.6, ls="--"))
    ax.text(4.7, 7.45, "aceiro em volta do bloco de talhões", fontsize=7.5, color=TERRA, ha="center",
            bbox=dict(fc="#E7E2CF", ec="none", pad=1.5))
    # entrada
    seta(ax, (-0.8, 2.0), (0.45, 2.0), cor=TEXTO, lw=2)
    ax.text(-0.9, 2.45, "entrada\noeste", fontsize=7.5, ha="right", color=TEXTO)
    ax.text(8, -0.9, "Talhões encostados uns nos outros, nas partes mais suaves e perto da entrada.\n"
            "8 talhões de 3 ha (150 × 200 m) somam 24 ha.",
            fontsize=7.5, ha="center", color=CINZA)
    ax.set_xlim(-2.2, 16)
    ax.set_ylim(-2.1, 10)
    salvar(fig, "03_onde_colocar_os_talhoes.png")


def fig_quebra_dormencia():
    fig, ax = nova(6.6, 2.6, "Quebra de dormência das sementes de sabiá")
    ax.set_xlim(0, 20)
    ax.set_ylim(0, 6)
    passos = ["1. Ferver a água\ne desligar o fogo", "2. Mergulhar as\nsementes por 1 minuto",
              "3. Escorrer e semear\nno mesmo dia", "4. Nasce em 3 a 5 dias\n(cerca de 80%)"]
    for i, txt in enumerate(passos):
        x0 = i * 5
        ax.add_patch(FancyBboxPatch((x0 + 0.3, 0.3), 4.4, 5.3, boxstyle="round,pad=0.05,rounding_size=0.3",
                                    fc=AREIA, ec=TERRA_CLARA))
        ax.text(x0 + 2.5, 1.0, txt, ha="center", va="center", fontsize=7.8)
        cx = x0 + 2.5
        if i == 0:
            ax.add_patch(Rectangle((cx - 1.2, 2.3), 2.4, 1.5, color=CINZA))
            ax.add_patch(Rectangle((cx - 1.4, 3.7), 2.8, 0.2, color="#4B5563"))
            for k in range(3):
                ax.plot([cx - 0.6 + k * 0.6] * 2, [4.1, 4.9], color=AGUA, lw=1.2, alpha=0.6)
            ax.add_patch(Polygon([[cx - 0.6, 2.0], [cx, 2.3], [cx + 0.6, 2.0]], color="#E8833A"))
        elif i == 1:
            ax.add_patch(Rectangle((cx - 1.1, 2.2), 2.2, 1.7, color=AGUA, alpha=0.5))
            for k in range(7):
                ax.add_patch(Ellipse((cx - 0.8 + k * 0.27, 2.5 + (k % 2) * 0.2), 0.2, 0.14, color=TERRA))
            ax.add_patch(Circle((cx + 1.3, 4.6), 0.55, fc="white", ec=TEXTO))
            ax.plot([cx + 1.3, cx + 1.3], [4.6, 5.0], color=TEXTO)
            ax.plot([cx + 1.3, cx + 1.6], [4.6, 4.6], color=TEXTO)
            ax.text(cx + 1.3, 3.75, "1 min", ha="center", fontsize=7.5, fontweight="bold", color=ERRO)
        elif i == 2:
            ax.add_patch(Polygon([[cx - 1.2, 4.2], [cx + 1.2, 4.2], [cx + 0.4, 3.0], [cx - 0.4, 3.0]],
                                 fc="#D1D5DB", ec=CINZA))
            for k in range(5):
                ax.plot([cx - 0.3 + k * 0.15] * 2, [2.9, 2.5], color=AGUA, lw=1)
            ax.add_patch(Rectangle((cx - 0.5, 1.75), 1.0, 0.6, color=SOLO))
        else:
            ax.add_patch(Rectangle((cx - 0.6, 1.8), 1.2, 1.3, color="#374151"))
            ax.add_patch(Rectangle((cx - 0.6, 2.9), 1.2, 0.25, color=SOLO))
            muda(ax, cx - 0.2, 3.15, 1.4)
            muda(ax, cx + 0.25, 3.15, 1.1)
        if i < 3:
            seta(ax, (x0 + 4.7, 3.2), (x0 + 5.3, 3.2), cor=TERRA, lw=1.6)
    salvar(fig, "04_quebra_de_dormencia.png")


def fig_viveiro():
    fig, ax = nova(6.4, 3.6, "Viveiro visto de cima (6.000 saquinhos)")
    ax.set_xlim(-0.5, 13.5)
    ax.set_ylim(-1.2, 7)
    for j, y in enumerate([0, 2.2, 4.4]):
        ax.add_patch(Rectangle((0, y), 12, 1.0, fc="#E8DCC8", ec=TERRA, lw=0.8))
        for xx in np.arange(0.12, 12, 0.24):
            for yy in np.arange(y + 0.12, y + 1.0, 0.24):
                ax.add_patch(Circle((xx, yy), 0.09, color=FOLHA, lw=0))
        if j < 2:
            ax.text(6, y + 1.6, "corredor para regar e ralear (cerca de 60 cm)", ha="center", fontsize=7.5,
                    color=CINZA)
    cota(ax, (12.4, 0), (12.4, 1.0), "1 m", desloc=(0.55, 0))
    ax.add_patch(Rectangle((-0.2, -0.2), 12.4, 5.8, fill=False, ec=AGUA, lw=1, ls=":"))
    ax.text(6, 5.95, "sombrite leve por cima nas primeiras semanas, retirado aos poucos", ha="center",
            fontsize=7.5, color=AGUA)
    ax.text(6, -0.85, "Faixas de 1 m de largura. O comprimento depende do tamanho do saquinho escolhido.",
            ha="center", fontsize=7.5, color=TEXTO)
    salvar(fig, "05_viveiro_visto_de_cima.png")


def fig_muda_pronta():
    fig, ax = nova(6.8, 3.4, "Do saquinho à muda pronta")
    ax.set_xlim(0, 18)
    ax.set_ylim(-0.6, 7)

    def saco(x, larg=1.6, alt=2.2):
        ax.add_patch(Polygon([[x - larg / 2, 0], [x + larg / 2, 0], [x + larg / 2 + 0.1, alt],
                              [x - larg / 2 - 0.1, alt]], fc="#2B2B2B", ec="black"))
        ax.add_patch(Rectangle((x - larg / 2 - 0.1, alt - 0.25), larg + 0.2, 0.25, color=SOLO))

    saco(2)
    ax.add_patch(Ellipse((1.7, 2.1), 0.22, 0.14, color=TERRA))
    ax.add_patch(Ellipse((2.3, 2.1), 0.22, 0.14, color=TERRA))
    ax.text(2, -0.4, "Terra + esterco\n1:1, 2 sementes", ha="center", va="top", fontsize=7.5)
    seta(ax, (3.3, 1.5), (4.7, 1.5), cor=TERRA, lw=1.6)
    saco(6.5)
    muda(ax, 6.2, 2.2, 1.0)
    muda(ax, 6.8, 2.2, 0.7)
    ax.plot([6.6, 7.0], [2.6, 3.0], color=ERRO, lw=2)
    ax.plot([6.6, 7.0], [3.0, 2.6], color=ERRO, lw=2)
    ax.text(6.5, -0.4, "Raleio: fica a\nmais forte (cortar\na outra, não puxar)", ha="center", va="top",
            fontsize=7)
    seta(ax, (7.8, 1.5), (9.2, 1.5), cor=TERRA, lw=1.6)
    saco(11)
    muda(ax, 11, 2.2, 3.4)
    cota(ax, (12.4, 2.2), (12.4, 5.6), "cerca de\n20 cm", desloc=(0.9, 0))
    ax.text(11, -0.4, "Pronta em\n3 a 4 meses\n(ago/set → dez)", ha="center", va="top", fontsize=7.5)
    seta(ax, (13.9, 1.5), (15.1, 1.5), cor=TERRA, lw=1.6)
    saco(16.5)
    muda(ax, 16.5, 2.2, 3.0)
    for k in range(6):
        ax.plot([16.2 + k * 0.1, 16.1 + k * 0.1], [3.0 + k * 0.35, 3.15 + k * 0.35], color=ERRO, lw=1)
    ax.text(16.5, -0.4, "Com espinhos\nou torta:\ndescartar", ha="center", va="top", fontsize=7.5,
            color=ERRO)
    salvar(fig, "06_do_saquinho_a_muda_pronta.png")


def fig_espacamento():
    fig, ax = nova(6.2, 4.0, "Espaçamento 3 × 2 m visto de cima")
    for i in range(5):
        for j in range(6):
            arvore_topo(ax, j * 2, i * 3, r=0.42)
    for i in range(5):
        ax.plot([-0.6, 10.6], [i * 3, i * 3], color=TERRA_CLARA, lw=0.8, ls="--", zorder=1)
    cota(ax, (0, -1.1), (2, -1.1), "2 m entre plantas", desloc=(1.6, -0.5))
    cota(ax, (11.3, 0), (11.3, 3), "3 m entre\nlinhas", desloc=(1.0, 0))
    ax.text(5, 13.3, "Cada planta ocupa 3 × 2 = 6 m²  •  3 ha = 30.000 m² ÷ 6 = 5.000 plantas",
            ha="center", fontsize=8, color=TEXTO)
    ax.text(-0.8, 6, "linhas\nem nível\n(ver figura\nseguinte)", ha="right", va="center", fontsize=7.5,
            color=TERRA)
    ax.set_xlim(-3, 13.5)
    ax.set_ylim(-2.6, 13.9)
    salvar(fig, "07_espacamento_3x2.png")


def fig_mangueira_nivel():
    fig, ax = nova(6.4, 3.8, "Mangueira de nível: achar pontos na mesma altura")
    ax.set_xlim(0, 16)
    ax.set_ylim(-2.4, 8)
    xs = np.linspace(0, 16, 100)
    chao = 1.0 + 0.28 * xs
    ax.fill_between(xs, -0.5, chao, color=SOLO, alpha=0.85)
    ax.text(15.6, 4.8, "morro\nacima", color=TERRA, fontsize=8, ha="right", fontweight="bold")

    def pessoa(x, y0, alt_regua=3.0, marca=2.0):
        ax.plot([x, x], [y0, y0 + alt_regua], color=TERRA, lw=3)
        for k in np.arange(0.5, alt_regua, 0.5):
            ax.plot([x - 0.12, x + 0.12], [y0 + k] * 2, color="white", lw=0.8)
        ax.plot([x - 0.3, x + 0.3], [y0 + marca] * 2, color=ERRO, lw=2)
        return y0 + marca

    xa, xb = 3, 11
    ya = 1.0 + 0.28 * xa
    yb = 1.0 + 0.28 * xb
    nivel = pessoa(xa, ya, 3.6, 3.2)
    pessoa(xb, yb, 3.6, nivel - yb)
    xx = np.linspace(xa, xb, 60)
    curva = np.minimum(nivel - 0.4, 1.0 + 0.28 * xx + 0.1)
    ax.plot(xx, curva, color="#9CA3AF", lw=3, alpha=0.7)
    ax.plot([xa, xa], [nivel - 0.4, nivel], color=AGUA, lw=4)
    ax.plot([xb, xb], [yb + 0.1, nivel], color=AGUA, lw=4)
    ax.plot([xa - 0.4, xb + 0.4], [nivel, nivel], color=AGUA, lw=1, ls="--")
    ax.text(7, nivel + 0.35, "a água para na MESMA altura nas duas pontas", ha="center", fontsize=8,
            color=AGUA, fontweight="bold")
    ax.text(xa, ya - 0.45, "ponto de\npartida", ha="center", va="top", fontsize=7.5, color="white")
    ax.text(xb, yb - 0.4, "andar morro acima\nou abaixo até a água\nbater na marca",
            ha="center", va="top", fontsize=6.8, color="white")
    ax.text(0.2, -0.9, "1. Encha a mangueira transparente, sem bolhas.  2. Marque a mesma altura nas duas réguas.\n"
            "3. Ande com uma ponta até a água bater na marca: ali é o mesmo nível. Finque uma estaca.",
            fontsize=7.3, color=TEXTO, va="top")
    salvar(fig, "08_mangueira_de_nivel.png")


def fig_linhas_nivel():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.4))
    fig.suptitle("Linhas de plantio no morro", fontsize=12, fontweight="bold", color=VERDE, x=0.02, ha="left")
    for k, ax in enumerate(axs):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-0.2, 10.2)
        ax.set_ylim(-1.8, 10.5)
        ax.add_patch(Rectangle((0, 0), 10, 10, color="#EFE7D5"))
        for i in range(1, 10):
            yy = i + 0.6 * np.sin(np.linspace(0, 3, 50))
            ax.plot(np.linspace(0, 10, 50), yy, color="#BFAF8A", lw=0.7)
        ax.text(9.8, 9.6, "topo", ha="right", fontsize=7, color=CINZA)
        ax.text(9.8, 0.2, "baixada", ha="right", fontsize=7, color=CINZA)
        if k == 0:
            for i in range(1, 10, 1):
                xs = np.linspace(0.4, 9.6, 6)
                ys = i + 0.6 * np.sin(xs * 3 / 10)
                ax.scatter(xs, ys, s=22, color=FOLHA, zorder=4)
            seta(ax, (2, 6.5), (2, 5.5), cor=AGUA, lw=1.4)
            ax.text(5.4, -0.6, "CERTO: linhas acompanham\na curva de nível", ha="center", va="top", fontsize=8,
                    color=CERTO, fontweight="bold")
            ax.text(3.4, 6.0, "a água para\nem cada linha", fontsize=7, color=AGUA)
            selo(ax, 0.3, -1.25, True)
        else:
            for x in np.linspace(1, 9, 5):
                ax.scatter([x] * 6, np.linspace(0.8, 9.2, 6), s=22, color=FOLHA, zorder=4)
            for x in [1, 5, 9]:
                seta(ax, (x + 0.35, 9.0), (x + 0.35, 1.0), cor=AGUA, lw=1.6)
            ax.text(5.4, -0.6, "ERRADO: linhas morro abaixo\nviram valeta de enxurrada", ha="center", va="top",
                    fontsize=8, color=ERRO, fontweight="bold")
            selo(ax, 0.3, -1.25, False)
    salvar(fig, "09_linhas_em_nivel.png")


def fig_cova_plantio():
    fig, ax = nova(6.6, 3.8, "Cova e plantio em corte (vista de lado)")
    ax.set_xlim(0, 22)
    ax.set_ylim(-4.5, 6)

    def perfil(x0, tipo):
        ax.add_patch(Rectangle((x0, -4), 6.5, 4, color=SOLO))
        ax.add_patch(Rectangle((x0 + 2.25, -2.0), 2.0, 2.0, color=TERRA_CLARA, ec=SOLO_FUNDO, lw=0.8))
        cx = x0 + 3.25
        topo = {"certo": 0.0, "fundo": -0.8, "alto": 0.7}[tipo]
        ax.add_patch(Rectangle((cx - 0.45, topo - 1.4), 0.9, 1.4, color=SOLO_FUNDO))
        muda(ax, cx, topo, 2.8)
        if tipo == "certo":
            ax.add_patch(Polygon([[cx - 1.6, 0], [cx - 1.0, 0.35], [cx + 1.0, 0.35], [cx + 1.6, 0], [cx + 1.1, 0.12],
                                  [cx - 1.1, 0.12]], color=SOLO_FUNDO))
            for xx in np.linspace(cx - 1.4, cx - 0.35, 5).tolist() + np.linspace(cx + 0.35, cx + 1.4, 5).tolist():
                ax.add_patch(Ellipse((xx, 0.08), 0.35, 0.12, color=PALHA))
            cota(ax, (x0 + 2.25, -2.6), (x0 + 4.25, -2.6), "20 cm", desloc=(0, -0.45), cor="white", fs=7.5)
            cota(ax, (x0 + 1.7, -2.0), (x0 + 1.7, 0), "20 cm", desloc=(-0.75, 0), cor="white", fs=7.5)
            ax.text(cx, 4.4, "CERTO", ha="center", fontweight="bold", color=CERTO)
            ax.text(cx, -4.25, "torrão rente ao chão, bacia\ne palha longe do caule", ha="center", va="top",
                    fontsize=7.3)
            selo(ax, x0 + 5.9, 4.4, True, 0.4)
        elif tipo == "fundo":
            ax.text(cx, 4.4, "ERRADO", ha="center", fontweight="bold", color=ERRO)
            ax.text(cx, -4.25, "caule enterrado\n(apodrece o colo)", ha="center", va="top", fontsize=7.3)
            selo(ax, x0 + 5.9, 4.4, False, 0.4)
        else:
            ax.text(cx, 4.4, "ERRADO", ha="center", fontweight="bold", color=ERRO)
            ax.text(cx, -4.25, "torrão para fora\n(seca e tomba)", ha="center", va="top", fontsize=7.3)
            selo(ax, x0 + 5.9, 4.4, False, 0.4)

    perfil(0, "certo")
    perfil(7.5, "fundo")
    perfil(15, "alto")
    salvar(fig, "10_cova_e_altura_da_muda.png")


def fig_coroamento():
    fig, ax = nova(6.0, 3.6, "Coroamento: limpar só em volta da muda")
    ax.set_xlim(-1, 13)
    ax.set_ylim(-2.6, 5)
    rng = np.random.default_rng(3)
    xs = rng.uniform(-0.8, 12.8, 900)
    ys = rng.uniform(-1.3, 4.8, 900)
    for j, x in enumerate([2, 6, 10]):
        mask = (xs - x) ** 2 + (ys - 1.8) ** 2 > 1.0 ** 2
        xs, ys = xs[mask], ys[mask]
    ax.scatter(xs, ys, s=6, marker="|", color=VERDE_CLARO, alpha=0.9)
    for x in [2, 6, 10]:
        ax.add_patch(Circle((x, 1.8), 1.0, fc="#D8C3A0", ec=TERRA, lw=1, ls="--"))
        arvore_topo(ax, x, 1.8, r=0.22, cor=FOLHA)
    cota(ax, (6, 1.8), (7, 1.8), "50 cm", desloc=(0, 0.42), fs=7.5)
    ax.text(6, -1.9, "Círculo limpo de cerca de 1 m de diâmetro em volta de cada muda.\n"
            "Entre as linhas, o mato fica baixo, protegendo o chão do sol e da enxurrada. Não raspar tudo.",
            ha="center", fontsize=7.5)
    salvar(fig, "11_coroamento.png")


def fig_cerca():
    fig, ax = nova(6.2, 2.8, "Cerca de 4 fios em volta do talhão (estimativa)")
    ax.set_xlim(-0.5, 16.5)
    ax.set_ylim(-1.6, 5.2)
    ax.add_patch(Rectangle((-0.5, -0.5), 17, 0.5, color=SOLO))
    for x in [0, 4, 8, 12, 16]:
        ax.add_patch(Rectangle((x - 0.18, -0.4), 0.36, 4.2, color=TERRA))
    for x in [2, 6, 10, 14]:
        ax.add_patch(Rectangle((x - 0.08, -0.2), 0.16, 3.8, color=TERRA_CLARA))
    for y in [0.8, 1.7, 2.6, 3.5]:
        ax.plot([0, 16], [y, y], color="#4B5563", lw=1.1)
    ax.text(16.4, 2.15, "4 fios", fontsize=8, va="center")
    cota(ax, (0, -1.0), (4, -1.0), "distância entre mourões: a confirmar", desloc=(5.2, 0), fs=7.5)
    ax.text(8, 4.6, "Talhão de 3 ha (150 × 200 m) = 700 m de perímetro × 4 fios = 2.800 m de arame + perdas",
            ha="center", fontsize=7.5)
    salvar(fig, "12_cerca_4_fios.png")


def fig_carro_de_boi():
    fig = plt.figure(figsize=(6.4, 3.0))
    ax = fig.add_axes([0.0, 0.05, 0.38, 0.85])
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 7)
    ax.add_patch(Rectangle((1.2, 2.4), 6.2, 0.5, color=TERRA))
    ax.add_patch(Circle((2.6, 2.0), 1.1, fc="white", ec=TERRA, lw=3))
    ax.add_patch(Circle((6.0, 2.0), 1.1, fc="white", ec=TERRA, lw=3))
    for x in [2.0, 5.0]:
        ax.add_patch(Rectangle((x, 2.9), 2.2, 2.8, fc=AGUA, ec="#2C5F86", lw=1))
        ax.text(x + 1.1, 4.3, "240 L", ha="center", color="white", fontweight="bold", fontsize=8)
    ax.plot([7.4, 9.6], [2.65, 3.4], color=TERRA, lw=3)
    ax.text(5, 0.3, "2 tambores = 480 L por viagem", ha="center", fontsize=8, fontweight="bold")
    ax2 = fig.add_axes([0.48, 0.2, 0.5, 0.62])
    doses = ["1 L", "2 L", "3 L"]
    viagens = [11, 21, 32]
    ax2.bar(doses, viagens, color=[VERDE_CLARO, VERDE, TERRA])
    for i, v in enumerate(viagens):
        ax2.text(i, v + 0.6, f"{v} viagens", ha="center", fontsize=8)
    ax2.set_ylabel("Viagens por talhão")
    ax2.set_xlabel("Água por muda (exemplo, definir no campo)")
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.set_ylim(0, 37)
    ax2.set_title("Para regar as 5.000 mudas de um talhão", fontsize=8.5, color=CINZA, loc="left")
    salvar(fig, "13_agua_no_carro_de_boi.png")


def fig_corte_rebrota():
    fig, ax = nova(6.6, 3.3, "Colheita e rebrota do sabiá")
    ax.set_xlim(0, 20)
    ax.set_ylim(-1.8, 8)
    ax.add_patch(Rectangle((0, -0.6), 20, 0.6, color=SOLO))
    # árvore de 8 anos
    for dx in [-0.35, 0, 0.35]:
        ax.plot([2.5 + dx * 0.3, 2.5 + dx * 2.2], [0, 6], color=TERRA, lw=3)
    ax.add_patch(Ellipse((2.5, 6.5), 4.0, 2.2, color=VERDE_CLARO, alpha=0.9))
    ax.text(2.5, -1.0, "8 anos: várias hastes\nretas viram estacas e mourões", ha="center", va="top", fontsize=7.3)
    seta(ax, (5.0, 3), (6.6, 3), cor=TERRA, lw=1.6)
    ax.text(5.8, 3.4, "corte em\nout/nov", ha="center", fontsize=7, color=TERRA)
    # toco
    ax.add_patch(Rectangle((8.3, 0), 1.0, 0.8, color=TERRA))
    ax.add_patch(Ellipse((8.8, 0.8), 1.0, 0.3, color=TERRA_CLARA))
    ax.text(8.8, -1.0, "toco\n(altura: a confirmar\ncom o técnico)", ha="center", va="top", fontsize=7.3)
    seta(ax, (10.3, 3), (11.9, 3), cor=TERRA, lw=1.6)
    ax.text(11.1, 3.4, "7 dias", ha="center", fontsize=7, color=TERRA)
    # muitos brotos
    ax.add_patch(Rectangle((13.3, 0), 1.0, 0.8, color=TERRA))
    for ang in np.linspace(-50, 50, 13):
        r = np.radians(ang)
        ax.plot([13.8, 13.8 + 2.2 * np.sin(r)], [0.8, 0.8 + 2.2 * np.cos(r)], color=FOLHA, lw=1.3)
    ax.text(13.8, -1.0, "mais de 12 brotos", ha="center", va="top", fontsize=7.3)
    seta(ax, (15.6, 3), (16.6, 3), cor=TERRA, lw=1.6)
    # 3 a 6 brotos
    ax.add_patch(Rectangle((17.8, 0), 1.0, 0.8, color=TERRA))
    for ang in [-25, -8, 8, 25]:
        r = np.radians(ang)
        ax.plot([18.3, 18.3 + 3.6 * np.sin(r)], [0.8, 0.8 + 3.6 * np.cos(r)], color=FOLHA, lw=2.4)
    ax.text(18.3, -1.0, "deixar de 3 a 6\nos mais retos", ha="center", va="top", fontsize=7.3, color=CERTO,
            fontweight="bold")
    salvar(fig, "14_corte_e_rebrota.png")


def fig_medicao():
    fig, ax = nova(5.6, 3.6, "Como medir as plantas")
    ax.set_xlim(0, 14)
    ax.set_ylim(-1.2, 9)
    ax.add_patch(Rectangle((0, -0.5), 14, 0.5, color=SOLO))
    # altura
    ax.plot([3, 3], [0, 6.5], color=TERRA, lw=4)
    ax.add_patch(Ellipse((3, 7.0), 3.0, 1.8, color=VERDE_CLARO))
    ax.plot([1.0, 1.0], [0, 7.9], color=CINZA, lw=2)
    for k in range(0, 8):
        ax.plot([0.85, 1.15], [k, k], color=CINZA, lw=1)
    cota(ax, (0.4, 0), (0.4, 7.9), "altura\n(chão até\na ponta)", desloc=(-0.05, 0), fs=7)
    ax.text(3, -0.9, "Altura: régua ou vara em pé,\nsem esticar os galhos", ha="center", va="top", fontsize=7.3)
    # CAP
    ax.plot([10, 10], [0, 7], color=TERRA, lw=7)
    ax.add_patch(Ellipse((10, 7.4), 3.0, 1.8, color=VERDE_CLARO))
    ax.add_patch(Ellipse((10, 2.6), 0.9, 0.3, fill=False, ec=ERRO, lw=2))
    cota(ax, (12.2, 0), (12.2, 2.6), "1,30 m", desloc=(0.75, 0), fs=7.5)
    ax.text(10, -0.9, "Fita em volta do tronco a 1,30 m.\nCAP (cm) ÷ 3,14 = diâmetro (cm)", ha="center",
            va="top", fontsize=7.3)
    salvar(fig, "15_como_medir_as_plantas.png")


def main():
    print("Gerando ilustrações em", PASTA)
    fig_calendario()
    fig_escalonamento()
    fig_mapa_esquema()
    fig_quebra_dormencia()
    fig_viveiro()
    fig_muda_pronta()
    fig_espacamento()
    fig_mangueira_nivel()
    fig_linhas_nivel()
    fig_cova_plantio()
    fig_coroamento()
    fig_cerca()
    fig_carro_de_boi()
    fig_corte_rebrota()
    fig_medicao()


if __name__ == "__main__":
    main()
