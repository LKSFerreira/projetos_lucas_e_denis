"""Exporta um projeto em Markdown para um .docx estilizado.

Uso:
    .venv/Scripts/python .agents/skills/exportar_docx/scripts/exportar_docx.py <pasta_ou_arquivo.md> [opções]

Opções:
    --saida CAMINHO      Arquivo .docx de saída (padrão: exportacoes/<nome>.docx)
    --titulo TEXTO       Título da capa (padrão: primeiro título "# " encontrado)
    --subtitulo TEXTO    Linha abaixo do título (padrão: "Sítio Mamoeiro • Caetité, Bahia")
    --sem-sumario        Não gera o sumário automático
    --sem-capa           Não gera a capa

Fluxo: junta os .md na ordem dos prefixos (00_, 01_...), renderiza diagramas
Mermaid como imagem (se o Node estiver disponível), converte com Pandoc usando
o modelo visual e aplica o acabamento com python-docx.
"""

from __future__ import annotations

import argparse
import datetime as dt
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).parent))
from estilo import PALETA, FONTE_CORPO, FONTE_TITULO, garantir_modelo  # noqa: E402

RAIZ_REPO = Path(__file__).resolve().parents[4]
QUEBRA_PAGINA = '\n\n```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'


# ---------------------------------------------------------------- leitura

def coletar_arquivos(alvo: Path) -> list[Path]:
    if alvo.is_file():
        return [alvo]
    arquivos = sorted(p for p in alvo.glob("*.md") if not p.name.lower().startswith("readme"))
    if not arquivos:
        sys.exit(f"Nenhum arquivo .md encontrado em {alvo}")
    return arquivos


def remover_front_matter(texto: str) -> str:
    return re.sub(r"\A---\n.*?\n---\n", "", texto, flags=re.S)


def ajustar_links_internos(texto: str, titulos: dict[str, str]) -> str:
    """Links para outros .md do mesmo projeto viram texto em negrito (no .docx tudo está junto).

    Quando o rótulo do link é o próprio nome do arquivo, ele é trocado pelo título da seção,
    porque o leitor do .docx não vê arquivos, vê capítulos.
    """

    def troca(m: re.Match) -> str:
        rotulo, destino = m.group(1), m.group(2)
        arquivo = destino.split("#")[0]
        if arquivo in titulos:
            if rotulo.strip("`") == arquivo:
                rotulo = titulos[arquivo]
            return f"**{rotulo}**"
        return m.group(0)

    return re.sub(r"\[([^\]]+)\]\(([^)\s]+\.md(?:#[^)]*)?)\)", troca, texto)


def primeiro_titulo(texto: str) -> str | None:
    m = re.search(r"^# (.+)$", texto, flags=re.M)
    return m.group(1).strip() if m else None


# ---------------------------------------------------------------- mermaid

def renderizar_mermaid(texto: str, pasta_tmp: Path) -> str:
    blocos = list(re.finditer(r"```mermaid\n(.*?)```", texto, flags=re.S))
    if not blocos:
        return texto
    npx = shutil.which("npx")
    navegador = localizar_navegador()
    for i, bloco in reversed(list(enumerate(blocos))):
        png = pasta_tmp / f"diagrama_{i}.png"
        ok = False
        if npx and navegador:
            entrada = pasta_tmp / f"diagrama_{i}.mmd"
            entrada.write_text(bloco.group(1), encoding="utf-8")
            cfg = pasta_tmp / "puppeteer.json"
            cfg.write_text('{"executablePath": "%s"}' % navegador.replace("\\", "/"), encoding="utf-8")
            cmd = [npx, "-y", "@mermaid-js/mermaid-cli@11", "-i", str(entrada), "-o", str(png),
                   "-p", str(cfg), "-s", "3", "-b", "white"]
            env = {**__import__("os").environ, "PUPPETEER_SKIP_DOWNLOAD": "1"}
            try:
                subprocess.run(cmd, check=True, capture_output=True, timeout=180, env=env)
                ok = png.exists()
            except (subprocess.SubprocessError, OSError) as erro:
                print(f"  aviso: diagrama {i + 1} não renderizado ({erro.__class__.__name__})")
        if ok:
            novo = f"\n![]({png.as_posix()}){{width=16cm}}\n"
        else:
            novo = "\n> **Diagrama:** abra a versão Markdown do projeto para ver este fluxograma.\n"
        texto = texto[: bloco.start()] + novo + texto[bloco.end():]
    return texto


def localizar_navegador() -> str | None:
    candidatos = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        "/usr/bin/chromium", "/usr/bin/google-chrome",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    ]
    return next((c for c in candidatos if Path(c).exists()), None)


# ---------------------------------------------------------------- acabamento

