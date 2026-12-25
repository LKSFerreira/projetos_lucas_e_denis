"""Desenha uma prancha técnica (moldura, cotas, chamadas, tabelas e carimbo) sobre as fotos 3D.

A prancha é uma página HTML com SVG, fotografada pelo Edge. Tamanho final: 2400 x 1600 pixels.
"""

from __future__ import annotations

import html
import json
import math
import os
import subprocess
from pathlib import Path

L, A = 2400, 1600
TINTA, SUAVE, LINHA = "#1D2733", "#55616E", "#27303B"
VERDE, LARANJA, PAPEL, AZUL = "#2F6B3C", "#E2540A", "#F7F4EC", "#0F74DB"
COTA = "#1D2733"
EDGE = next((p for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                         r"C:\Program Files\Google\Chrome\Application\chrome.exe") if os.path.exists(p)), None)

ESTILO = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:%(L)dpx;height:%(A)dpx;overflow:hidden;background:%(PAPEL)s}
body{font-family:Bahnschrift,'DIN Alternate','Segoe UI',sans-serif;color:%(TINTA)s;position:relative;
 font-variant-numeric:tabular-nums}
.grade{position:absolute;inset:0;background-image:
 linear-gradient(rgba(47,107,60,.055) 1px,transparent 1px),linear-gradient(90deg,rgba(47,107,60,.055) 1px,transparent 1px),
 linear-gradient(rgba(47,107,60,.10) 1px,transparent 1px),linear-gradient(90deg,rgba(47,107,60,.10) 1px,transparent 1px);
 background-size:40px 40px,40px 40px,200px 200px,200px 200px}
.moldura{position:absolute;inset:26px;border:3px solid %(LINHA)s;pointer-events:none}
.moldura::after{content:'';position:absolute;inset:7px;border:1px solid rgba(39,48,59,.45)}
.abs{position:absolute}
svg{position:absolute;inset:0;overflow:visible}
.sobre{font-size:25px;letter-spacing:6px;color:%(VERDE)s;font-weight:600;font-stretch:85%%}
.titulo{font-size:84px;line-height:.98;font-weight:700;font-stretch:80%%;letter-spacing:-.5px}
.sub{font-size:33px;line-height:1.25;color:%(SUAVE)s;font-weight:350}
.quadro{position:absolute;background:rgba(255,255,255,.90);border:1.5px solid rgba(39,48,59,.55);border-radius:4px;overflow:hidden}
.quadro h3{font-size:27px;font-weight:650;letter-spacing:1.5px;font-stretch:85%%;color:#fff;background:%(LINHA)s;
 padding:9px 18px 8px;text-transform:uppercase}
