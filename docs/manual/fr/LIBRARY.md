# Bibliothèque

> **Où vous êtes dans le manuel.** C'est l'un des chapitres
> **Contenu et bibliothèque**. Pour des détails par type
> d'entrée, voir aussi [Webstreams](./WEBSTREAMS.md) et
> [Line-In](./LINE_IN.md), qui sont suivis comme leurs
> propres items de bibliothèque.

La **Bibliothèque** est l'inventaire de chaque morceau
d'audio que RASTATIME peut mettre à l'antenne. Elle a cinq
types d'items :

| Type | Ce que c'est | Où les lignes vivent |
|---|---|---|
| **Piste (Track)** | Un fichier audio unique (MP3, M4A, OGG, Opus, ... ; WAV et FLAC sont convertis en MP3 à l'import par défaut). | `cc_files` |
| **Smart Block** | Une *requête* — "choisir N pistes où genre = pop et BPM > 100", évaluée au moment du build. | `cc_block` + `cc_blockcontents` (critères) |
| **Playlist** | Une liste ordonnée d'items : pistes, smart blocks, webstreams ou line-ins. | `cc_playlist` + `cc_playlistcontents` |
| **Webstream** | Une URL pointant vers une autre source Icecast / Shoutcast / HTTP audio. | `cc_webstream` |
| **Line-In** | Une entrée audio live nommée sur la machine de l'opérateur. | `rastatime_linein` |

La Bibliothèque est ce depuis quoi vous glissez quand vous
remplissez une émission.

---

## 1. La page Bibliothèque

Bibliothèque → ouvre la vue tableau avec une ligne par item.

```
  ┌─────────────────────────────────────────────────────────────────┐
  │  Bibliothèque                                  ▼  Téléverser    │
  ├─────────────────────────────────────────────────────────────────┤
  │  Filtre :  [type ▾]  [créateur ▾]  [genre ▾]  [longueur ▾]      │
  │  Recherche: [_______________________________]                   │
  ├──┬──────────┬────────────────┬──────────┬──────────┬─────────┬──┤
  │  │ Type     │ Titre          │ Créateur │ Longueur │ Propr.  │  │
  ├──┼──────────┼────────────────┼──────────┼──────────┼─────────┼──┤
  │ ◯│ Piste    │ Chanson A      │ Artist 1 │ 03:42    │ admin   │  │
  │ ◯│ Piste    │ Chanson B      │ Artist 2 │ 04:15    │ admin   │  │
  │ ◯│ Smart B. │ Hot pop        │ —        │ ~30:00   │ admin   │  │
  │ ◯│ Playlist │ Matinale       │ —        │ 60:00    │ host1   │  │
  │ ◯│ Webstream│ BBC Radio 1    │ —        │ 60:00    │ admin   │  │
  │ ◯│ Line-In  │ Mixeur Studio  │ —        │ ∞        │ admin   │  │
  └──┴──────────┴────────────────┴──────────┴──────────┴─────────┴──┘
```

### Puces de filtre

Les puces au-dessus du tableau restreignent les lignes
visibles. Elles se combinent avec **ET** : définir
*type = Piste* et *genre = pop* affiche seulement les
pistes pop. Effacez toute puce avec son **×**.

| Puce | Sur quoi elle filtre |
|---|---|
| **Type** | Piste / Smart Block / Playlist / Webstream / Line-In. Le jeu de puces à cinq couleurs dans l'en-tête de colonne reflète ceci. |
| **Créateur** | Le créateur (artiste) des métadonnées de la piste, pas le propriétaire de téléversement. |
| **Genre** | Tag de genre des métadonnées. |
| **Longueur** | Buckets grossiers (< 30 s, 30 s – 2 min, 2 – 10 min, > 10 min, ∞). |
| **Propriétaire** | L'utilisateur RASTATIME qui a importé l'item. Les DJ sont limités à leurs propres items ; les Admins voient tout. |

> **Conseil opérateur.** Les puces colorent aussi les badges
> de ligne. Après quelques semaines avec le même set, vous
> arrêtez de lire la colonne *Type* et lisez juste les
> couleurs : bleu = piste, vert = line-in, jaune = block,
> orange = stream, violet = playlist.

> **Temps restant et crossfades (depuis le 2026-10-06).** Les lignes
> musicales se chevauchent de leur crossfade (valeur maison 3 s, ou
> celle du type de piste ; jingles 0), le temps restant d'une émission
> est donc le temps *mis en page* : de la fin de la dernière ligne à la
> fin de l'émission — le chiffre du pied de page du Show Builder. Un
> smart block « Temps restant dans l'émission » est choisi contre ce
> temps, entre ses vrais voisins, de sorte que la dernière ligne se
> termine à une seconde près de la fin de l'émission (le solveur du bloc
> est aléatoire ; le pool décide de ce qui est possible). Un bloc limité
> par *Durée en temps* est choisi de la même façon (décision opérateur
> 2026-10-06) : 12 minutes sont 12 minutes **à l'antenne**, pas la somme
> des pistes, si bien qu'un jingle de station après trois blocs de ce
> type tombe à 12:00, 24:xx et 36:xx de l'heure. Un jingle placé entre
> deux pistes musicales coûte sa propre durée plus les 3 s de
> chevauchement qu'il interrompt.

### Recherche en texte libre

La boîte **Recherche** fonctionne sur **titre, créateur,
album, genre, nom de fichier** pour les pistes ; **nom**
pour les blocks / playlists / webstreams / line-ins. Elle
utilise une correspondance de sous-chaîne — taper `bowie`
correspond à "David Bowie", "BOWIE" et "bowie-heroes.mp3".

**Indicateur de filtre actif (depuis le 2026-10-09).** Tant qu'un
texte de recherche ou un champ de la recherche avancée est renseigné,
la boîte de recherche prend une bordure de couleur accent et affiche,
à droite, combien d'éléments du type choisi correspondent (« 13 sur
11 108 titres », « 0 sur 32 blocs intelligents » ; depuis le
2026-10-18 le compte nomme le type - titres, listes de lecture, blocs
intelligents, flux web, podcasts, entrées ligne). Le **×** à côté de
ce nombre efface le texte et tous les champs de la recherche avancée
d'un coup.

**Podcasts (depuis le 2026-10-21).** La liste des podcasts a la même
zone de recherche : elle porte sur le **titre** et le **créateur** du
podcast, sans tenir compte de la casse, et affiche « X of N podcasts »
et le **×** de la même façon.  La flèche de la recherche avancée y est
masquée - elle concerne les autres types.

> **Comment ça marche sous le capot.** La recherche est
> côté serveur via `LibraryController::contentsFeedAction`.
> Le widget DataTable envoie le terme de recherche + l'état
> actuel des puces comme paramètres d'URL ; le contrôleur
> assemble une requête PostgreSQL `ILIKE` contre les
> colonnes pertinentes. La pagination est aussi côté
> serveur, donc une bibliothèque de 100 000 pistes ne
> charge pas 100 000 lignes dans le navigateur.

### Trier les colonnes

Cliquez sur n'importe quel en-tête de colonne pour trier
en ordre ascendant ; cliquez à nouveau pour descendant.
Le tri par défaut est **titre, ascendant**.

### Disposition du tableau