def sombrear(celula, cor_hex: str) -> None:
    tc_pr = celula._tc.get_or_add_tcPr()
    for antigo in tc_pr.findall(qn("w:shd")):
        tc_pr.remove(antigo)
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), cor_hex)
    tc_pr.append(shd)


def margens_celula(celula, cm: float = 0.15) -> None:
    tc_pr = celula._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for lado in ("top", "bottom", "start", "end"):
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:w"), str(int(cm * 567)))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tc_pr.append(mar)


def bordas_tabela(tabela) -> None:
    tbl_pr = tabela._tbl.tblPr
    bordas = OxmlElement("w:tblBorders")
    for lado in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{lado}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), PALETA["borda"])
        bordas.append(el)
    tbl_pr.append(bordas)
    largura = OxmlElement("w:tblW")
    largura.set(qn("w:w"), "5000")
    largura.set(qn("w:type"), "pct")
    for antigo in tbl_pr.findall(qn("w:tblW")):
        tbl_pr.remove(antigo)
    tbl_pr.append(largura)


def repetir_cabecalho(linha) -> None:
    tr_pr = linha._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)
    nao_quebrar = OxmlElement("w:cantSplit")
    tr_pr.append(nao_quebrar)


def estilizar_tabelas(doc: Document) -> None:
    for tabela in doc.tables:
        tabela.alignment = WD_TABLE_ALIGNMENT.CENTER
        bordas_tabela(tabela)
        for i, linha in enumerate(tabela.rows):
            if i == 0:
                repetir_cabecalho(linha)
            for celula in linha.cells:
                margens_celula(celula)
                if i == 0:
                    sombrear(celula, PALETA["verde"])
                elif i % 2 == 0:
                    sombrear(celula, PALETA["areia"])
                for par in celula.paragraphs:
                    par.paragraph_format.space_before = Pt(1)
                    par.paragraph_format.space_after = Pt(1)
                    for run in par.runs:
                        run.font.size = Pt(9.5)
                        if i == 0:
                            run.font.bold = True
                            run.font.color.rgb = RGBColor.from_string("FFFFFF")


def estilizar_citacoes(doc: Document) -> None:
    """Parágrafos de citação (Block Text) viram caixa com barra lateral e fundo claro."""
    for par in doc.paragraphs:
        if par.style.name not in ("Block Text", "Texto em Bloco"):
            continue
        p_pr = par._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:fill"), PALETA["destaque_fundo"])
        p_pr.append(shd)
        bdr = OxmlElement("w:pBdr")
        esq = OxmlElement("w:left")
        esq.set(qn("w:val"), "single")
        esq.set(qn("w:sz"), "24")
        esq.set(qn("w:space"), "8")
        esq.set(qn("w:color"), PALETA["terra"])
        bdr.append(esq)
        p_pr.append(bdr)


def campo(par, instrucao: str) -> None:
    for tipo, texto in (("begin", None), (None, instrucao), ("separate", None), ("end", None)):
        run = par.add_run()
        if tipo:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tipo)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = texto
        run._r.append(el)
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor.from_string(PALETA["cinza"])


def cabecalho_rodape(doc: Document, titulo: str) -> None:
    for secao in doc.sections:
        secao.different_first_page_header_footer = True
        cab = secao.header.paragraphs[0]
        cab.text = ""
        r = cab.add_run(titulo)
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor.from_string(PALETA["cinza"])
        cab.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rod = secao.footer.paragraphs[0]
        rod.text = ""
        rod.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = rod.add_run("Lucas e Denis  •  página ")
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor.from_string(PALETA["cinza"])
        campo(rod, "PAGE")
        r = rod.add_run(" de ")
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor.from_string(PALETA["cinza"])
        campo(rod, "NUMPAGES")


def inserir_capa(doc: Document, titulo: str, subtitulo: str) -> None:
    corpo = doc.element.body
    primeiro = corpo[0]
    paragrafos = []

    def novo(texto="", tamanho=11, cor=PALETA["texto"], negrito=False, fonte=FONTE_CORPO,
             antes=0, depois=6, alinhamento=WD_ALIGN_PARAGRAPH.LEFT):
        par = doc.add_paragraph()
        par.alignment = alinhamento
        par.paragraph_format.space_before = Pt(antes)
        par.paragraph_format.space_after = Pt(depois)
        if texto:
            run = par.add_run(texto)
            run.font.size = Pt(tamanho)
            run.font.bold = negrito
            run.font.name = fonte
            run.font.color.rgb = RGBColor.from_string(cor)
        paragrafos.append(par)
        return par

    faixa = novo(antes=120, depois=0)
    p_pr = faixa._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    topo = OxmlElement("w:top")
    for k, v in (("val", "single"), ("sz", "36"), ("space", "1"), ("color", PALETA["verde"])):
        topo.set(qn(f"w:{k}"), v)
    bdr.append(topo)
    p_pr.append(bdr)
    novo("PROJETO", 11, PALETA["terra"], True, antes=6, depois=4)
    novo(titulo, 30, PALETA["verde"], True, FONTE_TITULO, depois=14)
    novo(subtitulo, 13, PALETA["cinza"], depois=200)
    novo("Lucas e Denis", 12, PALETA["texto"], True, depois=2)
    novo(f"Gerado em {dt.date.today().strftime('%d/%m/%Y')}", 10, PALETA["cinza"], depois=2)
    novo("Documento gerado a partir da versão oficial em Markdown.", 9, PALETA["cinza"])
    quebra = paragrafos[-1].add_run()
    quebra.add_break(WD_BREAK.PAGE)

    for par in paragrafos:
        primeiro.addprevious(par._p)


