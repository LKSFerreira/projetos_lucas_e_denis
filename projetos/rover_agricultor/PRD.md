---
titulo: Agricultover (rover agricultor)
propriedade: teste em São José do Rio Preto (SP); uso no sítio, em Ibiassucê (BA)
status: ideacao
criado_em: 2026-12-25
atualizado_em: 2026-12-25
responsaveis: [Lucas, Denis]
relacionados: [.metadocs/decisoes/DEC-0002_braco_rebot_com_extensor_na_base.md]
---

# Agricultover | PRD do rover agricultor

**Versão 0.6 • 25/12/2026 • Rover generalista com o braço reBot B601-DM, que trabalha com a mão. Nada foi comprado ainda**

> **Por onde começar na prática:** [roca_de_teste.md](roca_de_teste.md), com o desenho da roça, o calendário de 2027 e a trilha de estudo do zero.
>
> **Marcações:** **[código]** é informação lida na fonte da seção 14. **Estimativa** é conta ou suposição nossa (seção 13). **Pista** é algo visto só em resultado de busca. **A confirmar** só o teste ou um fornecedor responde.

## 1. A ideia em uma página

O **Agricultover** (ou **Rover**) é um **trabalhador geral**: uma base que anda e **um braço que faz o serviço**. Quando muda a planta ou a tarefa, ensina-se o braço de novo. Não se constrói outro robô.

![Visão geral do Agricultover, com o que se compra pronto e o que a gente faz](ilustracoes/00_visao_geral.png)

### O que está definido pelo Lucas

1. O rover é **generalista**. Nunca fica restrito a uma cultura ou a uma tarefa.
2. **Construir tudo do zero não dá**, pelo preço e pelo tempo. O projeto usa **partes prontas** e monta o quebra-cabeça. O braço é o **reBot Arm B601-DM**.
3. Se o braço for curto, **o que se estende é a base dele**, não o braço ([DEC-0002](../../.metadocs/decisoes/DEC-0002_braco_rebot_com_extensor_na_base.md)).
4. O **braço é a única ferramenta de trabalho**, e **a própria mão, em forma de pinça, faz o manejo** do pé de tomate.
5. O braço articula **360° no plano horizontal** e **pelo menos 180° no vertical**, e estende e recolhe **pelo cotovelo**. Trilho não serve, porque a terra e a poeira são intensas.
6. O braço tem o **maior alcance possível, sem comprometer o rover**.
7. A desbrota é com os dedos. **Nada de lâmina**, porque um pequeno erro corta o caule principal e perde o pé.
8. O que for complexo demais para o rover **fica com o agricultor familiar, por enquanto**. Exemplo: fincar as estacas.
9. As **estacas são de madeira**, de galhos já caídos na mata da propriedade, sem agredir a mata.
10. O **formato do rover não fica travado**. Módulos ou alguma ferramenta podem ajudar em uma atividade específica e sem risco, mas o rover nunca depende deles.
11. Ele aprende aos poucos, começando por **plantio da muda e fitação** no tomate. Depois vêm desbrota, mato, outras mudas e outras culturas.

### O quebra-cabeça

| Peça | De onde vem | Muda de uma cultura para outra? |
|---|---|---|
| **Braço e garra** | **Pronto:** reBot B601-DM | Não |
| **Motores, rodas, bateria e câmeras** | **Pronto** | Não |
| **Extensor, pontas de dedo e chassi** | **A gente faz** | Não |
| **O que a mão sabe fazer** | Uma pessoa demonstra a tarefa e o rover aprende | **Sim, ensinando** |

**A ideia tem respaldo.** Uma revisão científica de 2026 aponta o mesmo problema: os robôs agrícolas comuns, presos a uma sequência rígida, costumam falhar quando muda a planta ou o campo. O caminho que ela estuda é o de modelos que juntam visão, linguagem e ação [R1].

**E já tem gente nesse caminho com o mesmo braço.** A galeria oficial do reBot mostra um deles em cima de um carrinho, entre duas linhas de framboesa, com frutas colhidas na caixa. Outro aparece desenhado sobre um rover de quatro rodas [B3].

**O preço dessa escolha, em uma linha:** um braço só faz uma coisa por vez e começa lento. O que compensa é servir para tudo.

## 2. O braço: reBot B601-DM com extensor

![Alcance do braço com o extensor](ilustracoes/01_alcance_do_braco.png)

| reBot Arm B601-DM | Dado do fabricante |
|---|---|
| **Alcance** | 76,7 cm com a garra, 60,7 cm sem ela [B1] |
| **Carga** | 1,5 kg sem a garra, em até 70% do alcance [B1]. Com a garra, sobra cerca de 1 kg (estimativa) |
| **Articulações** | 6, mais a garra. A base gira 300° e o ombro, 220° [B1] |
| **Peso** | 4,5 kg [B1] |
| **Energia** | 24 V [B1], a mesma tensão da bateria do rover |
| **Preço** | US$ 1.197 o kit para montar. Já montado, US$ 1.439 na promoção, US$ 1.599 na tabela. Sem fonte, frete e impostos [B1] |
| **Projeto aberto** | Os arquivos de todas as peças são públicos, para consertar, copiar ou modificar [B3] |