Faites glisser une colonne par son en-tête pour la déplacer ;
le bouton **Colonnes** (icône de liste) au-dessus du tableau
affiche ou masque les colonnes, et le sélecteur **Afficher**
en dessous fixe le nombre de lignes par page. RASTATIME
mémorise cette disposition — ordre des colonnes, colonnes
visibles, lignes par page et tri — **par utilisateur sur le
serveur** ; elle vous suit donc dans chaque navigateur et sur
chaque poste. Depuis le 2026-10-24, les **colonnes visibles sont
mémorisées par type de média** : Pistes, Playlists, Blocs
intelligents, Webstreams et Entrées ligne ont chacun leur propre
jeu, et le bouton **Colonnes** modifie toujours le jeu de
l'onglet ouvert. Un onglet jamais ajusté démarre avec une valeur
par défaut raisonnable (pistes : pochette, titre, créateur, type,
genre, durée, importé ; playlists et blocs intelligents : titre,
description, durée, créateur, dernière modification ;
webstreams : titre, description, site web, durée, créateur,
dernière modification ; entrées ligne : titre, description,
durée, dernière modification). Le tableau des pistes du tableau de bord et
celui de la boîte de dialogue **Ajouter des pistes** du
calendrier ont chacun leur propre disposition (la boîte de
dialogue n'a pas de colonne *Actions*) ; le tableau
*Scheduled Shows* à côté partage une seule disposition entre
les deux endroits. Les recherches et la page courante ne
sont pas mémorisées — le tableau s'ouvre toujours à la
page 1. Pendant le défilement des lignes, la ligne de
recherche, les en-têtes de colonnes et la pagination restent
visibles.

**Les pistes désactivées sont grisées** (depuis le 2026-12-09) : une
piste avec *Piste désactivée* apparaît pâle dans les tableaux de
pistes - la page Bibliothèque, le tableau de bord et la boîte de
dialogue **Ajouter des pistes** du calendrier ; une ligne
sélectionnée garde sa couleur de sélection.  Affichez la colonne
**Désactivé** pour voir pourquoi : *Oui (manuellement)*,
*Oui (expiré)* ou *Oui (pas encore actif)*.  Une piste désactivée
n'est pas choisie par les blocs intelligents (voir *Piste désactivée*
sous [Modifier les métadonnées de piste](#modifier-les-métadonnées-de-piste)).

---

## 2. Pistes

### Importer des pistes

Trois façons :

#### 2.1 Téléversement navigateur (ponctuel)

Bibliothèque → **Téléverser** → glissez les fichiers sur
la zone de téléversement ou cliquez pour choisir.

| Champ | Notes |
|---|---|
| **Fichier** | L'un de : MP3, M4A, MP4, AAC, OGG, OGA, Opus, FLAC, WAV, MP2, MP1, AU - depuis le 2026-10-14 la même liste que celle du dossier d'import local et de l'import FTP. Les fichiers sans perte sont convertis en MP3 à l'import par défaut (voir *Formats de fichier à l'import* ci-dessous). |
| **Propriétaire** | Par défaut vous. Les Admins peuvent surcharger. |

Le téléversement exécute l'analyzer (métadonnées +
vérification de jouabilité) et ajoute la ligne à la
bibliothèque. Les gros fichiers peuvent prendre quelques
secondes à apparaître parce que le décodage de jouabilité
exécute tout le fichier de bout en bout.

> **Où le fichier est rangé (depuis le 2026-10-24).**  L'analyzer
> classe chaque piste sous `imported/<artiste>/<album>/` dans la
> bibliothèque (artiste et album tels que tagués ; sans tag album
> seulement `imported/<artiste>/`).  Un fichier **sans tag artiste**
> va dans `imported/tagless/` - avant le 2026-10-24 ces fichiers
> restaient directement dans `imported/`.  Le dossier n'est que
> l'emplacement de stockage ; la bibliothèque affiche la piste selon
> ses tags dans tous les cas.  Taguez donc le fichier d'abord si
> vous voulez le voir classé sous son artiste.
>
> **Pochettes.**  Une pochette intégrée est stockée en cinq tailles
> JPG (32 à 512 px) sous `imported/artwork/` ; rien d'autre n'est
> écrit pour elle depuis le 2026-10-24.  Les petites vignettes de la
> bibliothèque et de l'éditeur sont construites à partir de ces JPG
> quand la page les demande.  Depuis le 2026-12-08, le tableau de la
> bibliothèque charge chaque vignette par un lien signé
> (`cover.php?...`) auquel le serveur répond sans connexion à la base
> de données ; une longue page du tableau (jusqu'à 2000 lignes) ne
> prend donc plus de capacité de base de données aux connexions des DJ
> et au playout.  Un tel lien montre cette seule pochette à quiconque
> le possède, sans connexion ; il change quand la pochette change.

#### 2.2 Dossier d'import local (lot)

Configurez une fois Paramètres → **Machine locale** →
**Dossier d'import local**. Puis déposez les fichiers dans
ce répertoire sur le serveur ; ils apparaissent dans la
bibliothèque au prochain poll de l'analyzer (par défaut
toutes les 60 s). Les sous-dossiers sont scannés
récursivement. Voir [Machine locale](./LOCAL_MACHINE.md).

> **Conseil opérateur.** Utilisez le Dossier d'import
> local pour tout lot de plus d'une douzaine de fichiers.
> Le téléverseur navigateur garde la requête ouverte
> jusqu'à ce que l'analyzer finisse ; un lot de 200
> fichiers peut garder la requête ouverte pendant
> plusieurs minutes et l'opérateur abandonne.

#### 2.3 Abonnement podcast (récurrent)

Paramètres → **Podcasts** → **S'abonner**. Collez une URL
de flux RSS, optionnellement un type de piste par défaut,
une politique d'expiration automatique (supprimer les
épisodes plus vieux que N jours). Les nouveaux épisodes
sont téléchargés par le worker job runner et importés
comme pistes exactement comme un téléversement manuel.

> **Comment ça marche sous le capot.** La récupération de
> podcast reposait avant sur Celery ; sur RASTATIME
> (Windows) le téléchargement s'exécute de manière synchrone
> dans l'API (déclenché depuis l'interface web ou la
> vérification du flux) et écrit directement le fichier et son
> entrée de bibliothèque.
>
> **Les fichiers d'épisodes (depuis le 17/09/2026)** arrivent
> dans un dossier par podcast au sein de la médiathèque :
> `imported/<nom du podcast>/`.  Renommer un podcast ouvre un
> nouveau dossier pour les épisodes futurs ; les fichiers
> existants restent en place.

### Formats de fichier à l'import (depuis le 2026-10-14)

Quelle que soit la voie par laquelle une piste arrive - téléversement,
dossier d'import local, import FTP ou import en masse -, l'analyzer
examine l'audio contenu dans le fichier (et non son extension) avant
de le classer :

- **MP3, MP2, MP1, AAC en M4A / MP4, OGG Vorbis et Opus** sont
  importés tels quels et jamais réencodés.
- **L'AAC brut (`.aac`)** est toujours réempaqueté en `.m4a` sans
  réencodage : un fichier AAC brut n'a pas d'index, sa durée ne peut
  qu'être estimée, et il ne peut pas porter de tags.
- **L'audio sans perte** - WAV, FLAC, AU, Apple Lossless en M4A - est
  converti en **MP3 à 320 kbit/s** tant que Paramètres → **Machine
  locale** → **Format d'import** est activé (par défaut).  L'original
  sans perte n'est pas conservé ; les tags, les dates Expiry et Enable,
  le pays et une pochette intégrée sont repris.  Si une conversion échoue, l'original
  est importé sans modification.  Détails :
  [Machine locale](./LOCAL_MACHINE.md), section 5.
- **Les tags sont lus dans tous les formats.**  Outre l'ID3 des
  fichiers MP3, l'analyzer lit les tags des fichiers WAV (bloc ID3 et
  RIFF INFO), les commentaires des fichiers FLAC, OGG et Opus et les
  champs des fichiers M4A, y compris description / commentaire, les
  dates et le pays (section suivante).  Avant le 2026-10-14, les tags des
  fichiers WAV n'étaient pas lus, et un `.aac` brut avec un tag ID3
  échouait à l'import.

Les épisodes de podcast n'en font pas partie : ils sont téléchargés
directement dans la bibliothèque (section 2.3) et gardent leur format.
Depuis le 2026-10-24, chaque épisode téléchargé est néanmoins
**mesuré en sonie** (EBU R128) juste après le téléchargement, afin que
la diffusion applique son vrai gain par piste au lieu d'une
approximation. Les épisodes antérieurs à cette date se rattrapent
avec **Settings → Streams → Measure loudness**, qui ne mesure que les
fichiers sans valeurs.

Depuis le 2026-11-26, le téléchargement détecte aussi les **points de
cue** de l'épisode - avec la même détection de silence que pour un
upload (plus faible que −60 dB pendant au moins 0,3 s au début ou à la
fin) - lorsque le type de piste par défaut du podcast a **Analyze cue
points** activé (Settings → Track Types).  Auparavant, un épisode
gardait toute sa durée : s'il finissait par une minute de silence,
cette minute passait à l'antenne comme un blanc.  Désormais l'émission
dispose de ce temps libre, que l'Auto DJ peut remplir.  Plus de 30 s de
silence à la fin sont signalées par un avertissement dans le journal de
l'API - un tel épisode est souvent défectueux à la source ;
vérifiez-le dans l'éditeur de piste.  Les épisodes téléchargés avant
le 2026-11-26 ont été mesurés une fois ce jour-là.  Depuis le 2026-11-28,
le téléchargement raccourcit aussi un long fondu de sortie ou d'entrée
plus faible que −50 dB à l'antenne, comme **Cue Points** (section 6).