table{border-collapse:collapse;width:100%%}
td,th{padding:7px 18px;font-size:27px;line-height:1.16;border-top:1px solid rgba(39,48,59,.16);vertical-align:middle;text-align:left}
tr:first-child td,tr:first-child th{border-top:none}
th{font-size:22px;font-weight:600;color:%(SUAVE)s;letter-spacing:.4px;line-height:1.1}
td.r{text-align:right;font-weight:650}
td.c,th.c{text-align:center}
tr.destaque td{background:rgba(226,84,10,.14);font-weight:650}
.carimbo{position:absolute;right:36px;bottom:36px;height:96px;display:flex;background:#fff;border:2px solid %(LINHA)s}
.carimbo>div{padding:12px 22px 8px;border-left:1.5px solid rgba(39,48,59,.55);display:flex;flex-direction:column;justify-content:center}
.carimbo>div:first-child{border-left:none;background:%(VERDE)s;color:#fff}
.carimbo small{font-size:17px;letter-spacing:1.6px;color:%(SUAVE)s;text-transform:uppercase}
.carimbo div:first-child small{color:rgba(255,255,255,.8)}
.carimbo b{font-size:28px;font-weight:650;line-height:1.15;white-space:nowrap}
.cham{position:absolute;line-height:1.14}
.cham b{font-size:30px;font-weight:650;display:block}
.cham span{font-size:25px;color:%(SUAVE)s;display:block;margin-top:2px}
.nota{font-size:23px;color:%(SUAVE)s;line-height:1.3}
.faixa{position:absolute;font-size:27px;font-weight:650;letter-spacing:1.5px;font-stretch:85%%;color:#fff;background:%(LINHA)s;
 padding:8px 18px 7px;text-transform:uppercase;white-space:nowrap;border-radius:3px}
.passo b{font-size:32px;font-weight:700;display:block;line-height:1.08}
.passo span{font-size:26px;color:%(SUAVE)s;display:block;margin-top:6px;line-height:1.2}
.cor{display:inline-block;width:30px;height:30px;border-radius:15px;vertical-align:-6px;margin-right:14px}
.num{display:inline-block;font-style:normal;width:46px;height:46px;border-radius:23px;background:%(LINHA)s;color:#fff;font-size:29px;font-weight:700;
 text-align:center;line-height:48px;margin-right:12px;vertical-align:middle}
"""


class Prancha:
    def __init__(self, numero, total, titulo, sub, fotos, sobre="PROJETO AGRICULTOVER", larg_titulo=1600, curto=None):
        self.n, self.total, self.titulo = numero, total, titulo
        self.curto = curto or titulo.replace("<br>", " ")
        self.fotos = Path(fotos)
        self.h, self.s = [], []
        self.h.append("<div class='grade'></div>")
        self.h.append(f"<div class='abs' style='left:74px;top:66px;width:{larg_titulo}px'><div class='sobre'>{sobre}</div>"
                      f"<div class='titulo' style='margin-top:6px'>{titulo}</div>"
                      f"<div class='sub' style='margin-top:10px'>{sub}</div></div>")

    # ---- fotos
    def foto(self, nome, x, y, larg, opac=1.0, filtro=None, recorte=None, moldura=False, fundo=None, frente=False, some=False):
        """Coloca a foto e devolve uma função que diz onde cada peça caiu na página.

        recorte=(esquerda, topo, direita, base) em fração da foto. A foto recortada continua com a mesma escala.
        """
        d = json.loads((self.fotos / f"{nome}.json").read_text(encoding="utf-8"))
        k = larg / d["largura"]
        alt = d["altura"] * k
        e, t, r, b = recorte or (0, 0, 0, 0)
        cx = "border:1.5px solid rgba(39,48,59,.55);border-radius:4px;" if moldura else ""
        cx += f"background:{fundo};" if fundo else ""
        est = f"position:absolute;left:{-e * larg:.1f}px;top:{-t * alt:.1f}px;width:{larg}px;height:{alt:.1f}px;opacity:{opac};"
        est += f"filter:{filtro};" if filtro else ""
        if some:                                  # a sombra do chão some aos poucos nas bordas da foto
            est += ("-webkit-mask-image:linear-gradient(to right,transparent 0,#000 16%,#000 84%,transparent 100%),linear-gradient(to bottom,#000 87%,transparent 99%);"
                    "-webkit-mask-composite:source-in;mask-composite:intersect;")
        self.h.append(f"<div class='{'afrente' if frente else 'foto'} abs' style='left:{x + e * larg:.1f}px;top:{y + t * alt:.1f}px;"
                      f"width:{larg * (1 - e - r):.1f}px;height:{alt * (1 - t - b):.1f}px;overflow:hidden;{cx}'>"
                      f"<img style='{est}' src='{(self.fotos / (nome + '.png')).as_uri()}'></div>")
        pts = d["pontos"]

        def onde(p, dx=0, dy=0):
            a = pts[p] if isinstance(p, str) else p
            return (x + a[0] * k + dx, y + a[1] * k + dy)

        onde.k, onde.pts, onde.x, onde.y, onde.larg, onde.alt = k, pts, x, y, larg, alt
        return onde

    # ---- traços
    def linha(self, pts, cor=LINHA, esp=2.0, trac=None, ini=None, fim=None, fecha=False, enche="none", opac=1, halo=0):
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + ("Z" if fecha else "")
        self._caminho(d, cor, esp, trac, ini, fim, enche, opac, halo)

    def curva(self, pts, cor=LARANJA, esp=5, trac=None, ini=None, fim=None, opac=1, halo=5):
        """Curva suave que passa por todos os pontos."""
        n = len(pts)
        d = f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
        for i in range(n - 1):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n - 1)]
            c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
            c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
            d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
        self._caminho(d, cor, esp, trac, ini, fim, "none", opac, halo)

    def _caminho(self, d, cor, esp, trac, ini, fim, enche, opac, halo):
        base = "stroke-linejoin='round' stroke-linecap='round'"
        if halo:
            self.s.append(f"<path d='{d}' fill='none' stroke='#fff' stroke-width='{esp + 2 * halo}' opacity='{.75 * opac}' {base}/>")
        self.s.append(f"<path d='{d}' fill='{enche}' stroke='{cor}' stroke-width='{esp}' opacity='{opac}' {base}"
                      + (f" stroke-dasharray='{trac}'" if trac else "")
                      + (f" marker-start='url(#{ini})'" if ini else "") + (f" marker-end='url(#{fim})'" if fim else "") + "/>")

    def circulo(self, c, r, cor=LINHA, esp=2.0, enche="none", trac=None, opac=1):
        self.s.append(f"<circle cx='{c[0]:.1f}' cy='{c[1]:.1f}' r='{r:.1f}' fill='{enche}' stroke='{cor}' stroke-width='{esp}' "
                      f"opacity='{opac}'" + (f" stroke-dasharray='{trac}'" if trac else "") + "/>")

    def arco(self, c, r, a0, a1, cor=LARANJA, esp=3, trac=None, ini=None, fim=None, opac=1, halo=0, enche="none"):
        """Arco em graus, no sentido anti-horário, com 0 à direita e 90 para cima."""
        p = [(c[0] + r * math.cos(math.radians(a)), c[1] - r * math.sin(math.radians(a))) for a in (a0, a1)]
        grande = 1 if abs(a1 - a0) > 180 else 0
        gira = 0 if a1 > a0 else 1
        d = f"M{p[0][0]:.1f},{p[0][1]:.1f} A{r:.1f},{r:.1f} 0 {grande} {gira} {p[1][0]:.1f},{p[1][1]:.1f}"
        self._caminho(d, cor, esp, trac, ini, fim, enche, opac, halo)

    def texto(self, x, y, t, tam=27, cor=TINTA, peso=600, alinha="center", fundo=True, larg=None, giro=0, classe="",
              est=""):
        tx = {"center": "-50%", "left": "0", "right": "-100%"}[alinha]
        bg = "background:rgba(247,244,236,.93);padding:1px 9px;border-radius:4px;" if fundo is True else (
            f"background:{fundo};padding:3px 12px;border-radius:4px;" if fundo else "")
        w = f"width:{larg}px;white-space:normal;" if larg else "white-space:nowrap;"
        self.h.append(f"<div class='abs {classe}' style='left:{x:.1f}px;top:{y:.1f}px;transform:translate({tx},-50%) "
                      f"rotate({giro:.2f}deg);font-size:{tam}px;color:{cor};font-weight:{peso};text-align:{alinha};"
                      f"line-height:1.18;{bg}{w}{est}'>{t}</div>")

    def cota(self, p, q, t, desl=0, cor=COTA, tam=29, ext=True, giro=None, esp=2.2, afasta=0, fundo=True, onde=0.5, halo=0):
        """Linha de cota entre p e q, afastada 'desl' pixels na perpendicular."""
        dx, dy = q[0] - p[0], q[1] - p[1]
        c = math.hypot(dx, dy)
        nx, ny = -dy / c, dx / c
        a, b = (p[0] + nx * desl, p[1] + ny * desl), (q[0] + nx * desl, q[1] + ny * desl)
        if ext and desl:
            s = math.copysign(12, desl)
            for u, v in ((p, a), (q, b)):
                self.linha([(u[0] + nx * s * 0.6, u[1] + ny * s * 0.6), (v[0] + nx * s, v[1] + ny * s)], cor, 1.3, opac=.75)
        self.linha([a, b], cor, esp, ini="ca", fim="cb", halo=halo)
        if not t:
            return
        ang = math.degrees(math.atan2(dy, dx)) if giro is None else giro
        if ang > 90 or ang <= -90:
            ang += 180
        self.texto(a[0] + (b[0] - a[0]) * onde + nx * afasta, a[1] + (b[1] - a[1]) * onde + ny * afasta, t, tam, cor, 650, giro=ang,
                   fundo=fundo)

    def bolha(self, n, c, r=25, cor=LINHA):
        self.s.append(f"<circle cx='{c[0]:.1f}' cy='{c[1]:.1f}' r='{r}' fill='{cor}' stroke='#fff' stroke-width='3'/>"
                      f"<text x='{c[0]:.1f}' y='{c[1] + 10:.1f}' font-size='29' font-weight='700' fill='#fff' "
                      f"text-anchor='middle'>{n}</text>")

    def chamada(self, n, alvo, pos, tit, desc="", lado="d", larg=430, joelho=None, cor=LINHA, fundo=False):
        """Bolha numerada com linha até a peça. lado: 'd' texto à direita da bolha, 'e' à esquerda."""
        pts = [pos] + ([joelho] if joelho else []) + [alvo]
        self.linha(pts, LINHA, 2.2, halo=2.5)
        self.circulo(alvo, 7, "#fff", 2.4, LINHA)
        self.bolha(n, pos, cor=cor)
        if lado == "d":
            est = f"left:{pos[0] + 38}px;top:{pos[1] - 19}px;width:{larg}px"
        else:
            est = f"left:{pos[0] - 38 - larg}px;top:{pos[1] - 19}px;width:{larg}px;text-align:right"
        if fundo:
            est += ";background:rgba(247,244,236,.93);border-radius:4px;padding:2px 10px 4px;margin-left:-4px"
        self.h.append(f"<div class='cham' style='{est}'><b>{tit}</b>" + (f"<span>{desc}</span>" if desc else "") + "</div>")

    def quadro(self, x, y, larg, tit, linhas, destaque=(), tam=None, cabeca=None, centro=False, nowrap=True, aperta=None):
        """Tabela com título. A primeira coluna é o nome e as outras são valores."""
        t = (f"font-size:{tam}px;" if tam else "") + (f"padding-top:{aperta}px;padding-bottom:{aperta}px;" if aperta else "")
        nw = "white-space:nowrap;" if nowrap else ""
        corpo = ""
        if cabeca:
            corpo += "<tr>" + "".join(f"<th class='{'c' if centro and j else ''}'>{c}</th>" for j, c in enumerate(cabeca)) + "</tr>"
        for i, l in enumerate(linhas):
            corpo += f"<tr{' class=destaque' if i in destaque else ''}>" + "".join(
                f"<td style='{t}{nw if j else ''}' class='{('c' if centro else 'r') if j else ''}'>{c}</td>" for j, c in enumerate(l)) + "</tr>"
        self.h.append(f"<div class='quadro' style='left:{x}px;top:{y}px;width:{larg}px'><h3>{tit}</h3><table>{corpo}</table></div>")

    def caixa(self, x, y, larg, alt, conteudo="", est=""):
        self.h.append(f"<div class='quadro' style='left:{x}px;top:{y}px;width:{larg}px;height:{alt}px;{est}'>{conteudo}</div>")

    def faixa(self, x, y, t):
        self.h.append(f"<div class='faixa' style='left:{x}px;top:{y}px'>{t}</div>")

    def bruto(self, codigo):
        self.h.append(codigo)

    # ---- fechamento
    def salvar(self, destino, pasta_tmp, nota="Medidas em metros. São metas do projeto, a confirmar em teste.", larg_nota=1100):
        curto = html.escape(self.curto)
        self.h.append(f"<div class='carimbo'><div><small>Prancha</small><b>{self.n:02d} / {self.total:02d}</b></div>"
                      f"<div><small>Título</small><b>{curto}</b></div>"
                      f"<div><small>Autoria</small><b>Lucas e Denis</b></div>"
                      f"<div><small>Revisão</small><b>0.6 • 25/12/2026</b></div></div>")
        self.h.append(f"<div class='abs nota' style='left:74px;bottom:58px;width:{larg_nota}px'>{nota}</div>")
        marcas = "".join(
            f"<marker id='{i}' viewBox='0 0 12 12' refX='{rx}' refY='6' markerWidth='{t}' markerHeight='{t}' orient='auto' "
            f"markerUnits='userSpaceOnUse'><path d='{d}' fill='{c}'/></marker>"
            for i, rx, t, d, c in (("ca", 0.5, 17, "M0,6 L12,1.8 L12,10.2Z", COTA), ("cb", 11.5, 17, "M12,6 L0,1.8 L0,10.2Z", COTA),
                                   ("la", 3.5, 34, "M0,6 L12,0.6 L12,11.4Z", LARANJA), ("lb", 8.5, 34, "M12,6 L0,0.6 L0,11.4Z", LARANJA)))
        atras = ("<div class='grade'", "<div class='foto")
        doc = (f"<!doctype html><html lang='pt-BR'><meta charset='utf-8'><style>{ESTILO % globals()}</style><body>"
               + "\n".join(x for x in self.h if x.startswith(atras))
               + f"<svg width='{L}' height='{A}' font-family='Bahnschrift'><defs>{marcas}</defs>" + "\n".join(self.s) + "</svg>"
               + "\n".join(x for x in self.h if not x.startswith(atras))
               + "<div class='moldura'></div></body></html>")
        nome = Path(destino).stem
        tmp = Path(pasta_tmp)
        tmp.mkdir(parents=True, exist_ok=True)
        pag, bruta = tmp / (nome + ".html"), tmp / (nome + "_bruta.png")
        pag.write_text(doc, encoding="utf-8")
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--disable-lcd-text", "--force-device-scale-factor=1",
                        "--allow-file-access-from-files", f"--user-data-dir={tmp / ('edge_' + nome)}", f"--window-size={L},{A + 240}",
                        "--virtual-time-budget=4000", f"--screenshot={bruta}", pag.as_uri()], check=True, capture_output=True, timeout=90)
        from PIL import Image
        im = Image.open(bruta).convert("RGB").crop((0, 0, L, A))
        im.save(destino, optimize=True)
        print("  ", Path(destino).name, f"{os.path.getsize(destino) / 1e6:.1f} MB")
