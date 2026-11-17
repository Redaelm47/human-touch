---
name: human-touch
description: Relire et retravailler un rendu d'école ou d'université (notebook, rapport, dépôt Git d'un projet de groupe) pour qu'il respecte exactement la consigne, que tout soit juste, et qu'il soit écrit simplement, comme par des étudiants, sans traces d'agent IA. À utiliser quand l'utilisateur demande de « rendre plus humain », que « ça ne fasse pas IA », si c'est « humainement faisable », de relire un projet avant de l'envoyer au prof, de « tout corriger » ou de nettoyer un dépôt de projet.
---

# Human touch : un rendu d'école qui sonne humain

Répondre dans la langue de l'utilisateur, sans tiret cadratin. Être franc : dire clairement ce qui est faux, trop
compliqué ou risqué, même si l'idée vient de l'utilisateur.

## Ce que « humain » veut dire

- Des commentaires et des explications naturels, comme un étudiant. « Un étudiant va justifier ses choix, mais c'est
  pas non plus la justification d'Einstein. » Pertinent, et sans erreurs.
- Facile d'accès, facile à ouvrir, facile à comprendre, et concis. Chaque point de la notation doit être pertinent
  et respecté.
- Tout expliquer, mais pas trop non plus : expliquer assez.
- Appliquer exactement le contexte du professeur : ses mots à lui (« quantile 50 % » et pas « médiane »,
  « corrélation linéaire » et pas « corrélation de Pearson », « MSE » comme dans le cours et pas « RSS »).
- Ne pas en faire trop : pas de méthode, de mot ou de code qu'un étudiant du groupe ne saurait pas expliquer (par
  exemple « GEV non stationnaire » ou « bootstrap des résidus » : à enlever ou expliquer).
- Un chiffre trop précis ou un seuil sorti de nulle part, « on dirait que c'est IA ».
- Ni robot ni copain : un ton conforme à un rendu, pas celui d'un ami.
- Continuité : on doit toujours savoir de quel modèle parle une figure ou un tableau.
- Les réponses aux questions doivent se voir (encadrées).
- Dire les défauts de chaque méthode, et préciser le cadre d'un « meilleur » (« le meilleur sur le score F1 »).
- Simplifier ne doit pas dégrader les figures (« les courbes étaient beaucoup plus propres avant »).

## Ordre de travail

1. **Lire la consigne exacte**, en entier : le sujet et les précisions données ensuite (annonces, mails). Vérifier
   qu'on a la dernière version et pas les fichiers d'un autre projet. Faire la liste des exigences avec leur page.
2. **Tout inventorier.** Tous les fichiers suivis par Git, l'historique (`git log --format='%an <%ae> %s'`), les
   branches, les métadonnées (auteur des PDF avec `pdfinfo`, métadonnées des notebooks).
3. **Chercher les traces d'IA** avec `scripts/chercher_traces.sh <dépôt>` (liste plus bas). Lire en entier tout
   fichier suspect.
