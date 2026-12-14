from itertools import product

fields = ("id", "context", "validity", "source")
values = {
    "id": ("A", "B"),
    "context": ("Q", "S"),
    "validity": ("V+", "V-"),
    "source": ("E1", "E2"),
}
histories = [dict(zip(fields, row))
             for row in product(*(values[f] for f in fields))]

def active(h):
    return h["validity"] == "V+"

def answer(view, h):
    common = ("P", "supplier")
    if view == "C":
        return common + (active(h),)
    if view == "O":
        return common + (h["id"], h["context"] == "Q", active(h))
    if view == "A":
        return common + (h["id"], h["context"], h["validity"], h["source"])
    raise ValueError(view)

def pairs_hidden(field):
    groups = {}
    for h in histories:
        key = tuple(h[f] for f in fields if f != field)
        groups.setdefault(key, []).append(h)
    pairs = [tuple(g) for g in groups.values()]
    assert len(pairs) == 8 and all(len(g) == 2 for g in pairs)
    return pairs

expected = {
    "id":       {"C": 0, "O": 8, "A": 8},
    "context":  {"C": 0, "O": 8, "A": 8},
    "validity": {"C": 8, "O": 8, "A": 8},
    "source":   {"C": 0, "O": 0, "A": 8},
}
for field in fields:
    pairs = pairs_hidden(field)
    got = {v: sum(answer(v, a) != answer(v, b) for a, b in pairs)
           for v in ("C", "O", "A")}
    assert got == expected[field], (field, got)
    def label(h):
        return "/".join(h[f] for f in fields)
    print(field, len(pairs), got)
    print("; ".join(label(a) + " <-> " + label(b) for a, b in pairs))

h1 = dict(id="A", context="Q", validity="V+", source="E1")
h2 = dict(id="B", context="S", validity="V+", source="E2")
assert answer("C", h1) == answer("C", h2)
assert answer("O", h1) != answer("O", h2)
assert answer("A", h1) != answer("A", h2)

h3 = dict(id="A", context="Q", validity="V+", source="E1")
h4 = dict(id="A", context="Q", validity="V+", source="E2")
assert answer("C", h3) == answer("C", h4)
assert answer("O", h3) == answer("O", h4)
assert answer("A", h3) != answer("A", h4)

h5 = dict(id="A", context="Q", validity="V+", source="E1")
h6 = dict(id="A", context="Q", validity="V-", source="E1")
assert all(answer(v, h5) != answer(v, h6) for v in ("C", "O", "A"))
print("histories", len(histories), "distinct single-field pairs", 32)
