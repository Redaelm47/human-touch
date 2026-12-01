"""Repère les tics d'écriture d'IA dans un texte, en français ou en anglais.

Fichiers lus : .md, .txt, .tex, .rst, .html, .ipynb (cellules markdown), .docx, .pdf (si PyMuPDF est
installé). Un dossier est parcouru en entier.

Usage : python -I style.py <fichier ou dossier> [...] [--langue fr|en] [--detail]
  --langue : forcer la langue (sinon détection automatique par fichier)
  --detail : afficher toutes les lignes concernées, pas seulement les 25 premières

Ce script donne des indices, pas un verdict : un mot de la liste peut être normal dans son contexte.
Les compteurs servent à repérer ce qui revient trop souvent.
"""
import json
import os
import re
import statistics
import sys
import zipfile

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

args = [a for a in sys.argv[1:] if not a.startswith("--")]
langue_forcee = None
if "--langue" in sys.argv:
    i = sys.argv.index("--langue")
    langue_forcee = sys.argv[i + 1] if i + 1 < len(sys.argv) else None
    args = [a for a in args if a != langue_forcee]
detail = "--detail" in sys.argv

TICS_EN = [
    r"delve[sd]?|delving", r"tapestry", r"testament to", r"seamless(ly)?", r"leverag(e|es|ed|ing)",
    r"robust(ness)?", r"crucial(ly)?", r"pivotal", r"intricate", r"multifaceted", r"holistic",
    r"comprehensive", r"nuanced?", r"landscape", r"realm", r"underscor(e|es|ed|ing)",
    r"showcas(e|es|ed|ing)", r"foster(s|ed|ing)?", r"elevat(e|es|ed|ing)", r"navigat(e|es|ing)",
    r"embark(s|ed)?", r"journey", r"unlock(s|ed|ing)?", r"harness(es|ed|ing)?", r"streamlin(e|ed|es|ing)",
    r"cutting-edge", r"game[- ]changer", r"paramount", r"meticulous(ly)?", r"noteworthy", r"notably",
    r"moreover", r"furthermore", r"additionally", r"in conclusion", r"in summary", r"to summari[sz]e",
    r"it(?: is|'s) worth (noting|mentioning)", r"it is important to (note|highlight)",
    r"plays? an? (crucial|key|pivotal|vital|central|significant) role", r"in today's",
    r"(ever|rapidly)[- ]evolving", r"a wide (range|array|variety) of", r"valuable insights?",
    r"deeper understanding", r"sheds? light", r"pav(e|es|ing) the way", r"stands as",
    r"serves as a", r"boasts?", r"vibrant", r"invaluable", r"key takeaways?", r"dive (into|deeper)",
    r"deep dive", r"at its core", r"in essence", r"ultimately", r"empower(s|ed|ing)?",
    r"remarkabl[ey]", r"not only\b", r"in the realm of", r"a myriad of", r"interplay",
    r"commendable", r"exemplif(y|ies)", r"bolster(s|ed)?", r"spearhead(ed)?", r"synerg(y|ies)",
]
TICS_FR = [
    r"il est (important|essentiel|crucial) de (noter|souligner)", r"il convient de (noter|souligner)",
    r"crucia(l|le|ux|les)", r"primordia(l|le|ux|les)", r"incontournables?", r"véritables?",
    r"en outre", r"par ailleurs", r"en somme", r"en définitive", r"au cœur de", r"mettre en lumière|met en lumière",
    r"leviers?", r"enjeux", r"joue un rôle (clé|crucial|essentiel|central|majeur)", r"dans un monde",
    r"à l'ère d[eu]", r"plonger|plongée", r"holistique", r"synergies?", r"change tout",
    r"explication plausible", r"vraiment décisif", r"approfondie?s?", r"fluidité", r"robustesse",
    r"non seulement", r"force est de constater", r"en conclusion", r"ainsi,", r"de manière significative",
    r"un large éventail", r"riche(s)? en", r"optimal(e|es)?|optimaux", r"permet(tent)? de",
]
STOP_EN = {"the", "and", "of", "to", "is", "in", "that", "it", "with", "for", "on", "this", "we", "are"}
STOP_FR = {"le", "la", "les", "et", "de", "des", "est", "un", "une", "que", "dans", "pour", "on", "nous", "du"}


def texte_docx(chemin):
    with zipfile.ZipFile(chemin) as z:
        xml = z.read("word/document.xml").decode("utf-8", "replace")
    xml = re.sub(r"</w:p>", "\n", xml)
    return re.sub(r"<[^>]+>", "", xml)


def texte_pdf(chemin):
    try:
        import fitz
    except ImportError:
        return None
    with fitz.open(chemin) as d:
        return "\n".join(p.get_text() for p in d)


def lire(chemin):
    ext = os.path.splitext(chemin)[1].lower()
    try:
        if ext == ".ipynb":
            nb = json.load(open(chemin, encoding="utf-8"))
            return "\n\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "markdown")
        if ext == ".docx":
            return texte_docx(chemin)
        if ext == ".pdf":
            return texte_pdf(chemin)
        if ext in (".md", ".txt", ".tex", ".rst", ".html"):
            return open(chemin, encoding="utf-8", errors="replace").read()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile) as e:
        print(f"{chemin} : illisible ({e})")
    return None