### Sozinho, ele é curto. O extensor resolve

Preso no meio do rover, o reBot **não chega na cova da muda**, que fica a 70 cm dali e mais embaixo. A ideia do Lucas resolve: estender a **base** do braço, e não o braço.

O extensor tem três peças simples, que qualquer serralheiro faz:

- **coluna**, presa no chassi;
- **lança** de 35 cm, que leva o braço para o lado e gira 360° em volta da coluna;
- **pino**, que trava o giro e a altura: 50 cm, 75 cm ou 1 m do chão.

**O braço é parafusado direto na lança**, com os mesmos 4 parafusos que o prendem na base de plástico de fábrica [B3]. Essa base foi feita para mesa e sai. O fabricante permite adaptar [B3].

**Não é trilho.** Ele só se mexe com o rover parado e o pino solto. Durante o trabalho nada desliza, então a poeira não tem o que travar.

**A altura muda à mão, com o pino.** Ela só muda uma vez por serviço. O motor pode entrar no futuro, conforme a necessidade e a evolução do projeto. Decidido pelo Lucas em 25/12/2026 ([DEC-0002](../../.metadocs/decisoes/DEC-0002_braco_rebot_com_extensor_na_base.md)).

**Dois cuidados com o extensor:**

- **Girar só com o braço recolhido e a 70 cm ou mais do chão.** A 50 cm ele trabalha dos lados. De frente e de trás, a lança bate na bandeja e na caixa da eletrônica.
- **Ter um segundo pino, de segurança.** Luva, lança e braço pesam uns 8 kg (estimativa) e não podem cair quando o pino principal sai.

**Quanto de leira o braço cobre com o rover parado**, sem passar do raio de trabalho que o fabricante recomenda, 45 cm da base ao punho [B5] (estimativa, seção 13):

| Serviço | Braço no meio, sem extensor | Extensor embaixo, a 50 cm | Extensor no alto, a 1 m |
|---|---|---|---|
| **Pôr a muda na cova** | Não alcança | **70 cm** | Não alcança |
| **Tirar mato na leira** | Não alcança | **90 cm** | Não alcança |
| **Fitilho a 30 e a 60 cm** | Não alcança | **80 cm** | Só a de 60 |
| **Fitilho a 90 e a 120 cm** | Não alcança | Só a de 90 | **80 cm** |
| **Passar por cima da estaca de 1,30 m** | Não alcança | Não alcança | **70 cm** |

**Esticando tudo**, a mão chega a 1,10 m do meio do rover. É para alcançar de vez em quando, não para o dia todo: esticado, mesmo sem peso na mão, o ombro já faz uma força parecida com a do limite recomendado, e esquenta (estimativa, seção 13).

**Na prática:**

- **Plantar:** extensor embaixo. O braço pega a muda na bandeja do próprio rover, planta 2 pés, e o rover anda 1 m.
- **Fitar e desbrotar:** extensor no alto. A altura muda uma vez por serviço, não por planta.
- **Segurança:** a folga contra tombar é de 4 vezes com o rover a 72 cm de largura e de 3 vezes a 64 cm, com o braço todo esticado para o lado mais baixo (estimativa, seção 13).

### O caminho

| | 1. SO-101 | 2. reBot no carrinho | 3. reBot no rover |
|---|---|---|---|
| **Papel** | Aprender na mesa | Aprender na roça | Trabalhar |
| **Alcance** | Pista: 25 cm | 76,7 cm [B1] | 1,10 m a partir do meio do rover |
| **O que se compra** | US$ 230 em componentes [B2] | O reBot | Só o material do extensor |

**O mesmo reBot passa do carrinho para o rover.** Não há um segundo braço para construir.

## 3. A mão: a pinça faz o trabalho

![A mão faz o trabalho](ilustracoes/02_a_mao_faz_o_trabalho.png)

| Serviço | O gesto | O que protege a planta |
|---|---|---|
| **Pôr a muda** | Pega pelo torrão, coloca na cova e firma a terra com os dedos | Limite de aperto. Nunca segura pelo caule |
| **Levar a fita** | A fita corre entre os dedos. Em cada estaca, a mão dá uma volta | Dedo com canaleta, para a fita não escapar nem raspar na folha |
| **Desbrotar** | Belisca o broto e dobra até quebrar | Sem lâmina. A câmera confirma qual é o broto e qual é o caule |
| **Arrancar mato** | Pega rente ao chão e puxa | Só mato pequeno. O grande fica com o agricultor |

**A Embrapa confirma o gesto da desbrota:** os brotos são eliminados **com a mão**, quando têm de 3 a 10 cm, **quebrando** a uns 2 a 3 cm do caule. Esse pedaço que fica ajuda a planta a cicatrizar e a se defender de doença [T1].

