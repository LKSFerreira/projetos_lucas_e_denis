# Projeto Lucas e Denis

Repositório destinado ao planejamento, documentação, acompanhamento e execução de projetos rurais reais (criação de gado de corte, leite, pastagem, silvicultura e infraestrutura) no **Sítio Manga Velha** e no **Sítio Mamoeiro**, além da criação e estruturação de novos projetos piloto.

## Estrutura do Repositório

```text
.
├── .editorconfig
├── .gitattributes
├── .gitignore
├── AGENTS.md
├── HISTORY.md
├── README.md
├── ROADMAP.md
├── .agents/
│   ├── rules/
│   │   ├── documentacao.md
│   │   ├── git.md
│   │   ├── language.md
│   │   └── trabalho_com_os_socios.md
│   ├── skills/
│   │   ├── commit/
│   │   ├── decisao/
│   │   ├── diagram/
│   │   ├── exportar_docx/
│   │   ├── novo_projeto/
│   │   └── sync/
│   └── templates/
│       ├── decisao.md
│       └── projeto_visao_geral.md
├── .metadocs/
│   └── decisoes/
│       ├── README.md
│       └── encerradas/
├── certificados/
│   └── senar_mapeamento_propriedade_rural.pdf
├── documentos_propriedades/
│   └── sitio_mamoeiro/
│       ├── contrato_compra_e_venda_sitio_mamoeiro.pdf
│       ├── declaracao_individual_respeito_limites.pdf
│       └── mapa_georreferenciamento_sitio_mamoeiro.pdf
├── mapeamento_georreferenciamento/
│   ├── croqui_sitio_manga_velha_atualizado.jpg
│   ├── fotos_earth_20250724/        # 16 fotografias originais usadas no Google Earth Web
│   └── meus_lugares_web.kmz
├── materiais_estudo/
│   ├── embrapa/
│   │   ├── bovinos_de_corte_manual_orientacao.pdf
│   │   ├── cnpasa_2014_fa3.pdf
│   │   ├── livro_brs_capiacu_e_brs_kurumi.pdf
│   │   └── manejo_forrageiras_pastejo_bovinocultura_corte_doc_146_2024.pdf
│   └── senar_mapeamento_propriedade_rural/
│       ├── rascunho_modulo_1_aula_1.pdf
│       ├── senar_geo_apostila_modulo_1.pdf
│       ├── senar_geo_apostila_modulo_2.pdf
│       └── senar_geo_apostila_modulo_3.pdf
└── projetos/
    ├── curral_bovinos_corte_modulo_500.docx
    ├── projeto_integrador.pdf
    ├── piloto_plantio_escalonado_em_talhoes/
    │   ├── 00_visao_geral.md
    │   ├── 01_licenca_e_registros_legais.md
    │   ├── 02_viveiro_de_sabia.md
    │   ├── 03_abertura_e_plantio.md
    │   ├── 04_manejo_colheita_e_venda.md
    │   ├── 05_custos_e_mao_de_obra.md
    │   ├── 06_fichas_de_campo.md
    │   └── ilustracoes/             # 21 figuras geradas por gerar_ilustracoes.py
    └── rover_agricultor/
        ├── PRD.md                   # Agricultover: ideia, requisitos, fases e custos
        ├── roca_de_teste.md         # Teste em São José do Rio Preto, 1º semestre de 2027
        ├── ilustracoes/             # 5 pranchas técnicas e o gerador 3D (gerador/)
        └── modelos_3d/              # Pedido do rover completo para o 3D Builds
```

## Descrição das Pastas e Documentos

- **`projetos/`**: Projetos ativos e planejados em campo (projeto integrador, curral módulo 500, o piloto de plantio escalonado em talhões e o Agricultover, rover agrícola generalista com o braço reBot B601-DM).
- **`mapeamento_georreferenciamento/`**: Croquis e arquivos `.kmz` (Google Earth) das propriedades e pontos de referência.
- **`documentos_propriedades/`**: Documentação jurídica e mapas de georreferenciamento organizados por propriedade.
- **`materiais_estudo/`**: Apostilas, manuais e anotações de referência da EMBRAPA e do curso do SENAR.
- **`certificados/`**: Certificados de conclusão de cursos relacionados ao projeto.
- **`ROADMAP.md` e `HISTORY.md`**: Frentes em aberto/planejadas e registro cronológico do que já foi concluído.
- **`.metadocs/decisoes/`**: Decisões duráveis (`DEC-NNNN`) tomadas pelos sócios (escolha de espécies, uso de área, orçamento, infraestrutura), mantidas de forma rastreável.
- **`AGENTS.md` e `.agents/`**: Ponto de entrada universal para agentes de IA (Antigravity, Copilot, Claude Code, Codex, Gemini), com regras, templates e skills adaptadas à realidade de projetos rurais.

## Skills Disponíveis para Agentes

| Skill | Para que serve |
| --- | --- |
| `/sync` | Retoma o contexto do repositório a partir dos arquivos, `ROADMAP.md`, `HISTORY.md`, decisões e `git status` |
| `/novo-projeto` | Idealiza e estrutura um novo projeto piloto em `projetos/` no padrão do repositório |
| `/decisao` | Registra, substitui ou descarta uma decisão durável (`DEC-NNNN`) em `.metadocs/decisoes/` |
| `/diagram` | Cria fluxogramas e mapas de processos em Mermaid/ELK no padrão visual executivo |
| `/commit` | Organiza commits atômicos padronizados em `pt-BR` |
| `/exportar_docx` | Gera um `.docx` estilizado (capa, sumário, tabelas, fluxogramas) a partir de um projeto em Markdown |

## Exportar Projetos para Word

Os projetos são escritos e mantidos em **Markdown**, que é a versão oficial. Para apresentar ao sócio ou em reuniões da comunidade, gere um **`.docx`** estilizado:

```bash
.venv/Scripts/python .agents/skills/exportar_docx/scripts/exportar_docx.py projetos/<pasta_do_projeto>
```

O arquivo sai em `exportacoes/` (fora do Git). Preparação do computador, opções e solução de problemas: [.agents/skills/exportar_docx/README.md](.agents/skills/exportar_docx/README.md).

## Padrão de Nomenclatura

Todos os diretórios e arquivos seguem o padrão:
- Letras minúsculas (`snake_case`)
- Sem espaços e sem acentos/caracteres especiais (para compatibilidade com GitHub, URLs e diferentes sistemas operacionais)

## Avisos Importantes para o GitHub

- **Privacidade**: A pasta `documentos_propriedades/` contém documentos pessoais/jurídicos (contrato de compra e venda, declaração de limites e mapa) e `certificados/` contém certificado pessoal. Recomenda-se manter o repositório como **privado** no GitHub ou adicionar essas pastas ao `.gitignore` caso deseje torná-lo público.
- **Arquivo grande (`meus_lugares_web.kmz`, cerca de 68 MB)**: os arquivos `.kmz` são versionados pelo [Git LFS](https://git-lfs.com/) (regra `*.kmz` no `.gitattributes`). Para clonar o repositório com o mapa completo, é preciso ter o Git LFS instalado. Cada nova versão do arquivo ocupa espaço no armazenamento LFS do GitHub, por isso evitem salvar o mapa de novo sem necessidade.