4. **Conformité point par point** : tableau consigne / page / statut / détail.
5. **Vérifier chaque chiffre du texte** contre les sorties (`scripts/nb_texte.py`). Recalculer les pourcentages,
   écarts, rapports. Repérer les chiffres cités mais pas affichés à cet endroit (signe qu'ils viennent du test ou
   d'une autre exécution).
6. **Faire d'abord un compte rendu à l'utilisateur**, sans rien changer, s'il ne demande que la relecture.
7. **Corriger** quand il le demande : ménage, code, textes (règles ci-dessous). Travailler sur une branche.
8. **Réexécuter** les notebooks de bout en bout dans un environnement virtuel à part, avec les versions du README
   (`jupyter nbconvert --execute --inplace`), puis relire toutes les nouvelles sorties et mettre le texte à jour si un
   chiffre a bougé. Enfin `scripts/nb_nettoyer.py` pour enlever les horodatages d'exécution automatique.
9. **Bilan** : ce qui a changé, ce qui reste à faire par le groupe, ce qui doit être vrai avant l'envoi.

Si l'exécution du code du dépôt est refusée, ne pas contourner : vérifier les sorties enregistrées et demander à
l'utilisateur.

## Traces à enlever

- Prompts et cahiers des charges d'agent (`AGENT.md`, `CLAUDE.md`, `CONTEXTE_POUR_LLM.md`, « mission de
  l'agent »), journaux et rapports d'audit (`VERIFICATION.md`, « contrôle du … », « aucune relecture humaine n'est
  inventée », « sans fabriquer de résultats »).
- Phrases adressées à « l'utilisateur » ou qui parlent de la conversation : « à la demande de l'utilisateur »,
  « aucun courriel n'a été envoyé », « les modalités restent à confirmer », « importé du Drive », « voici ».
- Placeholders : « À compléter par le groupe », « TODO », « (à préciser) ».
- Artefacts d'un ancien pipeline : `archive/`, manifestes, empreintes SHA-256, caches, modèles `.joblib`, exports
  HTML/PDF générés, `drive_downloads.json`, matériel (« GTX 1660 Ti detected »), liens vers un Drive.
- Métadonnées : auteur PDF « Préparation assistée par Codex », horodatages `iopub` de nbconvert dans les cellules,
  commentaires en anglais dans un projet en français (`.gitattributes` « Preserve bytes… »).
- Historique Git : auteur « Codex AI assistant », messages du type « Consigner la réexécution… de [un membre] ».
  Supprimer un fichier ne l'enlève pas de l'historique : le dire à l'utilisateur.
- Dans le texte : « Explication plausible : », « X change tout. », « Le choix vraiment décisif n'est pas…, mais… »,
  des gras partout, des « ≈ » partout (écrire « environ »), des tirets cadratins, des listes à puces pour tout, des
  sections identiques mot pour mot entre deux notebooks (dans le deuxième, renvoyer au premier).

## Règles d'écriture

- Phrases simples, « on », présent. Une idée par phrase. Paragraphes courts.
- Un label en gras par cellule au plus : « **Commentaire.** », « **Lecture des courbes.** », et la décision clé.
- Justifier simplement : « C'est normal, car… », « La raison est simple : … », « On pense que c'est dû à… ».
- Chaque chiffre vient d'une sortie visible juste au-dessus, avec son unité. Arrondir comme un humain (0,94 ;
  environ 5 %). Pas de chiffre que le notebook n'affiche pas.
- Revendications mesurées : « ce qui est rassurant » plutôt que « le modèle n'est pas sur-ajusté » ; « ce qui laisse
  penser que » plutôt qu'une démonstration ; « nous semble raisonnable » plutôt que « est acceptable ».
- La portée d'une phrase ne dépasse pas ce qui a été testé (si la PCA n'a été testée que sur le boosting : « fait
  baisser le boosting », pas « fait baisser les arbres »). Si une légende de figure montre deux modèles à égalité,
  ne pas en citer un seul.
- Les temps de calcul changent d'une machine à l'autre : les citer en ordre de grandeur (« environ 8 s contre 0,2 s »)
  et les relire après chaque réexécution. Pareil pour les scores des modèles secondaires (un score peut passer de
  0,930 à 0,931 en relançant sur un autre ordinateur).
- Un exemple concret vaut mieux qu'une définition (« du 11 au 20 avril 1945, il a fait entre 12,6 et 17,4 °C »).
- Les réponses à la consigne dans un encadré :
  `<div style="border: 3px solid #c0392b; border-radius: 8px; padding: 10px 16px; margin: 8px 0;">` … `</div>`
- Noms des membres du groupe en haut de chaque notebook et dans le README (les demander si on ne les a pas).
- Méthode de travail du groupe seulement si elle est vraie (par exemple : « chacun a proposé un modèle, on a gardé le
  meilleur sur le score CRPS »).