**O que já vem pronto na garra do reBot:** dois dedos que abrem até 10 cm [B3] e um motor só para ela, com controle de força [A5].

**O que a gente faz, a ponta do dedo:**

- **macia**, com uns 15 mm de largura, como o polegar e o indicador;
- com **canaleta** na face interna, por onde a fita corre;
- com **borda fina como unha**, que belisca e não corta;
- **lavável**, porque passa de planta em planta e pode carregar doença, como a mão da gente. A Embrapa pede desinfecção a cada linha [T4].

### As pinças trocam

Dá para trocar só os dedos ou a garra inteira. A troca é com parafusos, não de encaixe rápido.

| Opção | Como é | Preço |
|---|---|---|
| **Dedo de fábrica** | Rígido | Vem com a garra |
| **Dedo macio oficial** | Aletas flexíveis, para peças de até 8 cm e 600 g | US$ 9,90 o par [B1] |
| **Nossa ponta** | Canaleta e borda de unha | Impressão 3D |
| **Outra garra inteira** | A do reBot é vendida em separado, e a comunidade publica outros modelos [B3] | US$ 199 a original [B1] |

**Dois cuidados com a garra de fábrica:**

- os dedos correm sobre um **trilho pequeno**, de 17 cm [B3]. É o ponto mais sensível à poeira do conjunto. Precisa de proteção e limpeza. Se travar na roça, a saída é uma garra de dedos articulados;
- ela tem 18 cm de largura e **pode enroscar na folhagem**. Mais um motivo para desbrotar cedo.

**Regra da dúvida:** se a câmera não tiver certeza de que aquilo é um broto, o rover **não mexe**. Marca a planta e deixa para o agricultor. Perder um broto não custa nada. Perder o caule custa o pé.

**Quando uma ferramenta é aceita:** só se a mão não der conta, se um erro com ela não matar a planta e se o Lucas aprovar. Lâmina perto do caule, nunca.

**O limite de força:** com a mão a uns 45 cm da base, o reBot puxa cerca de 4 kg. Todo esticado, só 1,6 kg (estimativa, seção 13). Por isso o mato precisa ser tirado cedo. É aí que o rover leva vantagem: ele pode passar toda semana, antes de o mato criar raiz.

## 4. Quem faz o quê no tomate

| Serviço | Agora | Quando passa para o rover |
|---|---|---|
| Levantar a leira e adubar | Agricultor | Sem previsão |
| **Fincar as estacas** | **Agricultor** | Sem previsão |
| Abrir a cova | Agricultor | Quando a mão aprender a cavar terra fofa |
| **Pôr a muda e firmar a terra** | **Rover** | Primeira tarefa a ensinar |
| Amarrar o começo e o fim da fita | Agricultor | Quando a mão aprender a dar nó |
| **Levar a fita e dar a volta nas estacas** | **Rover** | Segunda tarefa. A volta da primeira fita, a 30 cm, fica com o agricultor |
| **Desbrotar** | **Rover** | Terceira tarefa, depois que a câmera souber separar broto de caule |
| **Arrancar mato pequeno** | **Rover** | Pode ser ensinada junto com a desbrota |
| Arrancar mato grande | Agricultor | |
| Colher | Agricultor | Mais adiante. É outro gesto de pinça |
| Aplicar produto | Agricultor | Só se o Lucas quiser, porque exige ferramenta |

### A fitação, passo a passo

![Fitação com o braço](ilustracoes/03_fitacao_com_o_braco.png)

São duas fitas paralelas, uma de cada lado das plantas, com uma camada nova a cada 30 cm de altura. A Embrapa chama de método **"mexicano"**, com estacas a cada 3 m [T1].

1. O agricultor finca as estacas e amarra a ponta da fita na primeira.
2. O rolo viaja em cima do rover. A fita passa por argolas presas no braço, e a mão a leva esticada, na altura certa.
3. Em cada estaca, a mão sobe, **dá a volta por cima da ponta** e baixa a laçada até a camada.
4. No fim da linha, o agricultor amarra.

**Por que por cima?** Uma pessoa troca o rolo de mão atrás da estaca. Com um braço só, não dá para contornar pelo meio: o próprio braço bate na madeira. O reBot no extensor alto passa por cima de estaca de **até 1,30 m** acima da leira (estimativa). **A confirmar** no teste 2 de [roca_de_teste.md](roca_de_teste.md).

**O limite:** com o extensor no alto, a laçada desce só até uns 45 cm. Por isso a volta da primeira fita, a 30 cm, fica com o agricultor, por enquanto.

**Estaca de mata não é igual a cano.** Cada uma tem uma grossura e uma curva. Isso não atrapalha a ideia: a câmera acha a estaca, e a mão contorna o que encontrar. Mas o treino **precisa ser feito com estacas de verdade**, tortas e grossas.

A fita é o **fitilho** comum, o mesmo das publicações da Embrapa [T4].

### Por que começar pela muda

