"""Cherche les traces d'agent IA dans un dépôt ou un dossier : commits (auteurs, messages, lignes
Co-Authored-By), fichiers suspects, motifs dans le texte, notebooks, métadonnées des PDF et des
documents Office (docx, pptx, xlsx).

Usage : python -I chercher_traces.py <dossier> [--tout]
  --tout : affiche aussi les signaux faibles (agent, prompt, assistant, llm), utiles seulement si le
           projet ne porte pas sur ces sujets.
Fonctionne sous Windows, macOS et Linux, avec des chemins qui contiennent des espaces.
"""
import json
import os
import re
import subprocess
import sys
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

racine = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "."
tout = "--tout" in sys.argv

# Signaux forts : presque toujours une trace à enlever.
FORTS = re.compile(
    r"codex|claude|anthropic|openai|chatgpt|copilot|gemini|cursor\.sh|as an ai|en tant qu.ia"
    r"|l.utilisateur|the user (asked|wants|requested)|à la demande|at the user.s request"
    r"|generated (by|with)|généré (par|avec)|aucun courriel|n.est inventée|fabriquer"
    r"|à compléter|à préciser|to be completed|tbd\b|placeholder|lorem ipsum"
    r"|drive\.google|gtx \d|rtx \d|[a-z]:\\users\\|/users/[a-z]|/home/[a-z]",
    re.I,
)
# Marqueurs de travail non fini, en majuscules seulement (une variable « todo » est normale).
MAJ = re.compile(r"\bTODO\b|\bFIXME\b|\bXXX\b")
# Signaux faibles : normaux dans un projet de LLM ou d'apprentissage par renforcement.
FAIBLES = re.compile(r"\bagents?\b|\bprompts?\b|\bassistant\b|\bllms?\b", re.I)
FICHIERS = re.compile(
    r"agent|claude|codex|copilot|cursor|\bllm|prompt|verification|audit|manifest|sha256|archive/"
    r"|drive_downloads|\.joblib$|\.pkl$|__pycache__|\.ipynb_checkpoints|\.cursorrules|\.aider",
    re.I,
)
TEXTE = {".md", ".txt", ".py", ".r", ".tex", ".bib", ".rst", ".csv", ".json", ".yml", ".yaml",
         ".toml", ".cfg", ".ini", ".html", ".js", ".ts", ".sh", ".gitattributes", ".gitignore"}
EXCLUS = {".git", "node_modules", ".venv", "venv", "env", "__pycache__", ".ipynb_checkpoints"}


