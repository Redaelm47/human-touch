"""Vérifie que les chiffres cités dans le texte d'un notebook apparaissent dans ses sorties.

Pour chaque nombre d'une cellule markdown (0,94 ; 12.5 % ; 1 234), on cherche la même valeur dans les
sorties texte des cellules de code, en acceptant l'arrondi (0,94 trouve 0.9387). Les nombres absents
sont listés : ils viennent peut-être d'une autre exécution, du jeu de test, ou d'un calcul à la main.

Usage : python -I verif_chiffres.py <notebook.ipynb> [--min 2]
  --min : ignorer les nombres entiers inférieurs à cette valeur (par défaut 10 : numéros de question,
          « 2 modèles », etc.)
"""
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

chemin = sys.argv[1]
mini = float(sys.argv[sys.argv.index("--min") + 1]) if "--min" in sys.argv else 10
nb = json.load(open(chemin, encoding="utf-8"))

NOMBRE = re.compile(r"(?<![\w.,])-?\d{1,3}(?:[  ]\d{3})+(?:[.,]\d+)?|(?<![\w.,])-?\d+(?:[.,]\d+)?")


def valeur(s):
    s = s.replace(" ", "").replace(" ", "").replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


sorties = []
for c in nb["cells"]:
    for o in c.get("outputs", []):
        txt = "".join(o.get("text", [])) + "".join(o.get("data", {}).get("text/plain", []))
        txt += "".join(o.get("data", {}).get("text/html", []))
        for m in NOMBRE.finditer(txt):
            v = valeur(m.group(0))
            if v is not None:
                sorties.append(v)


def trouve(s, v):
    decimales = len(re.split(r"[.,]", s)[1]) if re.search(r"[.,]\d", s) else 0
    tol = 0.5 * 10 ** (-decimales) + 1e-12
    for w in sorties:
        if abs(w - v) <= tol or abs(w * 100 - v) <= tol or abs(w / 100 - v) <= tol / 100:
            return True
    return False


absents = 0
for i, c in enumerate(nb["cells"]):
    if c["cell_type"] != "markdown":
        continue
    src = "".join(c["source"])
    src_sans_maths = re.sub(r"\$[^$]*\$", " ", src)
    for m in NOMBRE.finditer(src_sans_maths):
        s = m.group(0)
        v = valeur(s)
        if v is None or (float(v).is_integer() and abs(v) < mini) or 1900 <= v <= 2100 and "." not in s and "," not in s:
            continue
        if not trouve(s, v):
            absents += 1
            ctx = src_sans_maths[max(0, m.start() - 50):m.end() + 50].replace("\n", " ")
            print(f"cellule {i} : {s}  ...{ctx}...")
print(f"\n{absents} nombre(s) du texte introuvable(s) dans les sorties ({len(sorties)} nombres dans les sorties).")
if absents:
    print("À vérifier un par un : sortie d'une autre exécution, calcul à la main (le montrer), ou erreur.")