def titulo_sumario(doc: Document) -> None:
    for par in doc.paragraphs:
        if par.style.name in ("TOC Heading", "Título do Sumário"):
            for run in par.runs:
                run.font.color.rgb = RGBColor.from_string(PALETA["verde"])


def margens(doc: Document) -> None:
    for secao in doc.sections:
        secao.top_margin = Cm(2.2)
        secao.bottom_margin = Cm(2.0)
        secao.left_margin = Cm(2.2)
        secao.right_margin = Cm(2.2)


def idioma_portugues(doc: Document) -> None:
    """Define pt-BR como idioma padrão (corretor ortográfico do Word)."""
    padroes = doc.styles.element.find(qn("w:docDefaults"))
    rpr_default = padroes.find(qn("w:rPrDefault"))
    if rpr_default is None:
        rpr_default = OxmlElement("w:rPrDefault")
        padroes.insert(0, rpr_default)
    rpr = rpr_default.find(qn("w:rPr"))
    if rpr is None:
        rpr = OxmlElement("w:rPr")
        rpr_default.append(rpr)
    for antigo in rpr.findall(qn("w:lang")):
        rpr.remove(antigo)
    lang = OxmlElement("w:lang")
    for k in ("val", "eastAsia", "bidi"):
        lang.set(qn(f"w:{k}"), "pt-BR")
    rpr.append(lang)


def atualizar_campos_ao_abrir(doc: Document) -> None:
    """Pede ao Word para atualizar sumário e numeração ao abrir."""
    cfg = doc.settings.element
    el = OxmlElement("w:updateFields")
    el.set(qn("w:val"), "true")
    cfg.append(el)


# ---------------------------------------------------------------- principal

def main() -> None:
    ap = argparse.ArgumentParser(description="Exporta Markdown para .docx estilizado.")
    ap.add_argument("alvo")
    ap.add_argument("--saida")
    ap.add_argument("--titulo")
    ap.add_argument("--subtitulo", default="Sítio Mamoeiro • Caetité, Bahia")
    ap.add_argument("--sem-sumario", action="store_true")
    ap.add_argument("--sem-capa", action="store_true")
    args = ap.parse_args()

    alvo = Path(args.alvo).resolve()
    arquivos = coletar_arquivos(alvo)
    textos = {p.name: remover_front_matter(p.read_text(encoding="utf-8")) for p in arquivos}
    titulos = {nome: (primeiro_titulo(texto) or nome).split("|")[0].strip() for nome, texto in textos.items()}

    partes = [ajustar_links_internos(texto, titulos) for texto in textos.values()]
    markdown = QUEBRA_PAGINA.join(partes)

    titulo = args.titulo or primeiro_titulo(markdown) or alvo.stem.replace("_", " ").capitalize()
    titulo_curto = titulo.split("|")[0].strip()

    saida = Path(args.saida) if args.saida else RAIZ_REPO / "exportacoes" / f"{alvo.stem}.docx"
    saida.parent.mkdir(parents=True, exist_ok=True)
    modelo = garantir_modelo()

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        markdown = renderizar_mermaid(markdown, tmp)
        extras = ["--reference-doc", str(modelo), "--resource-path", str(alvo if alvo.is_dir() else alvo.parent),
                  "-M", "lang=pt-BR"]
        if not args.sem_sumario:
            extras += ["--toc", "--toc-depth=2", "-M", "toc-title=Sumário"]
        bruto = tmp / "bruto.docx"
        pypandoc.convert_text(markdown, "docx", format="markdown+pipe_tables+task_lists+lists_without_preceding_blankline-smart",
                              outputfile=str(bruto), extra_args=extras)

        doc = Document(str(bruto))
        margens(doc)
        estilizar_tabelas(doc)
        estilizar_citacoes(doc)
        titulo_sumario(doc)
        if not args.sem_capa:
            inserir_capa(doc, titulo_curto, args.subtitulo)
        cabecalho_rodape(doc, titulo_curto)
        idioma_portugues(doc)
        atualizar_campos_ao_abrir(doc)
        doc.save(str(saida))

    print(f"Gerado: {saida}")


if __name__ == "__main__":
    main()