def git(*args):
    try:
        r = subprocess.run(["git", "-C", racine, *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        return r.stdout if r.returncode == 0 else None
    except FileNotFoundError:
        return None


def fichiers():
    sortie = git("ls-files", "-z")
    if sortie is not None:
        return [f for f in sortie.split("\0") if f]
    liste = []
    for d, sous, noms in os.walk(racine):
        sous[:] = [s for s in sous if s not in EXCLUS]
        for n in noms:
            liste.append(os.path.relpath(os.path.join(d, n), racine).replace("\\", "/"))
    return liste


def lire(chemin):
    try:
        with open(os.path.join(racine, chemin), encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


def titre(t):
    print(f"\n== {t}")


# 1. Historique Git
if git("rev-parse", "--git-dir") is not None:
    titre("auteurs des commits")
    auteurs = {}
    for l in (git("log", "--all", "--format=%an <%ae>") or "").splitlines():
        auteurs[l] = auteurs.get(l, 0) + 1
    for a, n in sorted(auteurs.items(), key=lambda x: -x[1]):
        print(f"{n:5d}  {a}")
    titre("commits suspects (titre ou corps : Co-Authored-By, Generated with, nom d'outil)")
    log = git("log", "--all", "--format=%h%x1f%s%x1f%b%x1e") or ""
    vus = 0
    for bloc in log.split("\x1e"):
        parts = bloc.strip().split("\x1f")
        if len(parts) < 2:
            continue
        h, sujet, corps = parts[0], parts[1], parts[2] if len(parts) > 2 else ""
        if re.search(r"co-authored-by|generated with|claude|codex|copilot|chatgpt|cursor|🤖", sujet + corps, re.I):
            ligne = next((l for l in corps.splitlines() if re.search(r"co-authored|generated|🤖", l, re.I)), "")
            print(f"{h} {sujet[:80]}  {ligne.strip()[:80]}")
            vus += 1
    if not vus:
        print("(aucun)")
    print("Rappel : supprimer un fichier ou une ligne ne l'enlève pas de l'historique.")
else:
    titre("pas de dépôt Git : analyse des fichiers du dossier seulement")

liste = fichiers()

# 2. Fichiers suspects
titre("fichiers suspects")
sus = [f for f in liste if FICHIERS.search(f)]
print("\n".join(sus) if sus else "(aucun)")

# 3. Motifs dans les fichiers texte
titre("signaux forts dans les fichiers texte")
faibles = {}
tirets = {}
for f in liste:
    ext = os.path.splitext(f)[1].lower() or os.path.basename(f).lower()
    if ext not in TEXTE:
        continue
    for i, l in enumerate(lire(f).splitlines(), 1):
        if FORTS.search(l) or MAJ.search(l):
            print(f"{f}:{i}: {l.strip()[:160]}")
        if FAIBLES.search(l):
            faibles.setdefault(f, []).append((i, l.strip()[:160]))
        n = l.count("—") + l.count("≈")
        if n:
            tirets[f] = tirets.get(f, 0) + n

# 4. Notebooks
titre("notebooks (texte des cellules et métadonnées)")
MOTIFS_NB = re.compile(FORTS.pattern + r"|change tout|plausible|—|≈|(?-i:\bTODO\b)", re.I)
for f in liste:
    if not f.endswith(".ipynb"):
        continue
    try:
        nb = json.loads(lire(f))
    except ValueError:
        print(f"{f} : notebook illisible")
        continue
    meta = nb.get("metadata", {})
    if "colab" in meta:
        print(f"{f} : métadonnées Colab présentes")
    for i, c in enumerate(nb.get("cells", [])):
        src = "".join(c.get("source", []))
        for m in MOTIFS_NB.finditer(src):
            if m.group(0) in ("—", "≈"):
                tirets[f] = tirets.get(f, 0) + 1
                continue
            print(f"{f} cellule {i} : {src[max(0, m.start() - 60):m.end() + 60]}".replace("\n", " "))
        if FAIBLES.search(src):
            faibles.setdefault(f, []).append((f"cellule {i}", ""))
        if c.get("metadata", {}).get("execution"):
            print(f"{f} cellule {i} : horodatage nbconvert (scripts/nb_nettoyer.py)")

titre("tirets cadratins « — » et « ≈ » (à remplacer par « - », « : » ou « environ »)")
print("\n".join(f"{n:4d}  {f}" for f, n in sorted(tirets.items(), key=lambda x: -x[1])) or "(aucun)")

titre("signaux faibles (agent, prompt, assistant, llm)")
if tout:
    for f, occ in faibles.items():
        for i, l in occ[:10]:
            print(f"{f}:{i}: {l}")
else:
    for f, occ in faibles.items():
        print(f"{len(occ):4d}  {f}")
    print("Normal si le projet porte sur les LLM ou l'apprentissage par renforcement. Détail : --tout")

# 5. Métadonnées des documents
titre("métadonnées des PDF et documents Office")


def meta_pdf(chemin):
    try:
        import fitz  # PyMuPDF, facultatif
        d = fitz.open(chemin)
        m = {k: v for k, v in d.metadata.items() if v and k in ("author", "creator", "producer", "title")}
        d.close()
        return m
    except ImportError:
        brut = open(chemin, "rb").read()
        m = {}
        for cle in (b"Author", b"Creator", b"Producer", b"Title"):
            r = re.search(rb"/" + cle + rb"\s*\(([^)]{0,200})\)", brut)
            if r:
                m[cle.decode().lower()] = r.group(1).decode("latin-1", "replace")
        return m
    except Exception as e:
        return {"erreur": str(e)}


def meta_office(chemin):
    m = {}
    try:
        with zipfile.ZipFile(chemin) as z:
            for nom in ("docProps/core.xml", "docProps/app.xml"):
                if nom in z.namelist():
                    xml = z.read(nom).decode("utf-8", "replace")
                    for cle in ("dc:creator", "cp:lastModifiedBy", "Application", "Company", "dc:title"):
                        r = re.search(rf"<{cle}>([^<]*)</{cle}>", xml)
                        if r and r.group(1).strip():
                            m[cle.split(":")[-1]] = r.group(1).strip()
    except (zipfile.BadZipFile, OSError) as e:
        m["erreur"] = str(e)
    return m


docs = [f for f in liste if f.lower().endswith((".pdf", ".docx", ".pptx", ".xlsx"))]
for f in docs:
    chemin = os.path.join(racine, f)
    m = meta_pdf(chemin) if f.lower().endswith(".pdf") else meta_office(chemin)
    alerte = "  <-- à vérifier" if re.search(r"codex|claude|chatgpt|openai|assist|ai\b|ia\b", " ".join(m.values()), re.I) else ""
    print(f"{f} : {m or '(pas de métadonnées)'}{alerte}")
if not docs:
    print("(aucun)")
