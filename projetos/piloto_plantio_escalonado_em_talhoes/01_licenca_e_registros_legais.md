# 01 • Licença de supressão e registros do plantio

Guia para entender e acompanhar o trabalho do contador e do consultor rural, ou para quem da comunidade quiser fazer o processo. **A responsabilidade técnica e legal é do consultor.** Este arquivo serve para saber o que pedir, em que ordem e por quê.

> **Atenção:** em dezembro de 2026, o INEMA está migrando para um **Novo SEIA**, e os prazos do sistema ficaram suspensos até 04/01/2027 ([INEMA, Novo SEIA](https://www.ba.gov.br/inema/novo-seia-noticias-e-orientacoes)). O cadastro estadual de imóveis (CEFIR) também está passando para o SICAR federal. Formulários e telas podem mudar. Confirmem com o consultor a versão em vigor.

> **Regra de ouro:** nenhuma árvore nativa é cortada antes de a autorização estar em mãos. Isso vale para o talhão, para o aceiro e para a estrada.

## 1. São quatro momentos legais diferentes

| Momento | O que a lei diz | Quando |
|---|---|---|
| **Abrir a área** (tirar a mata nativa) | A supressão "dependerá do cadastramento do imóvel no CAR [...] e de prévia autorização do órgão estadual competente" [L1, art. 26] | Antes de qualquer corte. Fase 0 |
| **Plantar** | O plantio "independe de autorização prévia", mas deve ser "informado ao órgão competente, no prazo de até 1 (um) ano" [L1, art. 35, § 1º] | Até dezembro de 2028 para o talhão 1. Melhor fazer logo depois de plantar |
| **Colher** sabiá plantado | O corte de "espécies nativas plantadas em área de uso alternativo do solo" é permitido sem autorização prévia, mas o plantio deve estar "previamente cadastrado" e a colheita "previamente declarada" [L1, art. 35, § 3º] | Antes de cada colheita, a partir de 2035 |
| **Transportar e vender** a madeira | O transporte e o armazenamento de madeira e lenha "oriundos de florestas de espécies nativas, para fins comerciais ou industriais" pedem licença, que é o **DOF** (Documento de Origem Florestal), e cadastro no Cadastro Técnico Federal [L1, art. 36] | Antes de cada carga sair do sítio. Vale para a lenha da abertura. **A confirmar** com o consultor como fica para o sabiá plantado e cadastrado |

O sabiá é espécie nativa do Brasil. Por isso vale o § 3º, e não a regra mais simples das exóticas como o eucalipto (§ 2º). Peçam ao consultor para confirmar qual sistema e formulário do INEMA atende a esse cadastro. O INEMA tem atos próprios chamados "Registro de Exploração ou Corte de Florestas Plantadas" e "Aprovação de Exploração ou Corte de Floresta Plantada" [L2, Termo de Referência do Inventário].

## 2. Passo a passo da licença de supressão (talhão 1)

```mermaid
%%{init: {
  'theme': 'base',
  'layout': 'elk',
  'elk': {'mergeEdges': false, 'nodePlacementStrategy': 'NETWORK_SIMPLEX'},
  'flowchart': {
    'defaultRenderer': 'elk',
    'curve': 'stepAfter',
    'wrappingWidth': 1300,
    'nodeSpacing': 50,
    'rankSpacing': 75,
    'padding': 24,
    'htmlLabels': true
  },
  'themeVariables': {
    'primaryColor': '#1e293b',
    'primaryTextColor': '#f8fafc',
    'primaryBorderColor': '#475569',
    'lineColor': '#94a3b8',
    'fontFamily': 'Inter, Segoe UI, sans-serif',
    'fontSize': '14px'
  },
  'themeCSS': 'svg [filter], g[filter], path[filter], rect[filter], polygon[filter], .node, .node *, .cluster, .cluster *, .label-container { filter: none !important; -webkit-filter: none !important; box-shadow: none !important; } .node div, .node span, .node foreignObject, .edgeLabel, .edgeLabel *, .edgeLabel span, .edgeLabel div, .edgeLabel foreignObject, .label foreignObject { white-space: nowrap !important; overflow: visible !important; } foreignObject { overflow: visible !important; } .edgeLabel, .edgeLabel span, .edgeLabel foreignObject, .edgeLabel div { white-space: nowrap !important; overflow: visible !important; } hr { border: 0 !important; border-top: 1px solid #334155 !important; margin: 6px 0 !important; width: 100% !important; } marker { overflow: visible !important; } marker path { fill: #94a3b8 !important; stroke: none !important; }'
}}%%
flowchart TD

  documentosImovel["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>1. DOCUMENTOS</b><hr/>• Papéis do imóvel e dos sócios<br/>• Conferir o cadastro (CAR/CEFIR)</div>"]

  desenhoArea["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>2. DESENHO NO MAPA</b><hr/>• Talhão + aceiro<br/>• Arquivo .kmz para o consultor</div>"]

  foraProtegida{"<div style='text-align:center;white-space:nowrap;padding:10px 14px;'><b>FORA DA APP E DA<br/>RESERVA LEGAL?</b></div>"}

  mudarDesenho["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>MUDAR O DESENHO</b><hr/>• Escolher outro lugar<br/>• Voltar ao passo 2</div>"]

  estudosTecnicos["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>3. ESTUDOS DO CONSULTOR</b><hr/>• Inventário florestal<br/>• Relatório do imóvel (RCI)</div>"]

  requerimentoInema["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>4. PEDIDO AO INEMA</b><hr/>• Requerimento e taxa<br/>• Acompanhar o processo</div>"]

  autorizacaoSaiu{"<div style='text-align:center;white-space:nowrap;padding:10px 14px;'><b>SAIU ATÉ<br/>15 DE AGOSTO?</b></div>"}

  abrirArea["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>ABRIR E SEMEAR</b><hr/>• Abrir a área<br/>• Semear o viveiro</div>"]

  adiarPlantio["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>ESPERAR</b><hr/>• Não cortar e não semear<br/>• Plantar no ano seguinte</div>"]

  documentosImovel --> desenhoArea
  desenhoArea --> foraProtegida
  foraProtegida -->|&nbsp;NÃO&nbsp;| mudarDesenho
  foraProtegida -->|&nbsp;SIM&nbsp;| estudosTecnicos
  estudosTecnicos --> requerimentoInema
  requerimentoInema --> autorizacaoSaiu
  autorizacaoSaiu -->|&nbsp;SIM&nbsp;| abrirArea
  autorizacaoSaiu -->|&nbsp;NÃO&nbsp;| adiarPlantio

  classDef master fill:#0f172a,stroke:#cbd5e1,stroke-width:2px,color:#f8fafc,rx:6,ry:6;
  classDef pilarAcoLeft fill:#182232,stroke:#4b83b4,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarBronze fill:#182232,stroke:#b08954,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarSalvia fill:#182232,stroke:#4d8b76,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef decisao fill:#182232,stroke:#b08954,stroke-width:2px,color:#f8fafc,text-align:center;

  class documentosImovel,desenhoArea,estudosTecnicos,requerimentoInema,adiarPlantio,mudarDesenho pilarAcoLeft;
  class abrirArea pilarBronze;
  class foraProtegida,autorizacaoSaiu decisao;

  linkStyle default stroke:#94a3b8,stroke-width:2px;
```

**Peçam a licença já pensando nos próximos talhões.** Um único processo para uma área maior, por exemplo os 24 ha divididos em talhões, pode sair mais barato que um processo por ano. Decidam isso com o consultor, olhando também o **prazo de validade** da autorização: uma licença que vence em poucos anos não cobre plantios até 2034.

1. **Separar os documentos do imóvel e dos sócios.** Comprovante de posse ou propriedade, documentos pessoais, recibo do CAR e ITR, se houver. *Os documentos ficam em `documentos_propriedades/` e não devem ser copiados para esta pasta.*
2. **Desenhar o talhão com o aceiro no mapa.** As plantas ocupam 3 ha, mas a área a abrir é maior: com um aceiro de 6 m em volta são 3,43 ha, e com 3 m são 3,21 ha (conta em [03_abertura_e_plantio.md](03_abertura_e_plantio.md), seção 1). Se o pedido for de 3 ha exatos, o aceiro fica sem licença. Marquem no Google Earth o contorno da área a abrir, fora da área de preservação e da Reserva Legal, e entreguem o arquivo `.kmz` ao consultor. Sugestão para o talhão 1: perto da entrada oeste, onde a estrada chega (ver [03_abertura_e_plantio.md](03_abertura_e_plantio.md), seção 1).
3. **Inventário florestal da área a abrir.** É feito por profissional habilitado, com ART. Ele mede parcelas na mata e estima o volume de madeira. O Termo de Referência do INEMA pede erro máximo de 10% com 90% de probabilidade para supressão, e sugere parcelas de 400 a 600 m² na Caatinga e no Cerrado [L2, IN-ATD-002-00].
4. **Relatório de Caracterização do Imóvel (RCI).** Descreve bioma, estado da vegetação, água, APP e Reserva Legal, com croqui de acesso [L2, modelo do RCI].
5. **Requerimento no INEMA.** O formulário "Requerimento Atos Florestais" (F-ATD-056) e a "Análise Prévia de Processos Florestais" (F-ATD-057) ficam na página de formulários florestais [L2]. Com o Novo SEIA, o caminho pode ser outro. **A confirmar com o consultor.**
6. **Pagar a taxa** e acompanhar o processo. Valor e prazo: **a confirmar** com o consultor.
7. **Planejar o aproveitamento da madeira cortada.** O INEMA tem uma "Declaração de Aproveitamento Socioeconômico e Ambiental de Produtos de ASV" (F-ATD-079) [L2]. A lenha da abertura pode virar uma **primeira renda** ou economia, mas o transporte de madeira nativa para venda exige DOF [L1, art. 36]. Perguntem ao consultor antes de vender ou transportar.
8. **Perguntar pela reposição florestal.** Quem tem autorização de supressão é obrigado a repor (plantar o equivalente) [L1, art. 33, § 1º; L3, art. 42]. O decreto da Bahia desonera o dono da autorização quando a madeira é destinada a quem a consome e isso é comprovado **dentro da validade da autorização** [L3, art. 43-A], e dispensa a madeira usada em benfeitoria ou uso doméstico no próprio imóvel [L3, art. 43]. Isso pode virar custo: perguntem antes de cortar e guardem os comprovantes.
9. **Guardar a autorização** impressa e em foto. Leve uma cópia no dia da abertura da área.

## 3. Perguntas para levar ao consultor

> Queremos abrir, por etapas, até 24 ha no Sítio Mamoeiro para plantio de sabiá (8 talhões anuais de 3 ha, de 2027 a 2034), começando em julho de 2027, com aceiro em volta. 1) Vale pedir uma única autorização de supressão para toda a área, com abertura por etapas? Qual a validade dela? 2) Quais documentos, taxas e prazo atuais no Novo SEIA? 3) Quanto custa o inventário florestal e o acompanhamento? 4) Podemos aproveitar ou vender a lenha da abertura? Como tirar o DOF? 5) Como e onde cadastramos o plantio de sabiá (nativa plantada), conforme o art. 35 do Código Florestal, para colher sem problema no futuro? E o DOF do sabiá colhido, como funciona? 6) Teremos de cumprir reposição florestal? Quanto custa e como comprovar a destinação da madeira? 7) A Reserva Legal e a APP do sítio já estão demarcadas no CAR/CEFIR? Quantos hectares sobram para plantar? 8) Que largura de aceiro devemos pedir?

**Fogo:** o plano é não usar. A lei proíbe o fogo na vegetação, salvo exceções que dependem de aprovação prévia do órgão ambiental [L1, art. 38].

## 4. Registro das respostas

| Data | Pergunta | Resposta do consultor | Custo informado | Prazo |
|---|---|---|---|---|
| | | | | |
