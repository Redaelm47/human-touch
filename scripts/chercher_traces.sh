#!/bin/sh
# Cherche les traces d'agent IA dans un dépôt : fichiers suivis, auteurs des commits, métadonnées des PDF.
# Usage : chercher_traces.sh <dossier du dépôt>
cd "${1:-.}" || exit 1
echo "== auteurs des commits"
git log --all --format='%an <%ae>' | sort | uniq -c
echo "== messages de commit"
git log --all --format='%h %s' | head -30
echo "== fichiers suspects"
git ls-files | grep -i -E 'agent|claude|codex|llm|prompt|verification|manifest|sha256|archive|drive_downloads|\.joblib$' || echo "(aucun)"
echo "== motifs dans les fichiers texte"
git grep -n -i -I -E "codex|claude|anthropic|openai|chatgpt|gpt-|l.utilisateur|à la demande|agent|prompt|assistant|à compléter|todo|fixme|à préciser|aucun courriel|n.est inventée|fabriquer|drive\.google|GTX|/Users/|C:\\\\Users" \
  -- . ':!*.ipynb' | cut -c1-200
echo "== motifs dans le texte des notebooks"
for nb in $(git ls-files '*.ipynb'); do
  python3 -I -c "
import json, re, sys
nb = json.load(open(sys.argv[1], encoding='utf-8'))
pat = re.compile(r'codex|claude|chatgpt|utilisateur|agent|prompt|à compléter|todo|≈|—|change tout|plausible', re.I)
for i, c in enumerate(nb['cells']):
    src = ''.join(c['source'])
    for m in pat.finditer(src):
        print(sys.argv[1], 'cellule', i, ':', src[max(0, m.start()-60):m.end()+60].replace(chr(10), ' '))
    if c['cell_type'] == 'code' and c.get('metadata', {}).get('execution'):
        print(sys.argv[1], 'cellule', i, ': horodatage nbconvert dans les métadonnées')
" "$nb"
done
echo "== auteurs des PDF"
for f in $(git ls-files '*.pdf'); do printf '%s : ' "$f"; pdfinfo "$f" 2>/dev/null | grep -E '^(Author|Creator)' | tr '\n' ' '; echo; done
