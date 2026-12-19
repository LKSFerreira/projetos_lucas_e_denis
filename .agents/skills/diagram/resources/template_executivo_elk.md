# Template Executivo Mermaid com Motor ELK (Padrão Base)

Copie o bloco abaixo para iniciar qualquer novo diagrama de processo, cronograma ou fluxo de campo. Substitua os IDs e textos mantendo o bloco `init` e as classes `classDef`.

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

  TITULO["<div style='text-align:center;white-space:nowrap;padding:10px 24px;'><b>TÍTULO DO FLUXO OU PROCESSO</b></div>"]

  inicio(["<div style='text-align:center;white-space:nowrap;padding:10px 18px;'><b>INÍCIO DA ETAPA</b><hr/>Gatilho ou condição inicial</div>"])

  planejamento["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>PLANEJAMENTO E COMPRAS</b><hr/>• Definir área e orçamento<br/>• Cotar fornecedores</div>"]

  decisaoCampo{"<div style='text-align:center;white-space:nowrap;padding:10px 14px;'><b>CONDIÇÕES DE<br/>CAMPO OK?</b></div>"}

  execucaoCampo["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>EXECUÇÃO EM CAMPO</b><hr/>• Marcação e implantação<br/>• Manejo inicial</div>"]

  registroResultado[("<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>REGISTRO E CONTROLE</b><hr/>• Custos e fotos<br/>• Inventário periódico</div>")]

  TITULO ~~~ inicio
  inicio --> planejamento
  planejamento --> decisaoCampo
  decisaoCampo -->|&nbsp;SIM&nbsp;| execucaoCampo
  decisaoCampo -->|&nbsp;NÃO&nbsp;| planejamento
  execucaoCampo --> registroResultado

  classDef master fill:#0f172a,stroke:#cbd5e1,stroke-width:2px,color:#f8fafc,rx:6,ry:6;
  classDef pilarAcoLeft fill:#182232,stroke:#4b83b4,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarAcoCenter fill:#182232,stroke:#4b83b4,stroke-width:2px,color:#e2e8f0,text-align:center,rx:6,ry:6;
  classDef pilarBronze fill:#182232,stroke:#b08954,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarBronzeCenter fill:#182232,stroke:#b08954,stroke-width:2px,color:#e2e8f0,text-align:center,rx:6,ry:6;
  classDef pilarSalvia fill:#182232,stroke:#4d8b76,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef decisao fill:#182232,stroke:#b08954,stroke-width:2px,color:#f8fafc,text-align:center;

  class TITULO master;
  class inicio pilarAcoCenter;
  class planejamento pilarAcoLeft;
  class decisaoCampo decisao;
  class execucaoCampo pilarBronze;
  class registroResultado pilarSalvia;

  linkStyle default stroke:#94a3b8,stroke-width:2px;
  linkStyle 0 stroke:transparent,stroke-width:0px,opacity:0;
```