Para aprender, a muda é o melhor começo: fica parada, e o erro custa só uma muda. Para o ganho de tempo, a fitação e a desbrota pesam mais: em 1 hectare, a Embrapa calcula de 100 a 120 dias-homem para amarrar e desbrotar, contra 3 a 30 para transplantar [T2] [T3].

## 5. O cérebro: ensinar em vez de programar

Um robô generalista não pode depender de um programa escrito para cada planta. Por isso o braço aprende por **imitação**: a pessoa mostra, o rover repete.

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

  TITULO["<div style='text-align:center;white-space:nowrap;padding:10px 24px;'><b>COMO O ROVER APRENDE UMA TAREFA</b></div>"]

  demonstrar["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>1. DEMONSTRAR</b><hr/>• A pessoa faz a tarefa movendo o braço<br/>• Cerca de 50 repetições<br/>• A câmera grava tudo</div>"]

  treinar["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>2. TREINAR</b><hr/>• A IA aprende o movimento<br/>• Feito fora do rover, em algumas horas</div>"]

  testar{"<div style='text-align:center;white-space:nowrap;padding:10px 14px;'><b>ACERTA 9<br/>EM CADA 10?</b></div>"}

  repetir["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>GRAVAR MAIS</b><hr/>• Ver onde errou<br/>• Voltar ao passo 1</div>"]

  trabalhar["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>3. TRABALHAR</b><hr/>• Primeiro com alguém ao lado<br/>• Depois com alguém por perto</div>"]

  novaCultura["<div style='text-align:left;white-space:nowrap;padding:10px 18px;'><b>4. OUTRA PLANTA OU TAREFA</b><hr/>• Mesmo rover e mesmo braço<br/>• Só demonstrações novas<br/>• Voltar ao passo 1</div>"]

  TITULO ~~~ demonstrar
  demonstrar --> treinar
  treinar --> testar
  testar -->|&nbsp;SIM&nbsp;| trabalhar
  testar -->|&nbsp;NÃO&nbsp;| repetir
  trabalhar --> novaCultura

  classDef master fill:#0f172a,stroke:#cbd5e1,stroke-width:2px,color:#f8fafc,rx:6,ry:6;
  classDef pilarAcoLeft fill:#182232,stroke:#4b83b4,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarBronze fill:#182232,stroke:#b08954,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef pilarSalvia fill:#182232,stroke:#4d8b76,stroke-width:2px,color:#e2e8f0,text-align:left,rx:6,ry:6;
  classDef decisao fill:#182232,stroke:#b08954,stroke-width:2px,color:#f8fafc,text-align:center;

  class TITULO master;
  class demonstrar,treinar,repetir pilarAcoLeft;
  class testar decisao;
  class trabalhar pilarBronze;
  class novaCultura pilarSalvia;

  linkStyle default stroke:#94a3b8,stroke-width:2px;
  linkStyle 0 stroke:transparent,stroke-width:0px,opacity:0;
