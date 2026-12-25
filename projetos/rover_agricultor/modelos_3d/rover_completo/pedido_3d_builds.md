Anexe os 6 arquivos desta pasta (3 de peça 3D e 3 imagens), depois copie e cole:

```text
Projete no 3D Builds o rover agrícola completo "Agricultover", como uma montagem de peças separadas,
com nome em cada peça. Ele anda entre linhas de tomate e um braço robótico faz o trabalho: planta a
muda, leva o fitilho nas estacas, quebra brotos e tira mato pequeno.
Quero o projeto inteiro. Partes compradas entram como volume simples, no tamanho certo. As partes que
a gente fabrica entram com furos, encaixes e parafusos.

DECIDIDO, NÃO MUDE
- O rover é generalista, montado com partes prontas e peças simples de serralheiro.
- O braço é o reBot Arm B601-DM. Para alcançar mais, quem se estende é a base do braço, com um
  extensor preso no rover.
- A altura do extensor muda à mão, com pino. Sem motor, por enquanto.
- O extensor gira 360 graus. Nada de trilho no extensor, por causa da terra e da poeira.
- A mão em pinça faz o trabalho. Nada de lâmina.

PROPOSTA, PODE MELHORAR
Todas as outras medidas e soluções abaixo são um ponto de partida. Se achar solução melhor, use e me
diga o que mudou e por quê.

ANEXOS
- 00_visao_geral.png: o rover que eu quero. Siga esta aparência. Se a imagem e o texto discordarem,
  vale o texto.
- 01_alcance_do_braco.png: o extensor embaixo e no alto.
- 02_a_mao_faz_o_trabalho.png: a garra e as pontas de dedo.
- braco_trabalhando.stl e braco_recolhido.stl: o mesmo braço oficial, em mm, em duas posições, já no
  lugar dentro do rover com o extensor a 750. Não redesenhe o braço. Use o "trabalhando" na montagem e
  o "recolhido" para testar o giro. Quando o extensor gira ou muda de altura, o braço vai junto.
  Ele já vem sem a base de plástico de mesa e com os dedos originais. Mostre as nossas pontas de dedo
  separadas, ao lado do rover.
- 01_Finger.step: o dedo original da garra, para copiar o encaixe.

COORDENADAS (mm): X para a frente, Y para a esquerda, Z para cima. Z = 0 é o chão.
X = 0 e Y = 0 é o meio do rover, que também é o eixo da coluna do extensor.

COMPRADO PRONTO
- Braço reBot Arm B601-DM, cerca de 5 kg. Eixo da base em X 350, Y 0.
- 4 rodas de 400 de diâmetro e 120 de largura, com eixos a 700 um do outro.
- 2 motores com redução, de cadeira de rodas, 24 V, um de cada lado.
- Bateria de 24 V e 50 Ah: 300 x 215 x 165, embaixo do chassi, com o centro em Z 262.
- 2 câmeras: uma no alto da coluna e uma na frente do chassi. A do punho já está no STL.
- Botão de parada vermelho, luz de aviso e rolo de fitilho.

A GENTE FABRICA

1. Chassi de metalon 40 x 40, parede 2, parafusado:
   - 2 longarinas de 920, em Y = +145 e -145, com o centro em Z 375, e 5 travessas. A do meio fica em
     X = 0 e recebe o pé da coluna;
   - 6 montantes ligando as longarinas à chapa de cima. Sem eles sobram 79 de vazio.

2. Chapa de cima de 940 x 430, com o topo em Z 482 e furos de 12 em grade, a cada 50. Nela se prendem
   todos os módulos. Escolha o material e a espessura pelo peso, por exemplo alumínio de 4.

3. Tração, um módulo de cada lado, com 2 rodas, 1 motor e 1 corrente:
   - a corrente move as duas rodas do lado. O rover vira girando um lado mais que o outro;
   - motor acima de Z 215, tampa contra terra, esticador e alinhamento da corrente;
   - dimensione a redução para 55 N.m na roda, em cada lado. É a força que estimei para virar no lugar
     em terra fofa. Andando reto, são 22;
   - largura total regulável de 640 a 840, com pino. As imagens mostram 720. Em qualquer largura, os
     tubos que correm um dentro do outro têm pelo menos 100 de encaixe. Para caber, os tubos do lado
     esquerdo e do direito podem passar um ao lado do outro;
   - nem com 640 as rodas encostam no chassi ou nos painéis;
   - vão livre de pelo menos 150 em qualquer ponto.

4. Extensor do braço, em aço:
   - coluna: tubo redondo de 50,8 (2 polegadas), parede 3, até Z 1150. O pé é parafusado na travessa do
     meio, e a chapa de cima segura a coluna de novo;
   - luva de 125 de altura, com bucha de nylon e alça, que corre e gira na coluna;
   - lança: tubo 50 x 50, parede 3, soldado na luva. Do eixo da coluna ao eixo da base do braço são 350;
   - chapa do braço: aço de 6,35 (1/4), com 120 de largura, soldada embaixo da ponta da lança. O topo
     dela fica 14 acima da altura marcada, ou seja, em Z 764 nos arquivos STL. O braço é parafusado
     direto nela, por baixo, com os 4 parafusos M4 x 75 do próprio reBot: furos de 4,6, em X 350 +-32 e
     Y +-32. Com essa espessura, eles entram 5 na rosca do braço. Chapa mais grossa deixa pouca rosca.
     Use trava-rosca. Nada da lança passa abaixo da cabeça desses parafusos;
   - alturas marcadas de 500, 750 e 1000, com furos de 10 a cada 50 na coluna;
   - de 700 para cima, a lança gira 360 graus com o braço recolhido e trava de 90 em 90. Abaixo de 700,
     só trava virada para a esquerda ou para a direita, porque de frente e de trás ela bate nos módulos;
   - trava contra queda: luva, lança e braço pesam uns 8 kg e não podem cair quando o pino principal sai.
     Ponto de partida: um segundo pino logo abaixo da luva;
   - cabos do braço até a caixa da eletrônica por fora da coluna, porque os pinos atravessam por dentro,
     com folga para uma volta e um batente que impede a segunda;
   - argola do fitilho no alto da coluna, acima de Z 1130, para a luva não bater nela, e mais 4 argolas
     presas no braço com abraçadeira;
   - pontos para amarrar a capa de tecido que protege o braço da poeira. Não desenhe a capa.

5. Pontas de dedo, 2 iguais, com o encaixe do 01_Finger.step (coordenadas do próprio arquivo):
   - 4 furos de 3,2, em X = -0,8 e -10,8 e Y = 8,12 e -6,88, na base, em Z = 0. Cada furo tem rebaixo
     cônico de 6 de diâmetro e 90 graus, de Z 4,5 a 5,9. Deixe espaço para a chave;
   - altura total de 64,8. A face que segura é a LISA, em X = 14,03. Nada passa desse plano;
   - suporte rígido em PETG e ponta macia trocável em TPU, com 15 de largura e forma de polegar;
   - canaleta na face que segura, a 23 da extremidade, com 5 de altura e 2,5 de fundo, para o fitilho;
   - extremidade fina como unha, sem fio de corte.

6. Módulos que se prendem na grade e saem sem ferramenta: bandeja de mudas de 245 x 380 x 45 na frente e
   suporte do rolo de fitilho atrás. Nada em cima da chapa passa de Z 690, para a lança girar livre.

7. Caixa da eletrônica atrás, 150 x 250 x 85, fechada contra poeira e respingo.

8. Painéis claros nas laterais, na frente e atrás, com o nome AGRICULTOVER em verde nas laterais e um
   filete laranja.

REGRAS
- Peso total de até 80 kg. Some os pesos e me avise se passar. A bateria fica no ponto mais baixo.
- Toda peça sai com duas chaves. Use poucos tamanhos de parafuso.
- Use medidas de tubo e de chapa que se acham em ferragem no Brasil.
- Fabricação: metalon e chapa cortados, furados, soldados e parafusados por um serralheiro comum. Peças
  impressas em FDM, bico de 0,4, em PETG, e só a ponta macia em TPU.

ORDEM: chassi e tração, chapa e extensor, braço, módulos e painéis, pontas de dedo.
Siga até o fim sem parar em cada etapa. Se algo não couber, me avise em vez de mudar o encaixe.

NO FIM, ME MOSTRE
1. A montagem inteira, com o braço trabalhando.
2. O teste de giro, com o braço recolhido: 360 graus a 750 e a 1000, e só virado para os lados a 500.
   Diga qualquer peça que bata.
3. A zona proibida: onde o braço, dobrado para trás, pode bater na coluna.
4. O teste de esforço de cada peça, com estas cargas, que já são o dobro do que estimei parado:
   - coluna, pé e travessa do meio: momento de 130 N.m na altura da luva e 220 N para baixo;
   - lança e chapa do braço: momento de 65 N.m na chapa do braço e 140 N para baixo;
   - pino de trava: torção de 80 N.m em volta da coluna.
5. A lista de peças, separando o comprado do fabricado, com medidas de corte, parafusos e peso.
6. O passo a passo da montagem.
7. O que você assumiu, o que mudou da minha proposta e o que este teste não garante, como soldas,
   juntas, vibração, tombamento e curva na terra fofa.
```
