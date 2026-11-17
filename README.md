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

Puis, dans Claude Code : « relis mon projet avant l'envoi », « rends ça plus humain », « est-ce que ça fait IA ? ».

## Contenu

- `SKILL.md` : la méthode (ordre de travail, traces à enlever, règles d'écriture, code, relecture du groupe, Git).
- `scripts/chercher_traces.sh <dépôt>` : traces d'IA dans les fichiers, les auteurs de commits et les PDF.
- `scripts/nb_texte.py <notebook>` : texte des cellules et des sorties, pour vérifier les chiffres.
- `scripts/nb_nettoyer.py <notebook>...` : enlève les horodatages d'exécution de nbconvert.
- `scripts/nb_remplacer.py <notebook> <remplacements.json>` : corrige le texte d'un notebook déjà exécuté.

## Licence

MIT
