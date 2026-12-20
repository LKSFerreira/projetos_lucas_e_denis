"""Identidade visual padrão dos documentos exportados (modelo de referência do Pandoc).

O modelo é gerado a partir do padrão do Pandoc e restilizado aqui, para que
qualquer ajuste visual fique em código versionado, não em um binário editado à mão.
"""

from __future__ import annotations

from pathlib import Path

import pypandoc
from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.shared import Pt, RGBColor

PALETA = {
    "verde": "2F5D3A",          # títulos, cabeçalho de tabelas
    "verde_claro": "5B8C5A",    # subtítulos
    "terra": "8C5A2B",          # destaques e barra das citações
    "areia": "F4EFE6",          # linhas alternadas das tabelas
    "destaque_fundo": "FAF6EE", # fundo das citações
    "texto": "1F2933",
    "cinza": "6B7280",
    "borda": "D6CFC2",
    "link": "2B6CB0",
}
FONTE_CORPO = "Calibri"
FONTE_TITULO = "Georgia"

PASTA_RECURSOS = Path(__file__).resolve().parent.parent / "resources"
MODELO = PASTA_RECURSOS / "modelo_padrao.docx"
VERSAO_ESTILO = "3"


def _cor(hexa: str) -> RGBColor:
    return RGBColor.from_string(hexa)


def _ajustar(estilos, nome, *, fonte=FONTE_CORPO, tamanho=None, cor=None, negrito=None,
             antes=None, depois=None, italico=None):
    try:
        est = estilos[nome]
    except KeyError:
        return
    f = est.font
    f.name = fonte
    rpr = est.element.get_or_add_rPr()
    rfonts = rpr.find("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}rFonts")
    if rfonts is not None:
        for attr in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            rfonts.attrib.pop("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}" + attr, None)
    if tamanho:
        f.size = Pt(tamanho)
    if cor:
        f.color.rgb = _cor(cor)
    if negrito is not None:
        f.bold = negrito
    if italico is not None:
        f.italic = italico
    if not hasattr(est, "paragraph_format"):
        return
    pf = est.paragraph_format
    if antes is not None:
        pf.space_before = Pt(antes)
    if depois is not None:
        pf.space_after = Pt(depois)


def gerar_modelo(destino: Path = MODELO) -> Path:
    destino.parent.mkdir(parents=True, exist_ok=True)
    base = pypandoc.convert_text("x", "docx", format="markdown", outputfile=str(destino))  # noqa: F841
    # O arquivo acima já é um docx com todos os estilos do Pandoc; restilizamos.
    doc = Document(str(destino))
    for p in list(doc.paragraphs):
        p._p.getparent().remove(p._p)
    est = doc.styles

    _ajustar(est, "Normal", tamanho=11, cor=PALETA["texto"])
    for nome in ("Body Text", "First Paragraph", "Compact"):
        _ajustar(est, nome, tamanho=11, cor=PALETA["texto"], antes=3, depois=6)
        try:
            est[nome].paragraph_format.line_spacing_rule = WD_LINE_SPACING.MULTIPLE
            est[nome].paragraph_format.line_spacing = 1.15
        except KeyError:
            pass
    _ajustar(est, "Compact", depois=2)
    _ajustar(est, "Title", fonte=FONTE_TITULO, tamanho=26, cor=PALETA["verde"], negrito=True)
    _ajustar(est, "Heading 1", fonte=FONTE_TITULO, tamanho=20, cor=PALETA["verde"], negrito=True, antes=6, depois=10)
    _ajustar(est, "Heading 2", fonte=FONTE_TITULO, tamanho=15, cor=PALETA["verde"], negrito=True, antes=16, depois=6)
    _ajustar(est, "Heading 3", tamanho=12.5, cor=PALETA["terra"], negrito=True, antes=12, depois=4)
    _ajustar(est, "Heading 4", tamanho=11.5, cor=PALETA["verde_claro"], negrito=True, antes=10, depois=3)
    _ajustar(est, "Block Text", tamanho=10.5, cor=PALETA["texto"], italico=False, antes=6, depois=6)
    _ajustar(est, "TOC Heading", fonte=FONTE_TITULO, tamanho=20, cor=PALETA["verde"], negrito=True)
    _ajustar(est, "Hyperlink", cor=PALETA["link"])
    _ajustar(est, "Source Code", fonte="Consolas", tamanho=9.5)
    _ajustar(est, "Image Caption", tamanho=9, cor=PALETA["cinza"], italico=True)
    try:
        est["Heading 1"].paragraph_format.page_break_before = False
        est["Heading 2"].paragraph_format.keep_with_next = True
        est["Heading 3"].paragraph_format.keep_with_next = True
    except KeyError:
        pass

    doc.core_properties.comments = f"estilo-v{VERSAO_ESTILO}"
    doc.save(str(destino))
    return destino


def garantir_modelo() -> Path:
    if MODELO.exists():
        try:
            if Document(str(MODELO)).core_properties.comments == f"estilo-v{VERSAO_ESTILO}":
                return MODELO
        except Exception:  # modelo corrompido: regera
            pass
    return gerar_modelo()


if __name__ == "__main__":
    print(f"Modelo gerado: {gerar_modelo()}")
