<p align="center"><img src="assets/logo.svg" width="110" alt="ARA 1318 logo"></p>

# ARA 1318 · Explorador de Archivos Personales

**El árbol que tu archivo escondía, cultivado localmente.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![demo](assets/demo.gif)

ARA 1318 lee el catálogo de un archivo personal y construye su grafo de conexiones: los elementos que comparten personas, lugares o etiquetas se enlazan, los centros y puentes se ordenan, los huérfanos aislados se señalan y se relatan curiosidades (el mayor intervalo de tiempo, el tema más concurrido, la persona que aparece en todo).

## Qué hace

- Grafo de conexiones por personas, lugares y etiquetas en común
- Ranking de centros y alertas de elementos aislados
- Curiosidades: persona/lugar/etiqueta más frecuente e intervalo del archivo
- Panel, CLI y README trilingües EN/PT/ES; API local en 127.0.0.1:13180

## Cómo funciona la puntuación

Dos elementos se conectan cuando comparten al menos una persona, lugar o etiqueta; el peso del enlace cuenta los atributos en común. La nota de un elemento crece con su número de vecinos y el peso total (máximo 100). La densidad compara los enlaces existentes con todos los pares posibles.

## Demostración sin conexión

La demostración es determinista y sin conexión: datos ficticios fijos, fecha de referencia fija (2026-12-17). Nunca toca la red.

| Elemento de la demostración | Conexiones |
|---|---|
| Ship ticket stub (1961) | 5 connections |
| Grandmother's letter (1958) | 4 connections |
| Unlabelled brass key | 0 — isolated |

![El panel local](assets/print.png)

![Gráfico generado por el propio código](assets/grafico.svg)

## Cómo ejecutarlo

```sh
./bin/ara1318 demo            # deterministic offline demo (JSON)
./bin/ara1318 explore exemplo/itens.json   # analyse your own file
./bin/ara1318 grafico assets/grafico.svg
./bin/ara1318 serve           # http://127.0.0.1:13180
./bin/ara1318 --version
make check                   # tests + chart diff + demo + example
```

El panel es trilingüe (EN por defecto, selector PT/ES con preferencia guardada) y la CLI acepta `--lang en|pt|es` para notas y detalles.

## Formato de entrada

Un array JSON (o `{"items": [...]}`) de elementos con `id`, `title`, `year` (puede ser nulo), `tags`, `people` y `places`.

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

## Pruebas

```sh
make test
```

Las pruebas cubren la puntuación del núcleo, la validación, la demostración determinista, el gráfico, la API local y los tres idiomas (diccionarios EN/PT/ES con claves idénticas, selector de idioma con preferencia guardada y los tres README enlazados).

## Privacidad

El servidor escucha solo en `127.0.0.1`. Sin telemetría, sin CDN, sin llamadas externas, cero dependencias: solo la biblioteca estándar. Tus datos se quedan en tu máquina.

## Límites honestos

Las conexiones son tan buenas como el catálogo: los elementos sin etiquetas, personas o lugares parecen aislados aunque importen, y los nombres se comparan literalmente («Rosa» y «rosa» difieren). Sugiere dónde mirar: no prueba parentesco, autoría ni fechas.

## Licencia

MIT: consulta [LICENSE](LICENSE).
