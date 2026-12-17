<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1318 logo"></p>

# ARA 1318 · Explorador de Arquivos Pessoais

**A árvore que seu arquivo escondia — cultivada localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

O ARA 1318 lê o catálogo de um arquivo pessoal e monta seu grafo de conexões: itens que compartilham pessoas, lugares ou etiquetas são ligados, centros e pontes são ordenados, órfãos isolados são sinalizados e curiosidades (o maior intervalo de tempo, o tema mais movimentado, a pessoa que aparece em tudo) são relatadas.

## O que faz

- Grafo de conexões por pessoas, lugares e etiquetas em comum
- Ranking de centros e alertas de itens isolados
- Curiosidades: pessoa/lugar/etiqueta mais frequente e intervalo do arquivo
- Painel, CLI e READMEs trilíngues EN/PT/ES; API local em 127.0.0.1:13180

## Como funciona a pontuação

Dois itens se conectam quando compartilham ao menos uma pessoa, lugar ou etiqueta; o peso da ligação conta os atributos em comum. A nota de um item cresce com o número de vizinhos e o peso total (teto 100). A densidade compara as ligações existentes com todos os pares possíveis.

## Demonstração offline

A demonstração é determinística e offline: dados fictícios fixos, data de referência fixa (2026-12-17). Nunca toca a rede.

| Item da demonstração | Conexões |
|---|---|
| Ship ticket stub (1961) | 5 connections |
| Grandmother's letter (1958) | 4 connections |
| Unlabelled brass key | 0 — isolated |

![O painel local](assets/print.png)

![Gráfico gerado pelo próprio código](assets/grafico.svg)

## Como rodar

```sh
./bin/ara1318 demo            # deterministic offline demo (JSON)
./bin/ara1318 explore exemplo/itens.json   # analyse your own file
./bin/ara1318 grafico assets/grafico.svg
./bin/ara1318 serve           # http://127.0.0.1:13180
./bin/ara1318 --version
make check                   # tests + chart diff + demo + example
```

O painel é trilíngue (EN padrão, seletor PT/ES com preferência salva) e a CLI aceita `--lang en|pt|es` para notas e detalhes.

## Formato de entrada

Um array JSON (ou `{"items": [...]}`) de itens com `id`, `title`, `year` (pode ser nulo), `tags`, `people` e `places`.

```json
[
  {
    "id": "carta-avo",
    "title": "Grandmother's letter",
    "year": 1958,
    "tags": [
      "family",
      "migration"
    ],
    "people": [
      "Rosa",
      "Manuel"
    ],
    "places": [
      "Lisbon"
    ]
  },
  {
    "id": "foto-porto",
    "title": "Harbour photograph",
    "year": 1962,
    "tags": [
      "migration",
      "work"
    ],
    "people": [
      "Manuel"
    ],
    "places": [
      "Lisbon",
      "Santos"
    ]
  },
  {
    "id": "passagem",
    "title": "Ship ticket stub",
    "year": 1961,
    "tags": [
      "migration",
      "travel"
    ],
    "people": [
      "Rosa",
      "Manuel"
    ],
    "places": [
      "Santos"
    ]
  },
  {
    "id": "receita-bolo",
    "title": "Orange cake recipe",
    "year": 1975,
    "tags": [
      "family",
      "food"
    ],
    "people": [
      "Rosa"
    ],
    "places": [
      "Santos"
    ]
  },
  {
    "id": "diario-escola",
    "title": "School diary",
    "year": 1988,
    "tags": [
      "school",
      "family"
    ],
    "people": [
      "Clara"
    ],
    "places": [
      "Santos"
    ]
  },
  {
    "id": "bilhete-teatro",
    "title": "Theatre ticket",
    "year": 1994,
    "tags": [
      "culture"
    ],
    "people": [
      "Clara",
      "João"
    ],
    "places": [
      "São Paulo"
    ]
  },
  {
    "id": "cartao-postal",
    "title": "Postcard from the mountains",
    "year": 2001,
    "tags": [
      "travel"
    ],
    "people": [
      "João"
    ],
    "places": [
      "Campos do Jordão"
    ]
  },
  {
    "id": "chave-antiga",
    "title": "Unlabelled brass key",
    "year": null,
    "tags": [],
    "people": [],
    "places": []
  }
]
```

## API local

| Route | Description |
|---|---|
| `GET /` | Trilingual dashboard (EN default, PT/ES selector, preference saved) |
| `GET /api/health` | `{"ok":true,"agente":"ara1318","porta":13180}` |
| `GET /api/demo?lang=en\|pt\|es` | Deterministic demo result |
| `POST /api/explore?lang=en\|pt\|es` | Analyse a JSON body in the input format |

## Testes

```sh
make test
```

Os testes cobrem a pontuação do núcleo, a validação, a demonstração determinística, o gráfico, a API local e os três idiomas (dicionários EN/PT/ES com chaves idênticas, seletor de idioma com preferência salva e os três READMEs linkados).

## Privacidade

O servidor escuta só em `127.0.0.1`. Sem telemetria, sem CDN, sem chamadas externas, zero dependências — só a biblioteca padrão. Seus dados ficam na sua máquina.

## Limites honestos

As conexões são tão boas quanto o catálogo: itens sem etiquetas, pessoas ou lugares parecem isolados mesmo quando importam, e nomes são comparados literalmente ("Rosa" e "rosa" diferem). Ele sugere onde olhar — não prova parentesco, autoria nem datas.

## Licença

MIT — veja [LICENSE](LICENSE).
