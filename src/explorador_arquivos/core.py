"""Connection graph over a personal-archive catalogue (stdlib only)."""
from collections import Counter

STR = {
 "en": dict(conn="connections", shared="shares", isolated="isolated — no shared people, places or tags",
   hub="Hub of the archive: {t} connects to {c} other item(s). Start stories there.",
   orphan="{t} is isolated; add people, places or tags so it can join the tree.",
   person="{name} appears in {c} item(s) — the most recurring person.",
   place="{name} anchors {c} item(s) — the most recurring place.",
   tag="Theme '{name}' threads through {c} item(s).",
   span="The archive spans {a}–{b}: {y} years of memory.",
   dense="Density {d}% of all possible links exist; richer tags grow more branches."),
 "pt": dict(conn="conexões", shared="compartilha", isolated="isolado — sem pessoas, lugares ou etiquetas em comum",
   hub="Centro do arquivo: {t} se conecta a {c} outro(s) item(ns). Comece as histórias por aí.",
   orphan="{t} está isolado; adicione pessoas, lugares ou etiquetas para ele entrar na árvore.",
   person="{name} aparece em {c} item(ns) — a pessoa mais recorrente.",
   place="{name} ancora {c} item(ns) — o lugar mais recorrente.",
   tag="O tema '{name}' atravessa {c} item(ns).",
   span="O arquivo cobre {a}–{b}: {y} anos de memória.",
   dense="Densidade de {d}% de todas as ligações possíveis; etiquetas mais ricas fazem crescer mais galhos."),
 "es": dict(conn="conexiones", shared="comparte", isolated="aislado: sin personas, lugares ni etiquetas en común",
   hub="Centro del archivo: {t} se conecta con {c} elemento(s) más. Empieza las historias por ahí.",
   orphan="{t} está aislado; añade personas, lugares o etiquetas para que entre en el árbol.",
   person="{name} aparece en {c} elemento(s): la persona más recurrente.",
   place="{name} ancla {c} elemento(s): el lugar más recurrente.",
   tag="El tema '{name}' atraviesa {c} elemento(s).",
   span="El archivo abarca {a}–{b}: {y} años de memoria.",
   dense="Densidad del {d}% de todos los enlaces posibles; etiquetas más ricas hacen crecer más ramas."),
}

DEMO = [{'id': 'carta-avo', 'title': "Grandmother's letter", 'year': 1958, 'tags': ['family', 'migration'], 'people': ['Rosa', 'Manuel'], 'places': ['Lisbon']}, {'id': 'foto-porto', 'title': 'Harbour photograph', 'year': 1962, 'tags': ['migration', 'work'], 'people': ['Manuel'], 'places': ['Lisbon', 'Santos']}, {'id': 'passagem', 'title': 'Ship ticket stub', 'year': 1961, 'tags': ['migration', 'travel'], 'people': ['Rosa', 'Manuel'], 'places': ['Santos']}, {'id': 'receita-bolo', 'title': 'Orange cake recipe', 'year': 1975, 'tags': ['family', 'food'], 'people': ['Rosa'], 'places': ['Santos']}, {'id': 'diario-escola', 'title': 'School diary', 'year': 1988, 'tags': ['school', 'family'], 'people': ['Clara'], 'places': ['Santos']}, {'id': 'bilhete-teatro', 'title': 'Theatre ticket', 'year': 1994, 'tags': ['culture'], 'people': ['Clara', 'João'], 'places': ['São Paulo']}, {'id': 'cartao-postal', 'title': 'Postcard from the mountains', 'year': 2001, 'tags': ['travel'], 'people': ['João'], 'places': ['Campos do Jordão']}, {'id': 'chave-antiga', 'title': 'Unlabelled brass key', 'year': None, 'tags': [], 'people': [], 'places': []}]

def _strs(v):
    return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []

def validate(data):
    arr = data if isinstance(data, list) else (data.get("items") if isinstance(data, dict) else None)
    if not isinstance(arr, list) or not arr:
        raise ValueError("expected a non-empty array of items")
    out = []
    for i, raw in enumerate(arr):
        if not isinstance(raw, dict) or not raw.get("title"):
            raise ValueError(f"item {i}: missing title")
        year = raw.get("year")
        out.append({
            "id": raw.get("id") if isinstance(raw.get("id"), str) else f"item-{i+1}",
            "title": str(raw["title"]),
            "year": year if isinstance(year, int) else None,
            "tags": _strs(raw.get("tags")), "people": _strs(raw.get("people")),
            "places": _strs(raw.get("places")),
        })
    return out

def _attrs(it):
    return ({("tag", x) for x in it["tags"]} | {("person", x) for x in it["people"]}
            | {("place", x) for x in it["places"]})

def explore(data, lang="en"):
    items = validate(data)
    t = STR.get(lang, STR["en"])
    attrs = [_attrs(it) for it in items]
    neighbours = [dict() for _ in items]
    links = 0
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            shared = attrs[i] & attrs[j]
            if shared:
                links += 1
                neighbours[i][j] = shared
                neighbours[j][i] = shared
    ranked = []
    for i, it in enumerate(items):
        degree = len(neighbours[i])
        weight = sum(len(s) for s in neighbours[i].values())
        score = min(100, degree * 14 + weight * 4)
        shared_names = sorted({v for s in neighbours[i].values() for _, v in s})
        detail = (f"{degree} {t['conn']} · {t['shared']}: {', '.join(shared_names)}"
                  if degree else t["isolated"])
        title = it["title"] + (f" ({it['year']})" if it["year"] else "")
        ranked.append({"id": it["id"], "title": title, "detail": detail,
                       "score": score, "degree": degree})
    ranked.sort(key=lambda x: (-x["degree"], -x["score"], x["title"]))
    isolated = [r for r in ranked if r["degree"] == 0]
    pairs = len(items) * (len(items) - 1) // 2
    density = round(100 * links / pairs) if pairs else 0
    notes = []
    if ranked and ranked[0]["degree"]:
        notes.append(t["hub"].format(t=ranked[0]["title"], c=ranked[0]["degree"]))
    for r in isolated[:2]:
        notes.append(t["orphan"].format(t=r["title"]))
    for key, field in (("person", "people"), ("place", "places"), ("tag", "tags")):
        c = Counter(v for it in items for v in it[field])
        if c:
            name, count = sorted(c.items(), key=lambda kv: (-kv[1], kv[0]))[0]
            if count >= 2:
                notes.append(t[key].format(name=name, c=count))
    years = [it["year"] for it in items if it["year"]]
    if len(years) >= 2:
        notes.append(t["span"].format(a=min(years), b=max(years), y=max(years) - min(years)))
    notes.append(t["dense"].format(d=density))
    return {"agente": "ara1318", "total": len(items), "score": density,
            "alerts": len(isolated), "items": ranked, "notes": notes,
            "links": links, "density": density}
