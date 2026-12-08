"""Remplace des passages dans les cellules markdown d'un notebook (chaque ancien texte doit apparaître une seule fois).
Usage : python -I nb_remplacer.py notebook.ipynb remplacements.json"""
import json, sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
path, reps = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
nb = json.load(open(path, encoding="utf-8"))
for old, new in reps:
    hits = [c for c in nb["cells"] if c["cell_type"] == "markdown" and old in "".join(c["source"])]
    assert len(hits) == 1, (old, len(hits))
    src = "".join(hits[0]["source"]).replace(old, new)
    hits[0]["source"] = src.splitlines(keepends=True)
with open(path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(nb, f, ensure_ascii=False, indent=1, sort_keys=True); f.write("\n")
print("ok", len(reps))
