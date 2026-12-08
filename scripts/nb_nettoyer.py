"""Enlève les métadonnées d'exécution automatique (horodatages iopub de nbconvert) des cellules.
Les sorties sont gardées. Usage : python -I nb_nettoyer.py <notebook.ipynb> [...]"""
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

for path in sys.argv[1:]:
    with open(path, encoding="utf-8") as f:
        nb = json.load(f)
    for c in nb["cells"]:
        c.get("metadata", {}).pop("execution", None)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(nb, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write("\n")
    print("nettoyé :", path)