```

| Camada | Proposta | Situação |
|---|---|---|
| **Braço, primeira tarefa** | **ACT**, método de imitação da ferramenta aberta LeRobot. Um treino para cada tarefa | Costuma funcionar com cerca de 50 demonstrações [A1] |
| **Braço, várias tarefas** | **SmolVLA**: além da câmera, recebe a **ordem em palavras**, como "plante a muda". Um modelo só para muitas tarefas | Também sugere começar com cerca de 50 demonstrações por tarefa, com variações [A2] |
| **Ensinar sem o robô pronto** | **UMI**: a pessoa trabalha com uma garra de mão com câmera, e o robô aprende com essas gravações [A3] | Caminho para o Lucas ou o Denis ensinarem direto na roça. **A confirmar** com o reBot |
| **Ensinar com o reBot** | A pessoa move um **braço-guia** pequeno, e o reBot imita e grava | O reBot já funciona com a LeRobot [A5]. O braço-guia da loja custa US$ 200 [B1] |
| **Andar e parar** | Programação comum, com o sistema aberto **ArduPilot Rover** | Já reage sozinho a perda de sinal e bateria fraca [A4] |
| **Claude** | Projeto, código, peças no 3D Builds, leitura de fotos e registros | Fora do rover. Nunca comanda motor |

**Onde a ciência está hoje:** um estudo de outubro de 2026 adaptou dois desses modelos gerais para alcançar e pegar em plantas de tomate, treinando em simulação e depois em um braço de verdade [R2]. É o mesmo rumo do Agricultover, ainda em laboratório. Ou seja, **é possível, e ainda não é fácil**.

## 6. A base: formato livre, com encaixes fixos

Para não travar o formato, o projeto **fixa os encaixes e deixa o resto mudar**:

| Encaixe | O que se fixa | O que fica livre |
|---|---|---|
| **Pé** | O modo de prender as rodas ao chassi | Roda, esteira, largura, altura, 3 ou 4 apoios |
| **Costas** | Uma chapa com furos em grade, sempre no mesmo espaçamento | Onde vai o extensor do braço, a bateria, a bandeja, o rolo de fita, um segundo braço |
| **Mão** | O modo de prender a mão ao punho | Dois dedos, três dedos, outra ponta de dedo |

**O que qualquer versão da base precisa cumprir:**

- ter **largura regulável**, para caber em ruas diferentes. Proposta: de 64 a 84 cm. Na roça de teste, a rua tem 80 cm livres, então 64 cm deixam 8 cm de cada lado;
- não tombar com o braço esticado para o lado;
- ter força sobrando na terra fofa. Um robô aberto da UCLA, o AgriCruiser, andou bem no asfalto e **não conseguiu se mover no campo na primeira versão**. Resolveu com motores mais fortes e lentos [R3];
- **virar sem atolar.** Virar no lugar pede mais que o dobro da força de andar reto (estimativa, seção 13), e em terra solta a roda afunda mais em certas curvas [R4]. Por isso, virar na cabeceira, fora da rua;
- carregar bateria, braço, extensor, bandeja de mudas e rolo de fita, em até 80 kg no total (estimativa).

**Tração proposta:** dois motores de cadeira de rodas, um por lado. Cada um move as duas rodas do seu lado, por corrente com tampa.

**Módulos opcionais, para depois:** segundo braço, bandeja maior, caixa de colheita, toldo com painel solar. O rover tem que trabalhar sem nenhum deles.

## 7. Energia, materiais e manutenção

- **Energia:** bateria no rover. Fio só na bancada e na recarga, porque em 24 V um cabo de 100 m perde quase metade da tensão. Em Rio Preto a recarga é na tomada. No sítio, um painel de 550 W no galpão recarrega a bateria de 1.280 Wh em um dia, mesmo em junho (estimativa com o sol da região [E1]).
- **Estrutura:** tubo de aço quadrado (metalon) parafusado. Qualquer serralheiro conserta, e dá para mudar o formato.
- **Peças impressas do próprio rover:** PETG, que aguenta uso externo até 80 °C. PLA não serve para o campo: amolece acima de 60 °C e se degrada no sol [M1]. Algumas capas do reBot são de PLA [B3]: se entortarem no sol, imprimir de novo em PETG.
- **Manutenção:** toda peça deve sair com duas chaves, em até 30 minutos. Cabos com etiqueta. Arquivo de cada peça impressa guardado no repositório. Limpar o braço depois de usar.
- **Poeira:** o fabricante pede para evitar lugar úmido, quente e com poeira [B4]. Por isso a **capa de tecido** por cima do braço e da garra é obrigatória na roça, e precisa ser conferida a cada uso.
- **Calor:** o fabricante recomenda usar o braço entre 15 e 35 °C e descansar de 10 a 15 minutos a cada 2 horas [B5]. Acima disso, menos peso e menos velocidade.

## 8. O 3D Builds da Anthropic

É a ferramenta em beta que cria peças 3D pela conversa, incluída no plano Pro [C1]. **Não exige documentação.** Pede três coisas: para que serve a peça, que medidas precisam encaixar e como será fabricada [C2].

- **Usar para:** pontas de dedo, suportes de câmera, caixas da eletrônica, encaixes da base e do braço.
- **Não usar para:** garantir que o braço ou o chassi aguentam. O teste de esforço olha uma peça por vez e não considera juntas, tombamento nem pancada [C2].
- **Guardar:** em 3MF para imprimir e em STEP para editar, em `projetos/rover_agricultor/modelos_3d/`.

### O pedido do rover completo

O texto pronto para colar está em [pedido_3d_builds.md](modelos_3d/rover_completo/pedido_3d_builds.md), com 6 arquivos para anexar. Ele separa o que já está decidido do que é proposta, que o 3D Builds pode melhorar.

O resultado é um projeto **para revisar**, ainda não para mandar fabricar. Dele, a primeira peça que vale imprimir é a **ponta do dedo**: é a que toca na planta e a mais barata de testar.

## 9. O caminho em fases

O braço vem primeiro, porque é ele que faz o rover. O avanço é por critério, não por data.

| Fase | O que se faz | Sinal verde para seguir (metas nossas) |
|---|---|---|
| **0. Observar** | Roça de teste. Fazer o manejo **com uma pinça na mão**, para descobrir o que dois dedos conseguem | Saber quais tarefas dão certo com dois dedos e em que ponto travam |
| **1. Braço de mesa** | SO-101. Ensinar a pegar uma muda e a quebrar um broto em galho já cortado | Acertar 9 em cada 10 |
| **2. reBot no carrinho** | reBot sobre um carrinho empurrado à mão, ligado na tomada, na roça, já com a capa contra poeira | **A mesma mão faz 3 tarefas**, sem trocar de ferramenta: pôr a muda, levar a fita e desbrotar |
| **3. Base** | Chassi no controle remoto, sem braço | 500 m na terra da roça, com 20 kg, e virar na cabeceira, sem atolar. Parada de emergência funciona 10 vezes em 10 |
| **4. Rover completo** | O mesmo reBot sobre a base, no extensor, no tomate | Uma leira inteira cuidada pelo rover, sem nenhum caule principal quebrado |
| **5. Prova de generalista** | **Outra cultura, sem mudar nenhuma peça.** Só ensinando | Nova tarefa aprendida só com demonstrações |
| **6. Módulos** | Só se fizerem falta | O rover continua trabalhando sem eles |

As fases 2 e 3 podem trocar de ordem conforme o dinheiro. A fase 2 vem antes porque, com tomada ao lado da roça, o braço já pode trabalhar **sem esperar a base ficar pronta**.

## 10. Dinheiro

Preços de 25/12/2026, sem frete e impostos de importação. Em branco é porque ainda não foi orçado.

| Fase | Item | Preço |
|---|---|---|
| **0** | Pinça de cozinha e itens da roça | R$ ___ |
| **1** | Kit carrinho segue-faixa com Arduino, para aprender o básico | Pista: R$ 279 [P1] |
| **1** | Braço SO-101, componentes do par: um que a pessoa move e outro que imita | US$ 230 [B2] |
| **1** | Impressão das peças no Fab Lab do SESI em Rio Preto | Gratuito em dia aberto, a confirmar [P2] |
| **2** | Braço reBot B601-DM com garra, kit para montar. Já montado, US$ 1.439 | US$ 1.197 [B1] |
| **2** | Braço-guia Star Arm 102, para ensinar | US$ 200 [B1] |
| **2** | Botão de parada com proteção do circuito | US$ 59,90 [B1] |
| **2** | Câmera USB e suporte do punho | US$ 35 [B1] |
| **2** | Dedos macios, o par | US$ 9,90 [B1] |
| **2** | Computador para a IA, capa contra poeira | R$ ___ |
| **3** | Bateria LiFePO4 24 V 50 Ah | Pista: R$ 2.500 a R$ 2.850 |
| **3** | Dois motores com redução, usados, de cadeira de rodas | Pista: R$ 1.400 a R$ 2.400 o par |
| **3** | Placa de controle compatível com ArduPilot | Pista: cerca de US$ 190 |
| **3** | Metalon, rodas, correntes, controle remoto, acionadores, carregador | R$ ___ |
| **4** | Extensor: tubo, lança, pino e serralheiro | R$ ___ |

**Soma do que tem preço:** cerca de **R$ 4,2 mil a R$ 5,5 mil, mais US$ 1.922**. O imposto sobre o braço importado pode pesar bastante e **precisa ser simulado antes da compra**. Até junho de 2027 dá para ficar só nas fases 0 e 1.

### Programa Centelha: onde se inscrever

É um concurso público que dá dinheiro, sem devolução, para transformar ideia em empresa.

| Pergunta | Resposta |
|---|---|
| **Vale onde a pessoa mora ou onde fica o terreno?** | **Onde a pessoa mora.** Em São Paulo, só podem participar pessoas "domiciliadas no estado de São Paulo" [F1]. Na Bahia, a regra é a mesma: residir na Bahia [F2] |
| **Então qual é a do Lucas?** | **São Paulo**, enquanto morar em Rio Preto. O terreno em Ibiassucê não muda isso, nem passar um mês lá |
| **E a empresa?** | Só é aberta se a ideia for aprovada, com sede em São Paulo [F1] |
| **Quanto?** | Até R$ 128 mil por projeto, mais bolsas [F1] |
| **Pode testar o rover na Bahia?** | As perguntas frequentes não proíbem nem autorizam. **A confirmar** com chamada-centelha@fapesp.br |
| **Atenção** | Um resumo do edital, feito por terceiros, cita dedicação mínima de **24 horas por semana** [F2]. Pesa para quem tem emprego. **A confirmar** no próximo edital |
| **Quando?** | A última edição encerrou. A próxima não tem data |

## 11. Riscos

| Risco | Resposta |
|---|---|
| A IA aprende a tarefa em um dia de sol e erra com sombra ou vento | Gravar demonstrações em horários e climas diferentes |
| **Confundir o caule principal com um broto** | Sem lâmina, limite de força e a regra da dúvida: sem certeza, não mexe |
| Folha esconde a estaca ou o broto | Câmera no punho, que olha por outro ângulo, e outra no alto da coluna |
| Braço importado quebra e a peça demora | Projeto aberto: imprimir a peça plástica e ter um motor de reserva |
| **Poeira:** o reBot foi feito para lugar limpo, e a garra corre em um trilho pequeno | Capa de tecido obrigatória e limpeza depois do uso, testadas na Fase 2. Se a garra travar, trocar por uma de dedos articulados |
| **Calor:** acima de 35 °C o fabricante pede menos peso e menos velocidade [B5] | Trabalhar nas horas frescas. Descansar o braço a cada 2 horas |
| O braço, dobrado para trás, bate na coluna | Limite de giro no programa, antes da primeira tarefa |
| A lança cai na troca de altura | Segundo pino e alça. Trocar sempre com o braço recolhido e desligado |
| O rover atola ou trava ao virar na terra fofa | Testar a curva na Fase 3 e virar na cabeceira |
| Garra de 18 cm enrosca na folhagem | Desbrotar com a planta nova. Testar garra mais estreita |
| Levar doença de um pé para outro | Lavar as pontas dos dedos a cada linha. Não mexer com a planta molhada |
| Tentar ensinar tudo de uma vez | Uma tarefa por vez, com o sinal verde da seção 9 |
| Alguém entrar no alcance do braço | Velocidade baixa, botão de parada no rover e na mão de quem acompanha |

## 12. Decisões em aberto para o Lucas

| Nº | Decisão | Recomendação |
|---|---|---|
| **1** | Comprar o SO-101 antes do reBot? | Sim, para errar no barato. Se o dinheiro apertar, dá para ir direto ao reBot |
| **2** | Qual a segunda cultura, para provar que é generalista? | Uma de muda pequena e ciclo curto, como alface |
| **3** | Qual o teto de gasto até junho de 2027? | Roça, kit de estudo e SO-101 |

## 13. As contas por trás das estimativas

As contas do reBot podem ser refeitas com [contas.py](ilustracoes/gerador/contas.py), que usa as medidas e os limites do modelo oficial.

| Conta | Premissas | Resultado |
|---|---|---|
| **Alcance em cada serviço** | Medidas e limites das juntas do modelo oficial [B3]. Leira com 20 cm de altura, a 70 cm do meio do rover. Lança de 35 cm. Mão em um ângulo possível para o serviço. Punho a até 45 cm da base do braço [B5] | Tabela da seção 2 |
| **Altura alcançada** | Extensor no alto, base do braço a 1 m | Até 1,90 m do chão |
| **Folga contra tombar** | Rover de 60 kg com peso a 35 cm do chão, 8% de inclinação lateral, extensor de 7 kg no alto, braço esticado para o lado mais baixo, puxando 2 kg | 4 vezes a 72 cm de largura. 3 vezes a 64 cm |
| **Esforço no extensor, parado** | Mesma posição, com os pesos do modelo oficial [B3] | 61 N·m na coluna e 32 N·m na ponta da lança. O pedido do 3D Builds testa com o dobro |
| **Fixação do braço na lança** | Chapa de aço de 1/4 de polegada, 4 parafusos M4 × 75 e peças do modelo oficial [B3] | 5 mm de rosca. Com chapa de 3/8 seriam 2 mm, pouco para prender |
| **Giro do extensor** | Volta completa de grau em grau, com o braço na posição de repouso de fábrica [B3] e as medidas do gerador | Livre de 70 cm para cima. A 50 cm, livre só dos lados |
| **Força para puxar, reBot** | Limites de pico do modelo oficial [B3]: 27 N·m nas três juntas grandes e 7 N·m nas do punho, já contando o peso do braço | 3,8 kg com a mão a 45 cm da base. 1,6 kg todo esticado |
| **Força no ombro** | Mão apontada para a frente, com o peso do braço | 13 a 20 N·m no limite recomendado, de 1,5 kg a 45 cm [B5]. 15 N·m esticado e sem peso |
| **Carga com a garra** | 1,5 kg [B1] menos os 0,5 kg da garra [B3] | Cerca de 1 kg |
| **Força para andar** | 80 kg, terra fofa, subida de 8% | 219 N, ou 22 N·m de cada lado. Com folga de 1,5, 33 N·m |
| **Força para virar no lugar** | 80 kg, terra fofa plana, atrito de 0,7 de lado, eixos a 70 cm. Conta simplificada | 48 N·m de cada lado a 72 cm de largura. 53 N·m a 64 cm |
| **Perda no fio** | 24 V, 8 A, 100 m, cobre de 2,5 mm² | 11 V |
| **Recarga solar no sítio** | Painel de 550 W, 4,64 kWh/m² por dia em junho, perdas de 30% | 1.786 Wh por dia |

## 14. Fontes

Consultadas em 25/12/2026.

| Código | Fonte |
|---|---|
| [T1] | ZAMBOLIM, L.; QUEZADO-DUVAL, A. M. (org.). *Produção integrada do tomateiro tutorado.* UFV e Embrapa Hortaliças, 2022, módulo 3. [PDF](https://ainfo.cnptia.embrapa.br/digital/bitstream/doc/1149470/1/Producao-Integrada-Tomate-Tutorado-Modulo-3-Apostila-compressed.pdf) |
| [T2] | *A cultura do tomateiro (para mesa).* Embrapa, Coleção Plantar 5, 1993: clima, época e Tabela 6. [PDF](https://www.infoteca.cnptia.embrapa.br/bitstream/doc/100643/1/00013220.pdf) |
| [T3] | Embrapa Hortaliças. *Orçamento da produção: tomate de mesa.* [Página](https://www.embrapa.br/en/hortalicas/tomate-de-mesa/custo-de-producao) |
| [T4] | CAPECHE, C. L. et al. *Sistema de tutoramento com fita plástica para tomateiros cultivados no campo.* Embrapa Solos, 1998. [PDF](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/335425/1/comunicadotec031998.pdf) |
| [T5] | *Cultivo da batata-doce.* Embrapa Hortaliças, Instruções Técnicas 7, 1987: leiras ou camalhões. [PDF](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/756782/1/Cultivo-da-batata-doce-1.pdf) |
| [R1] | *Vision-Language-Action Models for Agricultural Robotics: A Review Towards Embodied Intelligence.* Engineering, 2026. Lido o resumo. [Página](https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2026.06.021) |
| [R2] | HAFEZI, H. et al. *Robot Learning with Vision-Language-Action Models for Agricultural Manipulation.* 2026. Lido o resumo. [Artigo](https://arxiv.org/abs/2610.26717) |
| [R3] | *AgriCruiser: an open source agriculture robot for over-the-row navigation.* UCLA, 2025. [Artigo](https://arxiv.org/abs/2509.25056) |
| [R4] | FISET, J.-S. et al. *Effects of turning radius on skid-steered wheeled robot power consumption on loose soil.* 2021. Lido o resumo, com testes em areia. [Página](https://users.encs.concordia.ca/~kskoniec/publication/fiset2021effects/) |
| [B1] | Seeed Studio, loja oficial do reBot B601-DM, especificações e preços em 25/12/2026, com promoção de Natal: [montado](https://www.seeedstudio.com/reBot-Arm-B601-DM-p-6740.html), [kit para montar e acessórios](https://www.seeedstudio.com/reBot-Arm-B601-DM-Bundle.html), [garra](https://www.seeedstudio.com/reBot-Arm-B601-DM-Gripper-Kit-p-6751.html) e [dedo macio](https://www.seeedstudio.com/reBot-Soft-Gripper-p-6989.html) |
| [B2] | SO-101, lista de componentes e preços. [Página](https://physicalailab.io/en/so-101-robot-arm-kit-cost-buy-setup/) |
| [B3] | Seeed Studio, repositório oficial do reBot: modelo 3D, limites das juntas, lista de peças, garras e galeria da comunidade. Licença CERN-OHL-W 2.0. [GitHub](https://github.com/Seeed-Projects/reBot-DevArm) |
| [B4] | Seeed Studio, guia de início do B601-DM. [Página](https://wiki.seeedstudio.com/rebot_b601_dm_getting_started/) |
| [B5] | Seeed Studio, teste de desempenho do B601-DM: carga, raio de trabalho, temperatura e descanso. [GitHub](https://github.com/Seeed-Projects/reBot-DevArm/blob/main/hardware/reBot_B601_DM/performance_testing/Performance_Testing.md) |
| [A1] | LeRobot (Hugging Face), método ACT. [Página](https://huggingface.co/docs/lerobot/act) |
| [A2] | LeRobot (Hugging Face), modelo SmolVLA. [Página](https://huggingface.co/docs/lerobot/smolvla) |
| [A3] | *Universal Manipulation Interface (UMI).* [Página](https://umi-gripper.github.io/) |
| [A4] | ArduPilot Rover, reações automáticas a falhas. [Página](https://ardupilot.org/rover/docs/rover-failsafes.html) |
| [A5] | LeRobot (Hugging Face), página do reBot B601. [Página](https://huggingface.co/docs/lerobot/rebot_b601) |
| [E1] | NASA POWER, médias de 2001 a 2025: sol na região de Ibiassucê, temperatura e chuva em São José do Rio Preto. [Serviço](https://power.larc.nasa.gov/) |
| [M1] | Prusa Research, fichas de [PLA](https://help.prusa3d.com/article/pla_2062) e [PETG](https://help.prusa3d.com/article/petg_2059) |
| [C1] | Anthropic, lançamento do 3D Builds, 21/12/2026. [Página](https://claude.com/resources/articles/claude-3d-builds) |
| [C2] | Anthropic, *Get started with Claude 3D Builds.* [Página](https://support.claude.com/en/articles/19151300-get-started-with-claude-3d-builds) |
| [F1] | FAPESP, perguntas frequentes do Centelha 3 São Paulo. [Página](https://fapesp.br/18206/faq-centelha-iii-sp) |
| [F2] | Alerta Editais, resumos dos editais do Centelha 3 da [Bahia](https://alertaeditais.com.br/edital/edital-n-0242025-programa-nacional-de-apoio-a-oltu5/) e de [São Paulo](https://alertaeditais.com.br/edital/programa-nacional-de-apoio-a-geracao-de-empre-azc0m/). Não são os textos oficiais |
| [P1] | Kit segue-faixa com Arduino Uno, sensores, motores e baterias. Conteúdo lido na página, preço só na busca. [Loja](https://www.rsrobotica.com.br/kit-seguidor-de-linha-arduino) |
| [P2] | SESI Rio Preto, Fab Lab, notícia de 19/09/2018. [Página](https://riopreto.sesisp.org.br/noticia/conheca-o-fab-lab-de-sao-jose-do-rio-preto) |
| [P3] | Wokwi, simulador de Arduino e ESP32. [Página](https://docs.wokwi.com/) |
