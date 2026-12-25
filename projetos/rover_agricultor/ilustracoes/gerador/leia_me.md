# Como gerar as pranchas de novo

As pranchas são fotos de um modelo 3D feito por código, com cotas e textos por cima. Para mudar uma medida, mude no código e gere outra vez.

| Arquivo | O que faz |
|---|---|
| `modelo_3d.py` | Base do rover, plantas, estacas, leiras |
| `rebot.py` | Monta o braço oficial, o extensor e as nossas pontas de dedo |
| `rebot_cinematica.py` | Calcula se o braço alcança cada ponto, com os limites reais das juntas |
| `contas.py` | Refaz as contas do reBot, do extensor e da tração que estão na seção 13 do [PRD.md](../../PRD.md) |
| `cenas.py` | Monta e fotografa cada cena |
| `prancha.py` e `pranchas.py` | Desenham as cotas, as tabelas e o carimbo |
| `baixar_rebot.py` | Baixa o modelo oficial do reBot |
| `montar_pedido.py` | Monta a [pasta de anexos](../../modelos_3d/rover_completo/) do pedido do 3D Builds |

## Passo a passo

Precisa de Windows com Edge, Python 3.13 e internet. As cenas todas levam cerca de 1 hora em um notebook comum.

```bash
pip install bpy==5.2.6 numpy pillow gmsh
python baixar_rebot.py
python cenas.py fotos
python pranchas.py fotos ..
python montar_pedido.py ../../modelos_3d/rover_completo
```

Para testar rápido, em poucos minutos, use `python cenas.py fotos --rascunho`. Para uma cena só, escreva o nome dela: `python cenas.py fotos fitacao`.

## Crédito

Braço: reBot Arm B601-DM, da Seeed Studio, [projeto aberto](https://github.com/Seeed-Projects/reBot-DevArm) sob licença CERN-OHL-W 2.0. As peças dele não ficam neste repositório.
