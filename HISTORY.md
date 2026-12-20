---
titulo: Histórico
atualizado_em: 2026-12-20
---

# Histórico

Registro cronológico das entregas concluídas, marcos de campo e decisões relevantes, da mais recente para a mais antiga. O que ainda será feito fica no [ROADMAP.md](ROADMAP.md).

Formato de cada entrada:

- **AAAA-MM-DD** - Tipo - **Título:** resumo objetivo do que foi feito e por quê, com links relativos para os arquivos envolvidos.

Tipos: `Projeto`, `Campo`, `Decisão`, `Docs`, `Organização`.

## Entradas

- **2026-12-20** - Organização - **Mapa do Google Earth substituído:** `meus_lugares.kmz` e `sitio_manga_velha.kmz` deram lugar a `mapeamento_georreferenciamento/meus_lugares_web.kmz`, versionado pelo Git LFS, ao lado das fotografias originais em `mapeamento_georreferenciamento/fotos_earth_20250724/`. Referências atualizadas em `README.md`, `AGENTS.md` e `.agents/rules/git.md`.
- **2026-12-20** - Projeto - **Plantio escalonado reescrito para execução:** a pasta [projetos/piloto_plantio_escalonado_em_talhoes/](projetos/piloto_plantio_escalonado_em_talhoes/00_visao_geral.md) foi refeita com o sabiá como espécie principal (viveiro próprio), 8 talhões anuais de 3 ha (24 ha, de 2027 a 2034) com colheita aos 8 anos a partir de 2035 e um talhão colhido por ano daí em diante, 15 ilustrações didáticas geradas por script em `ilustracoes/`, calendário 2027/2028, guia da licença de supressão, dimensionamento da mão de obra dos sócios com ajuda de familiares nos picos, custo mínimo por etapa e a conta da meta. Os dados técnicos vêm de publicações da Embrapa lidas na íntegra. A versão anterior (300 árvores, três espécies) foi substituída por apresentar premissas incompatíveis com a realidade do sítio.
- **2026-12-20** - Organização - **Exportação de projetos para Word padronizada:** criada a skill [.agents/skills/exportar_docx/](.agents/skills/exportar_docx/README.md), que gera um `.docx` estilizado (capa, sumário, tabelas, fluxogramas como imagem, rodapé numerado) a partir do Markdown, que segue como versão oficial. Ambiente Python isolado em `.venv/` e saídas em `exportacoes/`, ambos fora do Git.
- **2026-12-19** - Organização - **Padrão de nomenclatura migrado para `snake_case`:** pastas e arquivos do repositório renomeados de `kebab-case` para `snake_case`, com links internos, regras (`.agents/rules/documentacao.md`), skills e templates atualizados. URLs externas foram mantidas como estavam.
- **2026-12-19** - Organização - **Governança e templates de projeto adaptados:** adicionados `AGENTS.md`, `ROADMAP.md`, `HISTORY.md`, `.editorconfig`, `.gitattributes`, `.metadocs/decisoes/` e regras/skills em `.agents/` voltados para planejamento, documentação e execução de projetos rurais.
- **2026-12-19** - Projeto - **Piloto de plantio escalonado em talhões padronizado:** estruturada a documentação completa do piloto de 300 árvores em [projetos/piloto_plantio_escalonado_em_talhoes/00_piloto_plantio_escalonado_em_talhoes.md](projetos/piloto_plantio_escalonado_em_talhoes/00_piloto_plantio_escalonado_em_talhoes.md) com links internos atualizados.
- **2026-12-19** - Organização - **Padronização inicial do repositório:** reorganizados documentos das propriedades, mapeamentos `.kmz`, croquis, apostilas EMBRAPA/SENAR, certificados e projetos em `kebab-case`, com criação de `README.md` e `.gitignore`.