Exemples :
- Avant : « La corrélation de Pearson brute est faible (0,31) ; une année donnée, la météo compte plus que le CO2. »
  Après : « La corrélation entre Tmax et le CO2 est faible (r = 0,31) : d'une année à l'autre, Tmax varie beaucoup, et
  le CO2 n'explique qu'une petite partie de ces variations. »
- « On pourrait s'attendre à ce que les jours les plus chauds soient autour du 21 juin, le jour où il y a le plus de
  soleil. Pourtant le pic arrive vers le 7 août, environ 7 semaines plus tard. On pense que c'est dû à la mer autour
  de la ville : elle se réchauffe et se refroidit lentement. »
- Avant : « **La pondération change tout.** Le choix vraiment décisif n'est cependant pas le modèle, mais la gestion
  du déséquilibre. » Après : « La pondération change beaucoup les résultats. […] Mais ici, ce qui compte le plus,
  c'est surtout la pondération. »

## Code « humain »

- Simple et court : une fonction par étape, imports minimaux, pas de caches, empreintes, manifestes ou
  sur-ingénierie. Si l'utilisateur trouve un bloc illisible, le réécrire plus simplement.
- Commentaires utiles dans la langue du projet, axes et titres des figures aussi (les labels par défaut de
  scikit-learn sont en anglais : les remplacer).
- Respecter la structure demandée par la consigne (par exemple un seul `.py` de fonctions, deux notebooks, un test).
- Ne pas mettre de script de génération des notebooks dans le dépôt rendu : il reste en dehors.

## Organiser la relecture du groupe

Quand chaque membre doit relire une partie : écrire un `CONSIGNE_RELECTURE.md` à donner tel quel à l'agent IA de
chaque membre.
- **Ne rien ajouter au projet.** Pas d'« améliorations » (nouveaux tests, labels, calculs) : ce qui est déjà fait ne
  change pas. La relecture sert à comprendre et vérifier.
- **Des parts équivalentes.** Une étape du workflow par membre, dans le code ET dans les notebooks, avec les tests et
  les fichiers annexes qui vont avec. La logistique (création du dépôt, envoi au prof) s'ajoute à une vraie part,
  ce n'est pas une part à elle seule.
- Pour chaque membre : les chiffres à vérifier (tirés des sorties) et 5 ou 6 questions d'oral avec les éléments de
  réponse tirés du notebook. Le message de départ pour l'agent : expliquer, vérifier, interroger, ne rien modifier
  sans montrer.
- Règles : commit seulement pour une vraie erreur, à son nom, pas de date modifiée, `git pull` avant `push`, pas de
  fichiers d'IA dans le dépôt. Ce fichier ne va pas dans le dépôt rendu.

## Git

- Travailler sur une branche. Ne pas pousser sans que l'utilisateur le demande, jamais de force-push, jamais sur la
  branche perso d'un autre membre. Avant de pousser, `git pull` et regarder les commits des autres.
- Commits au nom de l'utilisateur, messages courts dans la langue du projet, sans mention de Claude ou de Codex.

## Scripts

- `scripts/chercher_traces.sh <dépôt>` : traces d'IA dans les fichiers, les auteurs de commits, les PDF.
- `scripts/nb_texte.py <notebook>` : texte des cellules et des sorties, pour vérifier les chiffres.
- `scripts/nb_nettoyer.py <notebook>...` : enlève les métadonnées d'exécution (horodatages nbconvert).
- `scripts/nb_remplacer.py <notebook> <remplacements.json>` : corrige un passage du texte (cellules markdown) d'un
  notebook déjà exécuté, sans le relancer. Le JSON est une liste de paires `["ancien", "nouveau"]` ; chaque ancien
  texte doit apparaître une seule fois.

Pour réécrire beaucoup de cellules, faire un script de reconstruction en dehors du dépôt (liste des nouvelles
cellules : textes, et cellules de code reprises par leur numéro), l'appliquer, réexécuter, puis corriger les chiffres
avec `nb_remplacer.py`.
