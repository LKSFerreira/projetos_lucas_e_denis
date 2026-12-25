---
titulo: Histórico
atualizado_em: 2026-12-25
---

# Histórico

Registro cronológico das entregas concluídas, marcos de campo e decisões relevantes, da mais recente para a mais antiga. O que ainda será feito fica no [ROADMAP.md](ROADMAP.md).

Formato de cada entrada:

- **AAAA-MM-DD** - Tipo - **Título:** resumo objetivo do que foi feito e por quê, com links relativos para os arquivos envolvidos.

Tipos: `Projeto`, `Campo`, `Decisão`, `Docs`, `Organização`.

## Entradas

- **2026-12-25** - Decisão - **Braço do Agricultover escolhido:** reBot Arm B601-DM, com extensor na base e altura ajustada à mão, com pino, registrado em [DEC-0002](.metadocs/decisoes/DEC-0002_braco_rebot_com_extensor_na_base.md).
- **2026-12-25** - Projeto - **Agricultover (rover agricultor) iniciado:** criado o [PRD.md](projetos/rover_agricultor/PRD.md) de um rover generalista, montado com partes prontas e peças feitas em casa, em que o braço reBot, com mão em forma de pinça, faz o manejo e aprende tarefas por demonstração. O teste será em São José do Rio Preto, em um terreno de 10 × 20 m com 3 leiras e 2 ruas de tomate, conforme [roca_de_teste.md](projetos/rover_agricultor/roca_de_teste.md). Inclui 5 pranchas técnicas em `projetos/rover_agricultor/ilustracoes/`, com o gerador 3D.
- **2026-12-21** - Projeto - **Sabiá confirmado nos 8 talhões:** decisão registrada em [DEC-0001](.metadocs/decisoes/DEC-0001_sabia_nos_oito_talhoes.md). Incluídas em [02_viveiro_de_sabia.md](projetos/piloto_plantio_escalonado_em_talhoes/02_viveiro_de_sabia.md) as lojas, os preços e a área que dá para plantar conforme a germinação de 1 kg de semente, e em [05_custos_e_mao_de_obra.md](projetos/piloto_plantio_escalonado_em_talhoes/05_custos_e_mao_de_obra.md) a comparação com o eucalipto.
- **2026-12-21** - Projeto - **Plantio escalonado revisado contra as fontes:** a pasta [projetos/piloto_plantio_escalonado_em_talhoes/](projetos/piloto_plantio_escalonado_em_talhoes/00_visao_geral.md) foi conferida item a item nos documentos originais. Corrigidos: link trocado da fonte de eucalipto, conta da mão de obra (de 210 para 215 dias por talhão, mais as podas que faltavam), ilustração da mangueira de nível, preço de eucalipto tratado citado como se fosse sem espécie e decisão do talhão 2, que chegava tarde demais para o viveiro. Incluídos: divergência entre as fontes sobre a produção de estacas (com cenário prudente na conta da meta), DOF e reposição florestal, área do aceiro na licença, passo a passo de solo, formigas, linhas em nível e podas, glossário, listas de conferência e 6 ilustrações novas.
- **2026-12-20** - Organização - **Mapa do Google Earth substituído:** `meus_lugares.kmz` e `sitio_manga_velha.kmz` deram lugar a `mapeamento_georreferenciamento/meus_lugares_web.kmz`, versionado pelo Git LFS, ao lado das fotografias originais em `mapeamento_georreferenciamento/fotos_earth_20250724/`. Referências atualizadas em `README.md`, `AGENTS.md` e `.agents/rules/git.md`.
- **2026-12-20** - Projeto - **Plantio escalonado reescrito para execução:** a pasta [projetos/piloto_plantio_escalonado_em_talhoes/](projetos/piloto_plantio_escalonado_em_talhoes/00_visao_geral.md) foi refeita com o sabiá como espécie principal (viveiro próprio), 8 talhões anuais de 3 ha (24 ha, de 2027 a 2034) com colheita aos 8 anos a partir de 2035 e um talhão colhido por ano daí em diante, 15 ilustrações didáticas geradas por script em `ilustracoes/`, calendário 2027/2028, guia da licença de supressão, dimensionamento da mão de obra dos sócios com ajuda de familiares nos picos, custo mínimo por etapa e a conta da meta. Os dados técnicos vêm de publicações da Embrapa lidas na íntegra. A versão anterior (300 árvores, três espécies) foi substituída por apresentar premissas incompatíveis com a realidade do sítio.
- **2026-12-20** - Organização - **Exportação de projetos para Word padronizada:** criada a skill [.agents/skills/exportar_docx/](.agents/skills/exportar_docx/README.md), que gera um `.docx` estilizado (capa, sumário, tabelas, fluxogramas como imagem, rodapé numerado) a partir do Markdown, que segue como versão oficial. Ambiente Python isolado em `.venv/` e saídas em `exportacoes/`, ambos fora do Git.
- **2026-12-19** - Organização - **Padrão de nomenclatura migrado para `snake_case`:** pastas e arquivos do repositório renomeados de `kebab-case` para `snake_case`, com links internos, regras (`.agents/rules/documentacao.md`), skills e templates atualizados. URLs externas foram mantidas como estavam.
- **2026-12-19** - Organização - **Governança e templates de projeto adaptados:** adicionados `AGENTS.md`, `ROADMAP.md`, `HISTORY.md`, `.editorconfig`, `.gitattributes`, `.metadocs/decisoes/` e regras/skills em `.agents/` voltados para planejamento, documentação e execução de projetos rurais.
- **2026-12-19** - Projeto - **Piloto de plantio escalonado em talhões padronizado:** estruturada a documentação completa do piloto de 300 árvores em [projetos/piloto_plantio_escalonado_em_talhoes/00_piloto_plantio_escalonado_em_talhoes.md](projetos/piloto_plantio_escalonado_em_talhoes/00_piloto_plantio_escalonado_em_talhoes.md) com links internos atualizados.
- **2026-12-19** - Organização - **Padronização inicial do repositório:** reorganizados documentos das propriedades, mapeamentos `.kmz`, croquis, apostilas EMBRAPA/SENAR, certificados e projetos em `kebab-case`, com criação de `README.md` e `.gitignore`.
