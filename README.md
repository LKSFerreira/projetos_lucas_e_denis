# Projeto Lucas e Denis

Repositório destinado à organização de documentos, mapeamentos, materiais de estudo e entregas do projeto piloto de criação de gado de corte, leite e pastagem (**Sítio Manga Velha** e **Sítio Mamoeiro**).

## Estrutura do Repositório

```text
.
├── certificados/
│   └── senar-mapeamento-propriedade-rural.pdf
├── documentos-propriedades/
│   └── sitio-mamoeiro/
│       ├── contrato-compra-e-venda-sitio-mamoeiro.pdf
│       ├── declaracao-individual-respeito-limites.pdf
│       └── mapa-georreferenciamento-sitio-mamoeiro.pdf
├── mapeamento-georreferenciamento/
│   ├── croqui-sitio-manga-velha-atualizado.jpg
│   ├── meus-lugares.kmz
│   └── sitio-manga-velha.kmz
├── materiais-estudo/
│   ├── embrapa/
│   │   ├── bovinos-de-corte-manual-orientacao.pdf
│   │   ├── cnpasa-2014-fa3.pdf
│   │   ├── livro-brs-capiacu-e-brs-kurumi.pdf
│   │   └── manejo-forrageiras-pastejo-bovinocultura-corte-doc-146-2024.pdf
│   └── senar-mapeamento-propriedade-rural/
│       ├── rascunho-modulo-1-aula-1.pdf
│       ├── senar-geo-apostila-modulo-1.pdf
│       ├── senar-geo-apostila-modulo-2.pdf
│       └── senar-geo-apostila-modulo-3.pdf
└── projetos/
    ├── curral-bovinos-corte-modulo-500.docx
    ├── projeto-integrador.pdf
    └── piloto-plantio-escalonado-em-talhoes/
        ├── 00-piloto-plantio-escalonado-em-talhoes.md
        ├── 01-compras-e-fornecedores.md
        ├── 02-campo-e-manejo.md
        ├── 03-registros-e-decisoes.md
        └── 04-inventario-300.md
```

## Descrição das Pastas

- **`projetos/`**: Entregas principais e planejamento técnico (projeto integrador, documento de curral para bovinos de corte e o piloto de plantio escalonado em talhões).
- **`mapeamento-georreferenciamento/`**: Croquis e arquivos `.kmz` (Google Earth) das propriedades e pontos de referência.
- **`documentos-propriedades/`**: Documentação jurídica e mapas de georreferenciamento organizados por propriedade.
- **`materiais-estudo/`**: Apostilas, manuais e anotações de referência da EMBRAPA e do curso do SENAR.
- **`certificados/`**: Certificados de conclusão de cursos relacionados ao projeto.

## Padrão de Nomenclatura

Todos os diretórios e arquivos seguem o padrão:
- Letras minúsculas (`kebab-case`)
- Sem espaços e sem acentos/caracteres especiais (para compatibilidade com GitHub, URLs e diferentes sistemas operacionais)

## Avisos Importantes para o GitHub

- **Privacidade**: A pasta `documentos-propriedades/` contém documentos pessoais/jurídicos (contrato de compra e venda, declaração de limites e mapa) e `certificados/` contém certificado pessoal. Recomenda-se manter o repositório como **privado** no GitHub ou adicionar essas pastas ao `.gitignore` caso deseje torná-lo público.
- **Arquivo grande (`meus-lugares.kmz` — ~67,8 MB)**: Esse arquivo contém 15 fotos em alta resolução embutidas. Ele ultrapassa o limite de aviso do GitHub (50 MB), embora ainda seja menor que o limite rígido (100 MB). Se for atualizar esse arquivo com frequência, considere usar [Git LFS](https://git-lfs.com/) ou armazenar as fotos separadamente.