### Dates et pays depuis les tags (depuis le 2026-11-08)

Trois champs de l'éditeur de piste sont remplis à l'import à partir des
tags du fichier - trames ID3 `TXXX` des fichiers MP3, et les mêmes noms
comme commentaires des fichiers FLAC, OGG et Opus, champs libres des
fichiers M4A ou dans le bloc ID3 d'un fichier WAV :

| Nom du tag | Champ | Format |
|---|---|---|
| `Expiry` ou `Expiry Date` | **Date d'expiration** | `2026-11-08` ou `20261108` |
| `Enable Date` ou `Enabled From` | **Actif à partir du** | `2026-11-08` ou `20261108` |
| `Country` | **Pays** | texte libre comme dans le tag, p. ex. `Austria` |

Majuscules et minuscules, espaces, tirets bas et traits d'union dans le
nom du tag n'ont pas d'importance (`EXPIRY_DATE` vaut `Expiry Date`).
Une date dans un autre format est ignorée ; le journal de l'analyzer
nomme le fichier.  Une date d'expiration atteinte ou une date
d'activation encore à venir désactive la piste aussitôt.  Le pays n'est
rempli que si la piste n'en a pas encore.

**Limitation connue : dates dans les fichiers M4A.**  Dans un fichier
M4A, les deux dates, le pays et le type de média se trouvent dans des
champs *freeform* (`----:com.apple.iTunes:Expiry`, `Enable Date`,
`COUNTRY`, `MEDIATYPE`).  RASTATIME les y écrit lorsqu'il réempaquette
un fichier AAC brut et les relit à l'import, mais d'autres éditeurs de
tags et lecteurs n'affichent pas toujours ces champs ou ne les
conservent pas à l'enregistrement.  Cela ne concerne qu'un fichier M4A
que vous modifiez hors de RASTATIME puis importez de nouveau : vérifiez
ses dates dans l'éditeur de piste après un tel import.  Les dates d'une
piste de la bibliothèque sont conservées dans la base de données et ne
sont jamais touchées - RASTATIME ne réécrit pas les fichiers.

**Relire les tags** reprend aussi le pays depuis le fichier (depuis le
2026-11-24, un fichier sans le tag garde le pays défini dans RASTATIME), mais jamais les deux dates : une date définie
dans RASTATIME reste.  Les pistes importées avant le 2026-11-08
reçoivent leur pays une seule fois depuis leurs tags avec
`manage.py backfill_country --yes` sur le poste du studio ; la commande
ne remplit que les pays vides et, sans `--yes`, se contente de compter.

### Type de piste depuis le tag Media Type (depuis le 2026-11-09)

Un fichier peut apporter son propre type de piste : si son tag
**Media Type** nomme un type de piste que RASTATIME connaît, la piste
reçoit exactement ce type à l'import.

- **Où se trouve le tag :** dans la trame ID3 standard `TMED`
  (Media Type) des fichiers MP3 ; `MEDIATYPE` - ou `MEDIA`, comme
  l'écrit MusicBrainz Picard - dans les commentaires FLAC, OGG et Opus
  et les champs libres M4A ; `TMED` dans le bloc ID3 d'un fichier WAV.
  Le genre (`TCON`) reste le genre.
- **Ce qu'il doit contenir :** le code ou le nom d'un type de piste,
  sans tenir compte de la casse - `Jingles`, `JINGLES` et `jngl`
  désignent tous *Jingles*.  Seuls comptent les types que propose la
  boîte de téléversement (Paramètres → Types de piste, *Visibility*
  activée).
- **Ce qu'il remplace :** le type choisi dans la boîte de
  téléversement et le Track Type Upload Default (qu'utilise aussi le
  dossier d'import).
- **Les points de repère suivent :** la détection des points de repère
  à l'import est un réglage du type de piste (*Analyze cue points*) ;
  avec le tag, c'est le type du tag qui décide.
- **Tout le reste est ignoré :** un tag vide, un type mal orthographié
  (`Jingle`) ou une valeur comme `CD` ou `Digital Media`, que
  MusicBrainz écrit dans la même trame, ne change rien ; la piste
  reçoit le type qu'elle aurait sans le tag, et le journal de
  l'analyseur nomme le fichier.

**Relire les tags** définit aussi le type quand le tag nomme un type
connu ; un tag inconnu ou absent laisse le type tel quel.  Un fichier
sans perte converti en MP3 garde le tag.  Le 2026-11-09, aucune piste
de la bibliothèque ne portait ce tag ; les pistes existantes sont donc
inchangées.

### Énergie et brillance (depuis le 2026-11-14)

RASTATIME mesure lui-même deux valeurs de chaque piste musicale et les
affiche sur une échelle de 1 à 10 :

| Valeur | 1 | 10 | Ce qui est mesuré |
|---|---|---|---|
| **Énergie** | calme | très énergique | ce qui se passe dans la musique : attaques et changements, un son dense ou rugueux, la plage de sonie de toute la piste (large = calme) et le niveau de son mastering |
| **Brillance** | sombre (chaud, peu d'aigus) | brillant (beaucoup d'aigus) | où se situe le poids du son entre graves et aigus |

- **Par rapport à votre propre médiathèque :** l'échelle est la
  répartition de la médiathèque elle-même - 5 est une piste typique de
  cette station, 1 et 10 sont le dixième à chaque extrémité.  Les
  valeurs sont une estimation à partir de 30 secondes au milieu de la
  piste (entre les points de cue), ramenées d'abord au niveau
  d'antenne, pour que la sonie ne décide pas seule : le niveau du
  mastering n'est qu'un facteur sur cinq.
- **Quelles pistes (depuis le 2026-11-15) :** seulement les pistes d'un
  type de piste avec *Analyser les caractéristiques audio* (Paramètres →
  Types de piste) - après la mise à jour de base de données 0087, c'est
  *Music* seul.  Jingles, émissions, enregistrements, informations et
  pistes sans type ne sont pas mesurés ; une piste qui reçoit un tel type
  est mesurée quelques minutes plus tard.
- **Quand :** la tâche Windows *RASTATIME-AudioFeatures* mesure toutes
  les dix minutes ce qui est nouveau ; une piste reçoit donc ses
  valeurs quelques minutes après le téléversement (environ 0,1 s de
  calcul par piste, en priorité basse).  L'import et la diffusion ne
  l'attendent pas.  Les pistes sans valeur de sonie (types de piste
  sans mesure de sonie, comme les infos) n'en reçoivent pas.
- **Votre valeur l'emporte :** Edit Track → **Énergie** /
  **Brillance** accepte un nombre entier de 1 à 10, vide efface la
  valeur.  Une valeur que vous saisissez n'est jamais remplacée par
  une mesure ; l'icône d'aide à côté du champ indique la valeur
  mesurée.
- **Médiathèque :** les colonnes *Énergie* et *Brillance* sont
  masquées par défaut (sélecteur de colonnes) ; elles se trient et
  acceptent une plage dans la recherche par colonne (p. ex. `7` à
  `10`).  Trier par *Énergie* est le moyen le plus rapide d'écouter
  les pistes les plus calmes et les plus énergiques.
