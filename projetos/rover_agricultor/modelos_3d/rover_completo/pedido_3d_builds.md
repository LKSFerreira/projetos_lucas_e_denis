Anexe os 5 arquivos desta pasta (2 de peça 3D e 3 imagens), depois copie e cole:

```text
Projete no 3D Builds o rover agrícola completo "Agricultover", como uma montagem de peças separadas,
com nome em cada peça. Ele anda entre linhas de tomate e um braço robótico faz o trabalho: planta a
muda, leva o fitilho nas estacas, quebra brotos e tira mato pequeno.
Quero o projeto inteiro. Partes compradas entram como volume simples, no tamanho certo. As partes que
a gente fabrica entram com furos, encaixes e parafusos.

ANEXOS
- 00_visao_geral.png: o rover que eu quero. Siga esta aparência.
- 01_alcance_do_braco.png: o extensor embaixo e no alto.
- 02_a_mao_faz_o_trabalho.png: a garra e as pontas de dedo. Ignore os parafusos laterais dos dedos.
- braco_rebot_b601_dm.stl: o braço oficial, em mm, já na posição certa dentro do rover, com o
  extensor a 750 mm. Não redesenhe nem mova: monte o rover em volta dele.
  Ele vem com os dedos originais. Mostre as nossas pontas de dedo separadas, ao lado do rover.
- 01_Finger.step: o dedo original da garra, para copiar o encaixe.

COORDENADAS (mm): X para a frente, Y para a esquerda, Z para cima. Z = 0 é o chão.
X = 0 e Y = 0 é o meio do rover.

COMPRADO PRONTO
- Braço reBot Arm B601-DM: 4,5 kg. Centro da base em X 350, Y 0, Z 750 no STL.
- 4 rodas de 400 de diâmetro e 120 de largura. Eixos a 700 um do outro. 600 entre os centros das
  rodas esquerda e direita.
- 2 motores com redução, de cadeira de rodas, um de cada lado. Cada um move as duas rodas do seu
  lado por corrente com tampa contra terra. O rover vira girando um lado mais que o outro.
- Bateria de 24 V e 50 Ah: 300 x 215 x 165, embaixo do chassi, com o centro em Z 262.
- 2 câmeras: uma no alto da coluna e uma na frente do chassi. A do punho já está no STL.
- Botão de parada vermelho, luz de aviso e rolo de fitilho.

A GENTE FABRICA
1. Chassi de tubo de aço quadrado 40 x 40, parafusado: 2 tubos de 920 no comprimento, em Y = +165 e
   -165, e 4 travessas, com o centro em Z 375. Os tubos dos eixos correm um dentro do outro e travam
   com pino, para a largura total ir de 720 a 920. Motor e corrente andam junto com o seu lado.
2. Chapa de cima: 940 x 430 x 8, com o topo em Z 482 e furos de 12 em grade, a cada 50. Nela se
   prendem todos os módulos.
3. Extensor do braço, em aço:
   - coluna: tubo de 56 de diâmetro, em X 0 e Y 0, da chapa até Z 1150, com flange parafusado no
     chassi, e não só na chapa;
   - luva que corre e gira 360 graus na coluna, com lança de tubo 50 x 40. O meio da lança até o
     centro da base do braço dá 350;
   - na ponta da lança, uma chapa de 160 x 218 onde o braço se apoia. A base do braço mede 140 x 200
     e não tem furos para isso: prenda com 4 presilhas parafusadas nos cantos;
   - pino de trava, solto à mão, que segura a altura e o giro ao mesmo tempo. Alturas da base do
     braço: 500, 750 e 1000. O giro trava pelo menos nas posições frente, esquerda, direita e trás.
   Não use trilho nem motor no extensor. Tem muita terra e poeira.
4. Pontas de dedo, 2 iguais, com o encaixe do 01_Finger.step (coordenadas do próprio arquivo):
   - 4 furos passantes de 3,2, em X = -0,8 e -10,8 e Y = 8,12 e -6,88, entrando pela base em Z = 0.
     Altura total de 64,8;
   - a face que segura é a LISA, em X = 14,03. Nada passa desse plano;
   - suporte rígido em PETG e ponta macia trocável em TPU, com 15 de largura e forma de polegar;
   - canaleta na face que segura, a 23 da extremidade, com 5 de altura e 2,5 de fundo, para o fitilho;
   - extremidade fina como unha, sem fio de corte.
5. Módulos que se prendem na grade e saem sem ferramenta: bandeja de mudas de 245 x 380 x 45 na frente
   e suporte do rolo de fitilho atrás.
6. Caixa da eletrônica atrás, 150 x 250 x 85, fechada contra poeira e respingo.
7. Painéis claros nas laterais, na frente e atrás, com o nome AGRICULTOVER em verde nas laterais e um
   filete laranja.

REGRAS
- Peso total de até 80 kg, com a bateria no ponto mais baixo. Vão livre do chão de uns 180.
- Nada de lâmina. Nenhum trilho novo.
- Toda peça sai com duas chaves. Use poucos tamanhos de parafuso.
- Fabricação: metalon e chapa cortados, furados e parafusados por um serralheiro comum. Peças
  impressas em FDM, bico de 0,4, em PETG, e só a ponta macia em TPU.

ORDEM: chassi e rodas, chapa e extensor, braço, módulos e painéis, pontas de dedo.
Siga até o fim sem parar em cada etapa. Se algo não couber, me avise em vez de mudar o encaixe.

NO FIM, me mostre:
- a montagem inteira, com o braço no lugar;
- se alguma peça bate em outra com o extensor nas 3 alturas e girando 360 graus;
- a lista de peças, separando o comprado do fabricado, com medidas de corte e parafusos;
- o passo a passo da montagem;
- teste de esforço da lança, da coluna e do flange, com 6 kg na ponta da lança e mais 2 kg puxando
  para baixo a 767 da base do braço;
- o que você assumiu e o que eu preciso conferir antes de fabricar.
```
