# Documents et rapports en anglais

À lire quand le rendu est en anglais : rapport, README, mémoire, notebook, poster, slides, lettre
de motivation, essai, réponse à un formulaire de candidature.

## Ce qui fait IA en anglais

### Vocabulaire
Mots rares chez un étudiant mais très fréquents dans les textes générés. Un seul n'est pas grave ;
plusieurs dans la même page, si. `scripts/style.py` les compte.

| À éviter | Plus naturel |
|---|---|
| delve into, dive into | look at, study, go through |
| leverage | use |
| utilize | use |
| robust | reliable, stable (ou dire ce qui a été testé) |
| crucial, pivotal, paramount | important, key (une fois) |
| seamless(ly) | smooth(ly), without problems |
| comprehensive | full, complete (ou rien) |
| landscape, realm | field, area |
| showcase, underscore | show |
| foster, empower, elevate | help, improve |
| a wide range of | many, several |
| valuable insights | what we learned, the results show |
| plays a crucial role in | matters for, affects |
| in today's rapidly evolving world | (supprimer) |
| it is worth noting that | (supprimer, dire la chose) |
| moreover, furthermore, additionally | also, and, (ou rien) |
| in conclusion, ultimately | (titre « Conclusion » suffit) |
| a testament to | shows |

### Structures
- **Deux-points en série** : « X is simple: do A. » trois fois dans un paragraphe. Garder un seul
  deux-points par paragraphe, sinon deux phrases ou « because ».
- **Énumérations par trois** partout : « fast, reliable, and scalable », « first…, then…, then… ».
  En garder une au plus par paragraphe ; souvent deux éléments suffisent.
- **Contraste artificiel** : « It's not just X, it's Y », « not only… but also », « The real issue
  isn't X, but Y ». Dire Y directement.
- **Phrase-slogan en fin de paragraphe** : « And that makes all the difference. », « I scope fast
  and I ship. ». Finir sur un fait.
- **Ouverture qui reprend la question ou le nom de l'entreprise** : « The Proof of Value mission is
  exactly the kind of work… ». Commencer par un fait ou une raison personnelle.
- **Phrases de même longueur** (`style.py` : variation < 0,4). Mélanger phrases courtes et longues.
- **Mise en forme** : gras partout, listes à puces pour tout, titres pour chaque paragraphe,
  tirets cadratins (« — ») et tirets moyens (« – »). En anglais aussi, les remplacer par une virgule,
  des parenthèses ou deux phrases.
- **Faux équilibre** : « While X has advantages, it also has limitations. » sans dire lesquelles.

### Ton
- Trop sûr : « This approach guarantees… », « clearly outperforms ». Préférer « In our tests, it
  scored higher than… », « This suggests… ».
- Trop enthousiaste : « exciting », « fascinating », « I am thrilled ». Un étudiant écrit « I enjoyed »,
  « I'm interested in ».
- Trop général : aucun détail qu'on ne puisse trouver que dans ce projet. Ajouter un fait précis et
  vrai (un chiffre de la sortie, un problème rencontré, ce qu'on a changé ensuite).

## Règles d'écriture

- **Plain English** : mots courts, voix active, sujet clair. « We trained the model on 80 % of the
  data » plutôt que « The model was trained utilizing 80 % of the available data ».
- **Une idée par phrase**, environ 15 à 20 mots en moyenne, avec des phrases plus courtes de temps
  en temps.
- **« We » dans un rapport de groupe**, « I » dans un texte personnel. Garder le même tout le long.
- **Contractions** (I'm, don't, it's) : oui dans une lettre, un formulaire ou un README ; non dans un
  rapport académique formel, sauf si le prof écrit comme ça.
- **Orthographe britannique ou américaine** : choisir celle du cours ou du sujet (analyse / analyze,
  modelling / modeling, colour / color) et s'y tenir.
- **Nombres** : point décimal (0.94, pas 0,94), espace ou virgule pour les milliers selon le style du
  cours (12,500), « about 5 % » plutôt que « 4.87 % » si la précision n'apporte rien.
- **Hedging mesuré** : « suggests », « seems to », « in our experiments », « on this dataset ». Pas
  trop non plus : une réserve par résultat suffit.
- **Vocabulaire du cours** : reprendre exactement les mots du sujet et des slides (si le prof dit
  « precision at k », ne pas écrire « P@K hit rate »).
- **Erreurs naturelles** : ne pas en ajouter exprès. Un texte humain est simple, pas fautif.

## Exemples

Avant :
> Our comprehensive analysis underscores the pivotal role of feature engineering: it is not just a
> preprocessing step, but a crucial lever for performance. Moreover, the results showcase a robust,
> scalable, and interpretable pipeline.

Après :
> Feature engineering helped more than the choice of model. Adding the TF-IDF features raised the F1
> score from 0.71 to 0.78, while switching from logistic regression to a random forest only changed
> it by 0.01.

Avant :
> In today's rapidly evolving AI landscape, I am thrilled to delve into the exciting challenges of
> large language models and leverage my skills to deliver valuable insights.

Après :
> I'm applying because I want to work on how language models are evaluated. In my last project I
> compared three embedding models for paper recommendation, and the hardest part was choosing a
> metric that matched what users actually needed.

## Documents Word, PDF et slides

- `style.py` lit les `.docx`, et les `.pdf` si PyMuPDF est installé (`pip install pymupdf`).
- `chercher_traces.py` affiche l'auteur, « dernière modification par », l'application et la société
  des `.docx`, `.pptx`, `.xlsx`, et l'auteur, le créateur et le producteur des PDF. Un PDF exporté
  par un outil en ligne ou un « Author: ChatGPT » se voit tout de suite.
- Pour modifier un `.docx` ou un `.pptx`, passer par le skill de ce format s'il est disponible, et
  garder la mise en page d'origine. Corriger les métadonnées dans Word : Fichier > Informations >
  Propriétés.
- Slides : peu de texte, pas de phrases complètes partout, pas de titres-slogans (« Unlocking the
  Power of Data »). Un titre dit ce que montre la slide (« Recall by venue: ICLP is the weak spot »).