def langue(t):
    mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", t.lower())
    en = sum(m in STOP_EN for m in mots)
    fr = sum(m in STOP_FR for m in mots)
    return "en" if en > fr else "fr"


def phrases(t):
    t = re.sub(r"```.*?```", " ", t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", " ", t)
    morceaux = re.split(r"(?<=[.!?])\s+|\n{2,}", t)
    return [p.strip() for p in morceaux if len(p.split()) >= 4 and not p.strip().startswith(("|", "#", "<"))]


def analyser(chemin):
    t = lire(chemin)
    if not t or len(t.split()) < 30:
        return
    lg = langue_forcee or langue(t)
    ph = phrases(t)
    longueurs = [len(p.split()) for p in ph]
    lignes = t.splitlines()
    mots = len(t.split())
    print(f"\n######## {chemin}  ({lg}, {mots} mots, {len(ph)} phrases)")

    alertes = []
    if len(longueurs) >= 8:
        moy, et = statistics.mean(longueurs), statistics.pstdev(longueurs)
        cv = et / moy if moy else 0
        note = "  <-- phrases de longueur trop régulière" if cv < 0.4 else ""
        print(f"longueur des phrases : moyenne {moy:.0f} mots, écart-type {et:.0f} (variation {cv:.2f}){note}")
        if moy > 28:
            alertes.append("phrases longues en moyenne : couper")
    tirets = t.count("—")
    moyens = len(re.findall(r" – ", t))
    approx = t.count("≈")
    deux_points = len(re.findall(r"\w ?: [a-zàâéèA-Z]", t))
    gras = t.count("**") // 2
    puces = sum(1 for l in lignes if re.match(r"\s*([-*•]|\d+[.)])\s", l))
    triades = len(re.findall(
        r"\b[\w'-]+(?: [\w'-]+){0,3}, [\w'-]+(?: [\w'-]+){0,3},? (?:and then|and|or|then|et|ou|puis) [\w'-]+", t))
    contraste = len(re.findall(
        r"\bnot (?:just|only|merely)\b|\bit(?:'s| is) not\b[^.]{1,60}\bbut\b|\bpas seulement\b"
        r"|\bnon seulement\b|\bce n.est pas\b[^.]{1,60}\bmais\b|\bn.est pas\b[^.]{1,40}, mais\b", t, re.I))
    n = max(len(ph), 1)
    print(f"tirets cadratins « — » : {tirets} ; tirets moyens « – » : {moyens} ; « ≈ » : {approx}")
    print(f"deux-points dans les phrases : {deux_points} ({deux_points / n:.2f} par phrase)")
    print(f"énumérations de trois (« A, B et C ») : {triades} ; tournures « pas X mais Y » : {contraste}")
    print(f"gras : {gras} ; lignes en liste à puces : {puces} sur {len([l for l in lignes if l.strip()])}")
    if tirets or moyens:
        alertes.append("remplacer les tirets cadratins et moyens par « - », une virgule ou deux phrases")
    if approx > 2:
        alertes.append("« ≈ » : écrire « environ » / « about »")
    if deux_points / n > 0.15:
        alertes.append("trop de deux-points : transformer en deux phrases ou en « car » / « because »")
    if triades / n > 0.12:
        alertes.append("trop d'énumérations par trois : en garder une, couper les autres")
    if contraste >= 2:
        alertes.append("tournures « pas X mais Y » répétées : dire Y directement")
    if gras > mots / 150:
        alertes.append("trop de gras : un seul par paragraphe ou cellule, au plus")
    if puces > 0.4 * max(len([l for l in lignes if l.strip()]), 1):
        alertes.append("trop de listes à puces : rédiger en phrases")

    tics = TICS_EN if lg == "en" else TICS_FR
    motif = re.compile(r"\b(" + "|".join(tics) + r")\b", re.I)
    occ = {}
    exemples = []
    for i, l in enumerate(lignes, 1):
        for m in motif.finditer(l):
            occ[m.group(0).lower()] = occ.get(m.group(0).lower(), 0) + 1
            exemples.append((i, m.group(0), l.strip()))
    if occ:
        print("mots et tournures typiques : " + ", ".join(f"{k} ×{v}" for k, v in sorted(occ.items(), key=lambda x: -x[1])))
        for i, mot, l in exemples if detail else exemples[:25]:
            print(f"  l.{i} [{mot}] {l[:150]}")
        if not detail and len(exemples) > 25:
            print(f"  ... {len(exemples) - 25} autres (--detail)")
        if sum(occ.values()) > mots / 120:
            alertes.append("beaucoup de mots typiques d'IA : remplacer par des mots simples")
    print("À revoir : " + (" ; ".join(alertes) if alertes else "rien de marquant"))


EXT = (".md", ".txt", ".tex", ".rst", ".html", ".ipynb", ".docx", ".pdf")
for a in args or ["."]:
    if os.path.isdir(a):
        for d, sous, noms in os.walk(a):
            sous[:] = [s for s in sous if not s.startswith(".") and s not in ("node_modules", "venv", "__pycache__")]
            for n in sorted(noms):
                if n.lower().endswith(EXT):
                    analyser(os.path.join(d, n))
    else:
        analyser(a)
