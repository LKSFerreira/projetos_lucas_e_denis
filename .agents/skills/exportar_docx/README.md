# Exportar projetos para Word (.docx)

Guia de uso para Lucas e Denis. Explica como transformar um projeto escrito em Markdown em um documento Word bonito, pronto para mostrar ao sócio ou apresentar em reunião da comunidade.

## A regra principal

| Formato | Papel | Onde fica |
|---|---|---|
| **Markdown (`.md`)** | Versão oficial. É aqui que se escreve, corrige e acompanha o projeto | `projetos/<nome_do_projeto>/` (vai para o Git) |
| **Word (`.docx`)** | Cópia para apresentar. É gerada a partir do Markdown, nunca editada à mão | `exportacoes/` (fora do Git) |

Se precisar mudar alguma coisa, mude no Markdown e gere o Word de novo. Uma correção feita direto no Word se perde na próxima exportação.

## O que o documento gerado traz

- Capa com título do projeto, propriedade, nomes dos sócios e data.
- Sumário automático com os números de página.
- Títulos em verde escuro e tons de terra, tabelas com cabeçalho verde e linhas alternadas.
- Caixas de destaque para os trechos em citação (linhas começando com `>`), como modelos de mensagem.
- Fluxogramas Mermaid convertidos em imagem.
- Cabeçalho com o nome do projeto e rodapé "Lucas e Denis • página X de Y".
- Cada arquivo `00_`, `01_`, `02_`... começando em página nova, na ordem dos números.
- Idioma português no Word, para o corretor ortográfico funcionar.

## Preparar o computador (só na primeira vez)

Precisa de **Python 3.10 ou mais novo**. Para conferir, abra o terminal na pasta do repositório e rode:

```bash
python --version
```

Depois crie o ambiente isolado e instale as duas bibliotecas. Nada é instalado no Windows, tudo fica dentro da pasta `.venv/` do repositório:

```bash
python -m venv .venv
.venv/Scripts/python -m pip install -r .agents/skills/exportar_docx/requirements.txt
```

No Linux ou Mac, troque `.venv/Scripts/python` por `.venv/bin/python` em todos os comandos.

**Opcional, para os fluxogramas virarem imagem:** ter o [Node.js](https://nodejs.org/) instalado e o navegador Edge ou Chrome. Na primeira exportação com fluxograma, o conversor de diagramas é baixado automaticamente, o que leva cerca de um minuto. Sem o Node, o documento sai normalmente, e no lugar do fluxograma aparece um aviso para consultar a versão em Markdown.

## Gerar o Word

No terminal, na pasta raiz do repositório:

```bash
.venv/Scripts/python .agents/skills/exportar_docx/scripts/exportar_docx.py projetos/piloto_plantio_escalonado_em_talhoes
```

O resultado aparece em `exportacoes/piloto_plantio_escalonado_em_talhoes.docx`.

Também funciona com um arquivo só:

```bash
.venv/Scripts/python .agents/skills/exportar_docx/scripts/exportar_docx.py projetos/piloto_plantio_escalonado_em_talhoes/03_abertura_e_plantio.md
```

Pelo agente de IA, basta pedir: "exporta o projeto do plantio escalonado para docx" ou usar `/exportar_docx`.

### Opções

| Opção | Para que serve | Exemplo |
|---|---|---|
| `--titulo` | Troca o título da capa (o padrão é o primeiro título `#` do projeto) | `--titulo "Plantio Escalonado"` |
| `--subtitulo` | Troca a linha abaixo do título (padrão: `Sítio Mamoeiro • Caetité, Bahia`) | `--subtitulo "Sítio Manga Velha • Caetité, Bahia"` |
| `--saida` | Escolhe outro nome ou pasta para o arquivo | `--saida exportacoes/reuniao_janeiro.docx` |
| `--sem-sumario` | Não gera o sumário (útil para documentos curtos) | |
| `--sem-capa` | Não gera a capa | |

## Ao abrir no Word

O Word pode perguntar se deseja **atualizar os campos** do documento. Responda **Sim**: é isso que preenche os números de página do sumário e o total de páginas no rodapé. Se não perguntar e o sumário estiver sem números, clique com o botão direito sobre ele e escolha **Atualizar campo**.

Para imprimir ou mandar por WhatsApp, use **Arquivo > Salvar como > PDF**. O PDF abre igual em qualquer celular.

## Como escrever o Markdown para sair bonito

- Use um título `#` no começo de cada arquivo. Ele abre a página e entra no sumário.
- Use `##` para as seções. Elas também aparecem no sumário. `###` organiza o texto, mas fica fora do sumário.
- Tabelas no formato `| coluna | coluna |` viram tabelas estilizadas. Evite tabelas com mais de 6 ou 7 colunas, porque elas ficam apertadas na folha A4 em pé.
- Listas de tarefas `- [ ]` viram caixinhas para marcar à mão no papel impresso.
- Links entre arquivos do mesmo projeto viram texto em negrito, já que no Word tudo está em um documento só. Links para sites continuam clicáveis.
- Arquivos chamados `README` não entram na exportação.

## Mudar o visual

Cores, fontes e tamanhos ficam todos em [scripts/estilo.py](scripts/estilo.py), no início do arquivo (`PALETA`, `FONTE_CORPO`, `FONTE_TITULO`). Depois de alterar, aumente o número em `VERSAO_ESTILO` para que o modelo seja refeito na próxima exportação. Assim, todos os projetos mudam juntos e o visual continua padronizado.

## Problemas comuns

| Sintoma | Causa provável | Solução |
|---|---|---|
| `No module named 'pypandoc'` | Rodou com o Python do sistema, não com o do ambiente | Use `.venv/Scripts/python` no começo do comando |
| `Nenhum arquivo .md encontrado` | Caminho da pasta errado | Confira o nome da pasta em `projetos/` |
| Fluxograma virou aviso em vez de imagem | Sem Node.js, sem Edge ou Chrome, ou sem internet na primeira vez | Instale o Node.js ou consulte o fluxograma no Markdown |
| Sumário sem números de página | Campos não atualizados | Botão direito no sumário > **Atualizar campo** |
| Erro de permissão ao salvar | O `.docx` anterior está aberto no Word | Feche o arquivo e rode de novo |

## Arquivos desta ferramenta

| Arquivo | Conteúdo |
|---|---|
| [scripts/exportar_docx.py](scripts/exportar_docx.py) | Junta os arquivos, converte e aplica o acabamento |
| [scripts/estilo.py](scripts/estilo.py) | Identidade visual (cores, fontes, tamanhos) |
| [requirements.txt](requirements.txt) | Bibliotecas necessárias (`pypandoc_binary` traz o conversor Pandoc embutido, `python-docx` faz o acabamento) |
| [SKILL.md](SKILL.md) | Instruções para os agentes de IA |
| `resources/modelo_padrao.docx` | Modelo gerado automaticamente a partir de `estilo.py`. Fica fora do Git |
