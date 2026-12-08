# human-touch

Un skill pour Claude Code qui relit un rendu d'école (notebook, rapport, dépôt Git d'un projet de groupe) et le
retravaille pour qu'il :

- respecte la consigne point par point ;
- soit juste : chaque chiffre du texte est vérifié contre les sorties ;
- soit écrit simplement, comme par des étudiants, sans les tics d'écriture et les fichiers laissés par un agent IA.

## Installation

```sh
git clone https://github.com/Redaelm47/human-touch ~/.claude/skills/human-touch
```

Puis, dans Claude Code : « relis mon projet avant l'envoi », « rends ça plus humain », « est-ce que ça fait IA ? », « humanize my report ».

## Contenu

- `SKILL.md` : la méthode (ordre de travail, traces à enlever, règles d'écriture, code, relecture du groupe, Git).
- `references/anglais.md` : rendus et textes en anglais (tics, règles, exemples avant / après, Word, PDF, slides).
- `scripts/chercher_traces.py <dépôt>` : traces d'IA dans les fichiers, les commits (y compris `Co-Authored-By`),
  les notebooks et les métadonnées des PDF et documents Office. `chercher_traces.sh` l'appelle.
- `scripts/style.py <fichier ou dossier>` : tics d'écriture en français et en anglais (.md, .txt, .tex, .ipynb,
  .docx, .pdf).
- `scripts/verif_chiffres.py <notebook>` : chiffres du texte introuvables dans les sorties.
- `scripts/nb_texte.py <notebook>` : texte des cellules et des sorties, pour vérifier les chiffres.
- `scripts/nb_nettoyer.py <notebook>...` : enlève les horodatages d'exécution de nbconvert.
- `scripts/nb_remplacer.py <notebook> <remplacements.json>` : corrige le texte d'un notebook déjà exécuté.

Python 3 seulement (bibliothèque standard ; `pip install pymupdf` pour lire le texte des PDF). Sous Windows, lancer
les scripts avec `python -I`.

## Licence

MIT