- **Smart blocks :** critères *Énergie* et *Brillance*
  ([Smart Blocks](#3-smart-blocks)).
- **Uniquement dans la base de données :** les fichiers eux-mêmes ne
  sont pas modifiés.

Pour les administrateurs : enregistrer la tâche une fois après la mise
à jour de base de données 0085, dans un PowerShell administrateur :

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\RASTATIME\infra\scripts\register-audio-features.ps1
```

Le premier passage sur toute une médiathèque se lance à la main avec
`manage.py analyze_audio_features --limit 0 --max-seconds 0` (environ
35 minutes pour 25 000 pistes) ; `--dry-run` montre seulement ce qui
serait mesuré.  La tâche n'écrit dans `logs\audio-features.log` que si
elle a mesuré quelque chose ou si une piste n'a pas pu être mesurée.

Décocher *Analyser les caractéristiques audio* sur un type de piste - ou
déplacer une piste vers un tel type - arrête les nouvelles mesures mais
conserve les valeurs mesurées auparavant, pour que les smart blocks
gardent leur sélection jusqu'à ce que vous en décidiez autrement.
`manage.py analyze_audio_features --clear-unselected` les supprime
(énergie, brillance, BPM et tonalité mesurés ; les valeurs saisies à la
main et les tags BPM des fichiers restent ; `--dry-run` ne fait que
compter).

### Tempo et tonalité (depuis le 2026-11-15)

La même tâche mesure aussi le **tempo** et la **tonalité** des mêmes
pistes (types de piste avec *Analyser les caractéristiques audio*), sur
les mêmes 30 secondes que l'énergie et la brillance :

| Valeur | Où elle apparaît | Ce qu'elle signifie |
|---|---|---|
| **BPM** | le champ et la colonne BPM existants | battements par minute, arrondis |
| **Tonalité** | Edit Track → **Tonalité**, colonne *Tonalité* de la médiathèque | la tonalité en code Camelot et nom d'accord, p. ex. **8A · Am** (la mineur) |

- **Le tempo tel que la pulsation est comptée :** la mesure compte la
  pulsation la plus forte.  C'est ce que font la plupart des logiciels
  de DJ, mais ce n'est pas toujours la façon dont un style est noté :
  le reggae, par exemple, sort le plus souvent au double tempo (autour
  de 120 à 160 au lieu de 60 à 80).  Les valeurs restent cohérentes
  dans toute la médiathèque ; un smart block comme *BPM est dans
  l'intervalle 120 à 130* trouve donc ce qui sonne de façon semblable.
- **Lire la tonalité :** le nombre (1 à 12) est la position sur le
  cycle des quintes, **A** est mineur, **B** est majeur ; 8A · Am est
  la mineur, 8B · C est do majeur.  Les tonalités de **même numéro** ou
  d'**un numéro au-dessus ou en dessous** (8A à côté de 7A, 9A et 8B)
  s'accordent bien.  Trier la colonne *Tonalité* fait donc le tour du
  cycle.  La tonalité est une estimation ; elle peut nommer le relatif
  majeur au lieu du mineur (ou l'inverse), qui sonnent de toute façon
  apparentés.
- **Votre valeur l'emporte :** un BPM ou une tonalité que vous saisissez
  dans Edit Track - ainsi qu'un BPM venu du tag du fichier à l'import -
  n'est jamais remplacé par la mesure ; les icônes d'aide à côté des
  champs indiquent les valeurs mesurées.  Vide efface la valeur.
- **Médiathèque :** la colonne *Tonalité* est masquée par défaut
  (sélecteur de colonnes).  Sa recherche par colonne accepte un code ou
  un nom d'accord (`8A`, `Am`) et trouve exactement cette tonalité.
- **Smart blocks :** critère *Tonalité* avec *est* / *n'est pas* et une
  liste des 24 tonalités ([Smart Blocks](#3-smart-blocks)) ; *BPM*
  existait déjà.
- **Quand :** après l'énergie et la brillance, dans le temps qui reste
  à la tâche (environ 0,3 s par piste) ; un nouveau téléversement reçoit
  ses valeurs quelques minutes après l'import.  Uniquement dans la base
  de données, les fichiers ne sont pas modifiés.

Pour les administrateurs : le tempo et la tonalité ont besoin de leur
propre environnement Python (environ 420 Mo, l'environnement de
production reste intact).  L'installer une fois - et de nouveau quand
`backend\features\requirements.txt` change - sans arrêter de service :

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File C:\RASTATIME\infra\scripts\install-features-venv.ps1
```

Après la mise à jour de base de données 0086, la tâche le prend en
compte d'elle-même ; sans l'environnement, le tempo et la tonalité sont
simplement ignorés.  Une médiathèque entière demande environ deux heures
(`manage.py analyze_audio_features --tempo-key-only --limit 0
--max-seconds 0` la traite en une fois ; `--no-tempo-key` ne mesure que
l'énergie et la brillance).

### Modifier les métadonnées de piste

Cliquez sur une ligne de piste → **Modifier les
métadonnées** dans le menu d'action de la ligne.  Si l'enregistrement est refusé (par exemple une date au mauvais format), l'éditeur reste ouvert et indique la raison au-dessus des champs (depuis le 2026-11-08).

| Champ | Où il finit |
|---|---|
| **Titre** | `cc_files.track_title` |
| **Créateur (Artiste)** | `cc_files.artist_name` |
| **Album** | `cc_files.album_title` |
| **Genre** | `cc_files.genre` |
| **Année** | `cc_files.year` |
| **Pays** (depuis le 2026-11-08) | `cc_files.country` - texte libre, depuis le tag `Country` à l'import ; le champ propose les pays déjà utilisés. La base d'Analytics → [Music by Country](./ANALYTICS.md) ; les blocs intelligents peuvent filtrer dessus (critère *Pays*). Colonne de la bibliothèque *Pays* (masquée par défaut, cherchable). |
| **BPM** | `cc_files.bpm` - depuis le 2026-11-15 mesuré quelques minutes après le téléversement, sauf si le fichier apportait un tag BPM ; une valeur que vous saisissez remplace la mesure définitivement. Voir [Tempo et tonalité](#tempo-et-tonalité-depuis-le-2026-11-15). |
| **Tonalité** (depuis le 2026-11-15) | `cc_files.musical_key` - choisir l'une des 24 tonalités (*8A · Am* = la mineur), mesurée quelques minutes après le téléversement ; une tonalité que vous choisissez remplace la mesure définitivement, vide l'efface. |
| **Énergie** / **Brillance** (depuis le 2026-11-14) | `cc_files.energy` / `brightness` - 1 (calme / sombre) à 10 (très énergique / brillant), mesurées quelques minutes après le téléversement ; une valeur saisie remplace la mesure définitivement, vide l'efface. Voir [Énergie et brillance](#énergie-et-brillance-depuis-le-2026-11-14). |
| **Type de piste** | `cc_files.track_type` — utilisé par les filtres smart-block |
| **Cue In / Out** | `cc_files.cuein` / `cueout` — couper le début / la fin sans re-encodage. Depuis le 30/09/2026, les valeurs restent à l'intérieur du fichier : un cue out au-delà de la longueur est ramené à la longueur, un cue in négatif devient zéro. Une modification est copiée dans les lignes des émissions à venir qui programment la piste (les lignes déjà commencées ne sont pas touchées), et ces émissions sont recalculées - pas besoin de les remplir à nouveau. |
| **Fade In / Out** | `cc_files.fadein` / `fadeout` |
| **Replay Gain** | `cc_files.replay_gain` — utilisé par le moteur de playout pour la normalisation de niveau |
| **Play Count** | Colonne de la bibliothèque (masquée par défaut, sélecteur de colonnes), en lecture seule : combien de fois le titre est passé à l'antenne - un comptage par ligne de l'historique de diffusion, le même chiffre que Historique → File Summary. Triable ; la recherche avancée accepte une plage. Depuis le 2026-10-07. |
| **ID** | Colonne de la bibliothèque (visible par défaut, sélecteur de colonnes), en lecture seule : l'identifiant du fichier dans la base de données, le même numéro que l'API REST et les journaux de diffusion utilisent. Seuls les fichiers le portent - playlists, smart blocks et webstreams ont leurs propres plages de numéros et affichent une cellule vide. Triable ; la recherche avancée accepte une plage. Depuis le 2026-10-16. |
| **Teaser** / **Teaser pour les émissions**, **Type de teaser** | La ou les émissions qu'un jingle annonce et comment (teaser d'émission, teaser du jour « aujourd'hui », teaser du jour « demain ») ; deux champs de l'éditeur de piste et de l'édition groupée, affichés `Nom de l'émission · today` dans la colonne *Teaser* (masquée par défaut, recherchable). Les smart blocks choisissent les jingles qui conviennent avec le critère *Teaser : correspond à la grille* - voir [Automatisation des teasers](./TEASERS.md). Depuis le 2026-10-16. |
| **Crossover** | Comment ce titre rencontre ses voisins (depuis le 2026-09-29 un champ à trois choix ; les deux exceptions s'excluent mutuellement). **As the track type** (comme le type de piste, par défaut) : le titre se chevauche et s'enchaîne selon son type de piste - Settings → Track Types → *Crossfade Duration* - ou, sans valeur à cet endroit, selon la Default Track Crossfade Duration ; depuis le 2026-09-30 il hérite aussi du préréglage *No Fade during Crossover* du type. **No Fade during Crossover** (pas de fondu pendant le crossover, `cc_files.no_fade_crossfade`) : le chevauchement reste, mais ce titre garde son niveau plein pendant que l'autre s'estompe ; à une limite d'émission dépassée, un titre sortant marqué est coupé au lieu d'être fondu. **Exclude from Crossover** (exclure du crossover, `cc_files.exclude_crossfade`) : ce titre ne chevauche jamais un voisin - il démarre à la fin du titre précédent et le suivant démarre à sa fin. Passer à *Exclude* ou en revenir recalcule les lignes des émissions à venir qui programment le titre. |
| **Métadonnées du flux** (depuis le 2026-10-14) | Si l'artiste et le titre de cette piste parviennent aux lecteurs des auditeurs (ICY) et au Live Text. **Comme le type de piste** (défaut) : le préréglage de Settings → Track Types → *Forward Metadata to the Stream*. **Transmettre au flux** / **Ne pas transmettre** : le choix propre de la piste. Pendant une piste sans transmission, le flux affiche « Nom de la station - Nom de l'émission » dans chaque format de Stream Label, comme une source live sans métadonnées. Pour les jingles, identifiants et promos ; l'historique de diffusion n'est pas concerné. |
| **Actif à partir du** (depuis le 2026-11-08) | `cc_files.enabled_from`, format AAAA-MM-JJ, vide = pas de date d'activation. La piste reste désactivée jusqu'à 00:00 ce jour-là ; ensuite le passage horaire la réactive, sauf si elle a été désactivée à la main. Doit précéder la date d'expiration. Depuis le tag `Enable Date` à l'import. Colonne de la bibliothèque *Actif à partir du* (masquée par défaut). |
| **Date d'expiration** | `cc_files.expires_at`, format AAAA-MM-JJ, vide = pas d'expiration. La date compte à partir de 00:00 ce jour-là : une fois atteinte, le passage horaire d'expiration coche **Piste désactivée**. Une date plus tardive ou vidée réactive la piste, sauf si elle a été désactivée à la main. Depuis le tag `Expiry` / `Expiry Date` à l'import. |
| **Piste désactivée** (depuis le 2026-11-08) | `cc_files.disabled`. Cochez-la à la main, ou elle est cochée automatiquement tant que la date d'activation est à venir et dès que la date d'expiration est atteinte. Une piste désactivée n'est plus choisie par les blocs intelligents ; les émissions qui la contiennent déjà continuent de la diffuser, et vous pouvez toujours la programmer à la main. Dans l'éditeur, les champs se suivent avant même l'enregistrement : une date d'expiration jusqu'à aujourd'hui inclus ou une date d'activation après aujourd'hui coche la case ; modifier ou effacer les dates la décoche, sauf si vous l'avez cochée à la main ; décocher la case vide une date d'expiration atteinte et une date d'activation encore à venir. L'enregistrement sans la coche est refusé avec un message tant qu'une date désactive encore la piste. Une coche à la main est enregistrée à part (`cc_files.disabled_by_hand`), si bien qu'une piste que vous avez désactivée reste désactivée quand ses dates changent. Colonne de la bibliothèque *Désactivé* (masquée par défaut, sélecteur de colonnes). |

> **Conseil opérateur.** Définissez **Cue In** sur les
> promos radio / stings qui ont quelques secondes de
> silence au début. Le point de cue est un trim non
> destructif — le fichier sur disque est inchangé, mais
> la lecture commence au cue.

### Supprimer une piste

Ligne → **Supprimer**. La piste est retirée de la
bibliothèque *et* de toute playlist dont elle faisait
partie. Si la piste est actuellement planifiée dans une
émission à venir, vous obtenez un avertissement et pouvez
choisir d'annuler ou de continuer (les lignes de schedule
sont aussi retirées).

Pendant que le serveur supprime, le tableau affiche sa superposition
de chargement et le bouton **Supprimer** indique « Suppression de
N élément(s)… » ; les deux disparaissent une fois la requête
terminée.  Supprimer beaucoup de pistes d'un coup est rapide (depuis
le 2026-11-06, la vérification qu'une rediffusion a encore besoin de
la piste prend des millisecondes au lieu d'environ deux secondes par
fichier).  Si la requête échoue ou expire, un message vous invite à
recharger la page pour voir quels éléments ont été retirés.

> **Comment ça marche sous le capot.** Supprimer enlève la
> ligne `cc_files` et toutes les lignes
> `cc_playlistcontents` / `cc_schedule` qui la
> référencent (CASCADE). Le fichier sur disque est déplacé
> vers `C:\rastatime\media\.trash\` plutôt que délié,
> donc un opérateur qui a supprimé par accident peut
> restaurer pendant 7 jours. Voir
> [`docs/operator/BACKUP.md`](../../operator/BACKUP.md)
> pour le cron de nettoyage de la corbeille.

---

## 3. Smart Blocks

Un **smart block** est une requête. Quand le block est
planifié dans une émission, la requête est évaluée au
moment du build et étendue en un ensemble concret de
pistes. Les smart blocks sont comment vous construisez des
émissions qui disent "jouer 30 minutes de pistes pop
entraînantes d'après 2010" sans choisir manuellement
chaque piste.

### Créer un smart block

Bibliothèque → **+ Nouveau** → **Smart Block**.

| Champ | Signification |
|---|---|
| **Nom** | Visible dans la bibliothèque et sur le calendrier. |
| **Type** | **Statique** — choisit une fois au moment de la création ; l'ensemble ne change jamais. **Dynamique** — re-choisit chaque fois que le block est planifié. |
| **Critères** | Ajouter des lignes : *artiste contient "Bowie"*, *bpm est dans le champ 100 à 130*, *genre est pop*, etc. Les lignes se combinent en ET ; le **+** à côté d'une ligne ajoute une alternative pour le même champ (OU), ex. *genre est pop* **+** *genre est rock*. Depuis le 2026-11-08 aussi *Pays* (p. ex. *pays est Austria* ; *est* et *n'est pas* comparent exactement, *n'est pas* et *ne contient pas* incluent les pistes sans pays). Depuis le 2026-11-14 aussi *Énergie* et *Brillance* (1 à 10, p. ex. *énergie est supérieur à 6* ; les pistes pas encore mesurées ne correspondent jamais, *n'est pas* les inclut). Depuis le 2026-11-15 aussi *Tonalité* (choisir l'une des 24 tonalités dans la liste, p. ex. *tonalité est 8A · Am* ; *n'est pas* inclut les pistes sans tonalité) ; le tempo mesuré remplit *BPM*. Détails sous [Import / Export → blocks.json](./IMPORT_EXPORT.md#blocksjson). |
| **Limiter à** | L'un de : **Nombre de pistes** (ex. 10), **Durée en temps** (ex. 30:00), **Temps restant dans l'émission** (laisse le smart block remplir exactement jusqu'à la fin de l'émission). |
| **Trier** | Aléatoire / plus récent en premier / par artiste / par nombre de lectures / etc. |

> **Conseil opérateur.** La limite **"Temps restant dans
> l'émission"** est la plus utile pour les autoloading
> playlists. Combinée avec une playlist d'intro + outro,
> vous pouvez construire une émission d'une heure en
> tamponnant un intro de 30 s + un smart block `*` + un
> outro de 60 s, et l'auto-build mettra le bon nombre de
> pistes entre les deux.

### Pourquoi un smart block peut retourner moins de pistes que demandé

Les smart blocks cherchent dans **toute la bibliothèque**,
pour tous les rôles - le smart block d'un DJ puise aussi dans
les pistes des autres utilisateurs.  Pour limiter un bloc à
vos propres pistes, ajoutez le critère **Owner**.

Si vous définissez "Limiter à 10 pistes" mais seulement 4
pistes dans la bibliothèque correspondent aux critères,
vous obtenez 4. Le block ne s'arrête pas en erreur.

**Les pistes désactivées** ne sont jamais choisies.  Depuis le
2026-11-08, un bloc intelligent en juge à l'heure de diffusion de la
case, et non au moment du remplissage : l'autoloading remplit une
émission environ une heure à l'avance, donc une piste dont **Actif à
partir du** est le jour d'une émission de 00:07 est choisie pour elle,
et une piste dont la **Date d'expiration** est ce jour-là ne l'est pas.
Une piste désactivée à la main n'est jamais choisie.

> **Comment ça marche sous le capot.** Les critères sont
> stockés dans `cc_blockcriteria`. Au moment du build,
> `BlockExpander.expand()` assemble un PostgreSQL
> `SELECT … WHERE … LIMIT …` sur `cc_files`. Les limites
> de temps restant se convertissent en plafond de durée
> via la méthode `getSecondsRemaining()` de l'épisode
> (depuis le 2026-10-06 le temps libre mis en page :
> `time_filled` = début jusqu'à la fin de la dernière ligne ; le choix
> revient à `Scheduler::pickRemainingBlock()`). Voir ARCHITECTURE §23.19 pour
> l'interaction réserve d'outro avec les smart blocks
> de temps restant.

### Bascules de restriction du pool (Options avancées)

Le tiroir **Options avancées** en bas du dialogue Smart Block
héberge trois bascules de restriction du pool qui
restreignent l'ensemble candidat *avant* l'exécution du tri
+ limite :

| Bascule | Restriction du pool |
|---|---|
| **Allow only tracks not played yet** (Autoriser uniquement les pistes pas encore jouées) | Pistes dont `cc_files.lptime` est `NULL` (le playout ne les a jamais journalisées). Utile pour les blocs de découverte / rotation de nouveau contenu. |
| **Exclude tracks played lately** (Exclure les pistes jouées récemment) | Pistes dont `lptime` est `NULL` *ou* plus ancien que la fenêtre de retour configurée, en **minutes** depuis le 2026-10-23 (1..525600 min, par défaut 1440 = 24 h ; une fenêtre enregistrée en heures est affichée en minutes). Utilisez ceci quand vous voulez éviter une re-rotation récente sans interdire toute lecture antérieure. Le champ compagnon "Exclude tracks played in the last minutes" apparaît lorsque la bascule est activée.  Depuis le 2026-10-16, la fenêtre est mesurée depuis le créneau pour lequel le bloc est développé et **les lignes planifiées comptent aussi** : une piste programmée dans la fenêtre - avant ou après le créneau, y compris les lignes qu'un bloc précédent du même remplissage a placées dans la même émission - est exclue bien qu'elle n'ait pas encore été diffusée.  Depuis le 2026-10-23 cela vaut aussi **au sein d'une playlist** : une playlist est développée bloc par bloc avant toute insertion, et une piste (pour le filtre artistes : un artiste) déjà rassemblée par un bloc précédent ou un élément fixe de la même playlist est laissée de côté par les blocs suivants - deux blocs "Dayteaser" d'une même playlist ne choisissent plus le même teaser. |
| **Exclude artists played lately** (Exclure les artistes joués récemment) | Pistes dont `artist_name` est NULL / vide *ou* dont l'artiste n'a pas été entendu via une autre piste dans la fenêtre de retour configurée, en **minutes** depuis le 2026-10-23 (1..525600 min, par défaut 1440). Utilisez ceci pour éviter que deux pistes du même artiste se regroupent — indépendamment de la piste spécifique jouée. Le champ compagnon "Exclude artists played in the last minutes" apparaît lorsque la bascule est activée. |
| **Allow only tracks with expiry date** (Autoriser uniquement les pistes avec date d'expiration) | Pistes dont `cc_files.expires_at IS NOT NULL`. Utile pour les blocs qui doivent puiser uniquement dans du contenu éphémère (segments d'info datés, bandes-annonces). |

Les quatre se composent en ET et se combinent avec chaque
critère de la section Critères principale.

> **Conseil opérateur.** La bascule "Exclude tracks played
> lately" est la bonne réponse à "joue 30 min de pop, mais
> rien des 4 dernières heures". Combinez-la avec
> `Trier : Aléatoire` pour un auto-build à rotation fraîche
> qui ne sonne jamais répétitif dans la fenêtre configurée.
> Les pistes jamais jouées sont *incluses* par le filtre —
> une piste qui n'est jamais passée à l'antenne ne peut
> évidemment pas être passée "récemment".
>
> La bascule compagnon **"Exclude artists played lately"**
> est la réponse à "ne fais pas suivre une piste des Beatles
> par une autre piste des Beatles pendant au moins 6 heures,
> même si j'ai 50 pistes des Beatles dans le pool". Les deux
> filtres se composent : activez les deux pour obtenir "ni
> piste récente NI artiste récent" en même temps.

> **Comment ça marche sous le capot.** `Exclude played
> lately` ajoute une seule clause `WHERE cc_files.lptime IS
> NULL OR cc_files.lptime < NOW() - INTERVAL 'N minutes'` à
> la requête Propel. La valeur en heures est persistée dans
> `cc_block_criteria` (criteria =
> `exclude_played_lately_minutes`) à côté du master flag
> (criteria = `exclude_played_lately`).  `Exclude artists
> played lately` ajoute une clause `WHERE
> cc_files.artist_name IS NULL OR cc_files.artist_name = ''
> OR NOT EXISTS (SELECT 1 FROM cc_playout_history JOIN
> cc_files ON ... WHERE artist_name matches AND starts >
> NOW() - INTERVAL 'N minutes')` — `NOT EXISTS` court-circuite
> au premier match donc le coût reste borné même avec une
> grande table d'historique.  Persisté comme deuxième paire
> de critères (`exclude_artists_played_lately` + `..._minutes`).
> Aucun changement de schéma pour les deux filtres —
> rétrocompatible avec les smart blocks créés avant la
> fonctionnalité respective (lignes manquantes = désactivé).
> Voir ARCHITECTURE §23.21.
>
> **Spread intra-bloc (2026-05-25).** Le filtre SQL ci-dessus
> garde le pool de candidats sans artiste / piste joué dans
> les N dernières h *en dehors* du bloc.  Mais le bloc lui-
> même peut quand même contenir deux pistes des Beatles
> consécutives — le SQL ne regarde que l'historique, pas ce
> que le bloc s'apprête à jouer.  Une seconde passe s'exécute
> après la construction de la liste de pistes dans
> `Block::applyWithinBlockSpread()` : pour chaque slot de la
> liste originalement sélectionnée, la piste originale est
> essayée d'abord ; si son artiste (ou file id selon le
> filtre actif) se trouve dans la fenêtre de temps écoulé
> des pistes déjà placées, le moteur tire un remplaçant non-
> conflictuel du pool SQL-filtré plus large (jusqu'à 500
> pistes) à la place.  La durée du bloc reste la même ; seul
> le choix de piste change.  S'il n'y a plus de remplaçant
> non-conflictuel dans le pool, l'originale est placée
> quand même et une entrée `Logging::warn` apparaît dans
> `legacy.log` pour que l'opérateur voie quand le pool était
> trop étroit pour le spread configuré.

### « Allow last track to exceed time limit » (Options avancées)

Avec une limite de temps (minutes, heures, temps restant), le bloc
ajoute des pistes jusqu'à atteindre la limite, et avec cette case
la dernière peut la dépasser.  Pour le **remplissage par
autoloading** (depuis le 26/10/2026), la case signifie aussi : la
dernière piste du bloc peut dépasser la **fin de l'émission** - en
entier si l'émission suivante a « Allow delayed start », sinon
coupée à la fin si au moins la moitié passe.  Pour un bloc
d'épisodes (« limit: 1 item »), la case n'est nécessaire que devant
une émission qui doit commencer à l'heure ; voir [Autoloading
Playlists](./AUTOLOADING_PLAYLISTS.md) §4.

### Modifier un smart block

Cliquez sur le block → **Modifier**. Changer les critères
ne change *pas* rétroactivement les émissions qui ont
déjà été construites — seulement les futures évaluations.

---

## 4. Playlists

Une **playlist** est une liste ordonnée d'items, où chaque
item est une piste, un smart block, un webstream ou un
line-in. Les playlists sont les briques de construction
du contenu d'émission.

### Créer une playlist

Bibliothèque → **+ Nouveau** → **Playlist**.

L'éditeur de playlist s'ouvre avec la playlist à gauche
et la bibliothèque à droite. Glissez les items de la
bibliothèque sur la playlist ; réordonnez par
glisser-déposer. Définissez crossfades et points de cue
par item si nécessaire.
Au lieu de glisser, vous pouvez aussi sélectionner des items et
cliquer **Add to current playlist** dans la barre d'outils de la
bibliothèque, ou choisir **Add to Playlist** dans le menu contextuel
d'une ligne (titres, smart blocks, flux web, entrées ligne ; depuis le
2026-10-21).  Les deux visent l'onglet d'édition actif ; si **Scheduled
Shows** est actif, le bouton ajoute à l'émission à la place.

| Comportement par type d'item |  |
|---|---|
| **Piste** | Joue comme configurée (cue in / out, fade in / out). |
| **Smart Block** | S'étend au moment du build, pas au moment de l'édition de la playlist. |
| **Webstream** | Joue pour la durée configurée de la ligne de playlist (par défaut 60 min, peut être surchargée). Voir [Webstreams](./WEBSTREAMS.md). |
| **Line-In** | Joue pour la durée configurée de la ligne de playlist. Voir [Line-In](./LINE_IN.md). |

### Longueur par défaut

Chaque playlist a une **Longueur par défaut** qui apparaît
comme la durée nominale de la playlist dans la
bibliothèque. Pour une playlist contenant seulement des
pistes, c'est la somme des durées des pistes. Pour une
playlist contenant des smart blocks / webstreams /
line-ins, la longueur par défaut est ce qui *jouerait* si
chaque item variable tournait pour sa durée configurée.

### Supprimer une playlist encore utilisée par des émissions (depuis le 28/10/2026)

Quand vous supprimez une playlist de la bibliothèque, RASTATIME vérifie
d'abord quelles émissions l'utilisent comme playlist **autoloading**,
**intro** ou **outro**, et si elle est l'intro / l'outro par défaut de la
station (Settings → General).  La question de suppression liste ces
émissions.  Si vous confirmez, les émissions perdent la playlist **et**
leur case *Add Autoloading Playlist* est décochée, pour que le
calendrier montre l'état réel plutôt qu'une émission qui paraît remplie
et reste silencieuse.  Choisissez ensuite une autre playlist dans le
dialogue de l'émission.  Avant le 28/10/2026 la case restait cochée et
l'émission vide ; le tableau de bord avertit désormais aussi de telles
émissions jusqu'à 48 heures à l'avance (voir
[Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md), section 7).

### Utiliser une playlist dans une émission

Deux chemins :

1. **Ponctuel** : glissez la playlist sur une émission
   vide dans le show-builder. Les items de la playlist
   sont *aplatis* dans le planning au point de glisser.
   La playlist d'origine n'est pas liée à l'émission —
   modifier la playlist plus tard n'affecte pas le
   planning.

2. **Autoloading** : attachez la playlist à la définition
   d'émission dans la section **Autoloading Playlist** du
   formulaire d'édition d'émission. Chaque futur
   épisode de l'émission aura les items de la playlist
   construits automatiquement dans son planning.
   Modifier la playlist *affecte* les futurs builds.
   Voir [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md).

> **Conseil opérateur.** Une seule playlist peut servir à
> double usage : glissez-la sur une émission ad-hoc et
> attachez-la aussi comme autoloading playlist pour une
> émission récurrente. Les deux utilisations sont
> indépendantes.

---

## 5. Webstreams et Line-Ins comme items de bibliothèque

Les [Webstreams](./WEBSTREAMS.md) comme les
[Line-Ins](./LINE_IN.md) apparaissent dans la bibliothèque
et se comportent comme des pistes quand planifiés :
glissez-les sur une émission ou dans une playlist
exactement de la même façon.

Leurs chapitres par fonctionnalité couvrent les
spécificités (format d'URL, authentification, probing de
périphérique, etc.). Le point d'entrée Bibliothèque est
le même que pour tout autre item.


### Dupliquer (depuis le 2026-12-03)

Le menu contextuel propose **Duplicate** (dupliquer) pour les listes de
lecture, les blocs intelligents, les webstreams et (depuis le
2026-12-03) les entrées ligne.  La copie s'appelle *Copy of …*, vous
appartient et reprend tous les réglages de l'original : un webstream
garde son adresse, sa description, sa durée par défaut, son gain
d'entrée et son tampon ; une entrée ligne son périphérique, ses canaux,
son gain d'entrée, sa durée par défaut et sa description.  Depuis le
2026-12-03, l'entrée demande les droits de **Edit...** : administrateurs
et responsables de programme pour tout élément, les autres pour les
listes de lecture, blocs intelligents et webstreams qu'ils ont créés ;
seuls les administrateurs et les responsables de programme dupliquent
les entrées ligne.  Depuis le 2026-12-06, la copie d'un bloc intelligent
garde aussi ses titres avec leurs points de repère et leurs fondus - les
titres fixes d'un bloc statique et l'aperçu généré d'un bloc dynamique
(que la diffusion tire de toute façon à nouveau).

---

## 6. Actions en masse

Cochez la case au début de chaque ligne, puis utilisez la
barre d'outils qui apparaît au bas du tableau :

| Action | Effet |
|---|---|
| **Ajouter à une playlist** | Ajouter les lignes sélectionnées à une playlist existante de votre choix. |
| **Supprimer** | Supprimer les lignes sélectionnées. Même sémantique de confirmation-si-planifié que la suppression d'une seule ligne. |
| **Modifier** | Une piste sélectionnée : son onglet d'édition, comme avant. **Deux pistes ou plus sélectionnées (depuis le 2026-10-08) : un seul dialogue pour toutes** - créateur, album, genre, année, type de piste, langue, mood, label, compositeur, chef d'orchestre, copyright, pays (depuis le 2026-11-08), actif à partir du et date d'expiration (`none` les efface), piste désactivée (*Oui* / *Non* ; depuis le 2026-11-08, *Non* vide aussi les dates d'expiration atteintes et les dates d'activation encore à venir), description. Les champs vides restent inchangés, un champ rempli est écrit dans chaque piste sélectionnée ; titre, numéro de piste, BPM, points de repère et pochette restent par piste. Base de données seulement, comme l'éditeur simple (les tags dans les fichiers sont lus à l'import et jamais réécrits). Les pistes que vous ne pouvez pas modifier sont ignorées et comptées dans le résultat. |
| **Transférer le propriétaire** | Réassigner la propriété (Admins seulement). Utilisé quand un DJ part et que ses fichiers doivent passer au compte de la station. |
| **Cue Points** | Détecte les points de repère des pistes sélectionnées à partir de l'audio (la même détection de silence que l'analyseur exécute à l'import : moins de −60 dB pendant au moins 0,3 s au début ou à la fin) et les enregistre. Les émissions à venir qui programment ces pistes reprennent les nouvelles valeurs et sont recalculées. Les pistes de plus de 15 minutes sont ignorées - l'action est prévue pour les jingles et autres éléments courts. Depuis le 30/09/2026. **Depuis le 28/11/2026, la détection tient aussi compte du niveau qu'une piste a à l'antenne** (ajustement de sonie compris) : un fondu de sortie qui reste plus faible que −50 dB pendant plus de 4 s - le niveau à partir duquel l'alerte de blanc compte du silence - se termine désormais 1 s après son dernier moment plus fort, et un fondu d'entrée lent commence 0,5 s avant son premier. Les passages calmes plus courts restent, le fondu enchaîné les couvre ; une fin calme de plus de 30 s ou un début calme de plus de 15 s n'est pas touché, car il peut être voulu - raccourcissez-le au besoin dans l'éditeur de piste. La même règle s'applique à l'import (pour les types de piste avec *Analyze cue points*) et aux épisodes de podcast téléchargés. |
| **Relire les tags** *(depuis le 2026-10-21)* | Relit les tags des pistes sélectionnées depuis les fichiers sur le disque - pour les fichiers que vous avez modifiés dans Windows après l'import.  RASTATIME ne relit jamais un fichier de lui-même : la base de données est la vérité pour la bibliothèque et le playout.  Le bouton remplace titre, artiste, album, genre, année, numéro de piste, compositeur, copyright, label, ISRC, BPM, humeur, langue, commentaire et (depuis le 2026-11-08) pays par le contenu du fichier (un tag absent du fichier vide la colonne ; un tag BPM absent donne depuis le 2026-11-15 le tempo mesuré ; un tag COUNTRY absent garde le pays depuis le 2026-11-24), définit le type de piste que nomme un tag **Media Type** (depuis le 2026-11-09 ; un tag inconnu ou absent laisse le type) et met à jour la somme de contrôle et la taille ; tout le reste défini uniquement dans RASTATIME (teaser, points de repère, sonie, dates d'expiration et d'activation, demandes) est conservé.  Administrateurs et responsables de programme pour chaque fichier, les autres pour les leurs.  Le fichier est seulement lu, une piste à l'antenne ne risque rien - mais ne modifiez un fichier dans Windows que s'il n'est pas programmé, le playout lit directement la bibliothèque. |

---

## 7. Foire aux questions

### "J'ai téléversé une piste et elle n'est jamais apparue."

Vérifiez le badge de statut de téléversement :

- **Jaune (Avertissement)** : le fichier a été importé
  mais la vérification de jouabilité a produit des
  avertissements (typiquement un MP3 mal encodé avec des
  problèmes de trame finale). Le fichier *va* jouer ;
  vous pouvez ignorer l'avertissement.
- **Rouge (Échec)** : le fichier est injouable ou
  l'analyseur de métadonnées a planté. La ligne est
  supprimée de la liste de la bibliothèque (la puce
  filtre **Imports échoués** sur la page de statut de
  téléversement les montre).
- **Pas de badge mais pas de ligne** : le service
  analyzer ne tourne pas. Vérifiez
  `Get-Service RASTATIME-ANALYZER`.

> **Téléversements échoués (depuis le 28/10/2026).**  Le filtre de la page
> d'envoi affiche **Failed (N)** dès qu'un envoi a échoué, et la ligne dit
> *pourquoi* (la raison de l'analyzer, p. ex. « ffprobe could not read the
> file »).  **Download** fournit l'original tel qu'il a été envoyé, pour
> l'examiner ou le réparer ; **Clear** supprime la ligne avec l'original
> que l'analyzer conserve dans `organize/` pour les imports échoués.  Le
> tableau de bord avertit quand des envois échoués de plus d'une heure
> attendent ou quand des fichiers de plus d'un jour restent dans
> `organize/`.  Un type de dégât est réparé automatiquement : un fichier
> WAV avec un bloc de tags ID3 devant son en-tête RIFF est dégagé et
> importé.

> **Les fichiers endommagés ou tronqués sont refusés (depuis le
> 21/11/2026).**  L'analyzer décode entièrement chaque fichier avant de le
> classer.  Si le son s'arrête plus de 2 secondes et plus de 1 % avant la
> durée que le fichier annonce (par exemple un téléchargement
> interrompu), l'import échoue avec la raison *« The file could not be
> played: it decodes only 87.9 of its 293.4 s (damaged or cut short) »*.
> Sinon, un tel fichier passerait à l'antenne, s'arrêterait trop tôt et
> laisserait un silence jusqu'au début prévu de l'élément suivant.
> Remplacez-le par une copie complète.  Les petits défauts tout à la fin
> d'un fichier (le cas d'avertissement ci-dessus) restent acceptés.  Les
> fichiers déjà présents dans la bibliothèque ne sont pas revérifiés.

> **Vérifier les fichiers déjà présents dans la bibliothèque (depuis le
> 21/11/2026).**  Le contrôle à l'import ne voit pas les fichiers importés
> avant lui.  Sur la machine du studio, `rastatime-api scan_damaged_files` (PowerShell
> dans `C:\RASTATIME`) décode une fois chaque fichier de la bibliothèque
> selon la même règle et écrit un rapport,
> `logs\damaged-files-<date>.csv` (id, artiste, titre, chemin, durée
> enregistrée, cue-out, durée décodable).  Il ne modifie rien - pour chaque
> fichier du rapport, décidez vous-même : cocher *Disabled*, remplacer le
> fichier ou supprimer la piste.  Un passage complet dure environ une heure
> pour 25 000 fichiers et occupe un cœur de processeur en basse priorité ;
> `--resume` reprend un passage interrompu.

> **Le moteur de diffusion vérifie aussi chaque fichier (depuis le
> 24/11/2026).**  Liquidsoap, qui diffuse les fichiers à l'antenne, possède
> son propre décodeur intégré.  Dans de rares cas, il refuse un fichier que
> tous les autres contrôles acceptent, et tout l'élément reste muet.
> L'analyseur demande donc à Liquidsoap lui-même s'il peut lire chaque
> nouveau fichier.  Si ce n'est pas le cas, le fichier est réempaqueté sans
> perte (même son, mêmes tags, nouveau conteneur) puis vérifié à nouveau ;
> c'est la copie réempaquetée qui entre dans la bibliothèque.  Si Liquidsoap
> la refuse encore, le fichier est réempaqueté une fois de plus sans son
> image de pochette intégrée (pour un fichier de la bibliothèque, l'image
> était en cause) ; la pochette affichée dans la bibliothèque est conservée,
> car elle est enregistrée à part lors du téléversement.  Ce n'est que si
> cela n'aide pas non plus que l'import échoue avec le motif *"The file
> could not be played: the playout engine (Liquidsoap) cannot decode it,
> not even after a lossless remux (also tried without the embedded
> picture)"*.  Le contrôle ajoute environ une demi-seconde par fichier.

> **Vérifier la bibliothèque avec le moteur de diffusion (depuis le
> 24/11/2026).**  Sur la machine du studio, `rastatime-api
> scan_liquidsoap_decode` (PowerShell dans `C:\RASTATIME`) interroge
> Liquidsoap sur chaque fichier de la bibliothèque et inscrit ceux qu'il ne
> peut pas lire dans `logs\liquidsoap-decode-<date>.csv`.  Cela prend
> quelques minutes pour 25 000 fichiers et ne modifie rien.  Avec
> `--repair` (éventuellement `--ids 123 456`), il réempaquette ces fichiers
> sans perte : l'original est conservé dans `_replaced\remux-<date>\` dans
> le dossier de stockage, le fichier réempaqueté prend sa place.  Les
> fichiers diffusés dans les 6 prochaines heures sont ignorés.

### "J'ai téléversé un fichier WAV et la bibliothèque affiche un MP3."

C'est voulu : les fichiers sans perte sont convertis en MP3 320 kbit/s
à l'import (section 2, *Formats de fichier à l'import*).  Pour garder
un fichier sans perte, désactivez Paramètres → **Machine locale** →
**Format d'import** avant de le téléverser.

### "Pourquoi mon smart block retourne-t-il les mêmes pistes à chaque fois ?"

Vous avez probablement choisi **Statique** au lieu de
**Dynamique**. Modifiez le block et changez le type ; le
prochain build re-requêtera.

### "Puis-je importer une structure de dossier en préservant les noms de sous-dossiers ?"

Le Dossier d'import local préserve les noms de
sous-dossiers comme champ **album** des pistes importées
si aucun tag ID3 album n'est défini. C'est le motif
opérateur le plus courant pour une archive musicale de
longue traîne.  Dans la bibliothèque le fichier est ensuite
rangé sous `imported/<artiste>/<album>/` ; un fichier sans tag
artiste va dans `imported/tagless/` (depuis le 2026-10-24).

### "Quelle est la taille de fichier maximale ?"

Le téléverseur navigateur est limité par
`LimitRequestBody` d'Apache — par défaut 100 MB. Le
Dossier d'import local n'a pas de limite pratique (les
fichiers sont lus depuis le disque, pas POSTés).

---

## Où aller ensuite

* [Calendrier](./CALENDAR.md) — comment mettre les items
  de bibliothèque à l'antenne.
* [Modèles d'émission](./SHOW_TEMPLATES.md) — réutiliser
  les paramètres d'émission.
* [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md) —
  laisser les émissions se remplir elles-mêmes depuis une
  playlist.
* [Webstreams](./WEBSTREAMS.md) et [Line-In](./LINE_IN.md)
  pour le détail par type des deux items les plus récents.
