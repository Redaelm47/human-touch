"""Affiche le texte d'un notebook : cellules markdown, code et sorties texte (pour vérifier les chiffres).
Usage : python -I nb_texte.py <notebook.ipynb>"""
import json
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

nb = json.load(open(sys.argv[1], encoding="utf-8"))
for i, c in enumerate(nb["cells"]):
    print(f"\n======== [{i}] {c['cell_type'].upper()}")
    print("".join(c["source"]))
    for o in c.get("outputs", []):
        if o.get("output_type") == "stream":
            print(f"--- sortie ({o.get('name')}) :\n" + "".join(o["text"])[:4000])
        elif o.get("output_type") in ("execute_result", "display_data"):
            data = o.get("data", {})
            if "text/plain" in data:
                print("--- sortie :\n" + "".join(data["text/plain"])[:4000])
            if "image/png" in data:
                print("--- (figure)")
        elif o.get("output_type") == "error":
            print("--- ERREUR :", o.get("ename"), o.get("evalue"))
