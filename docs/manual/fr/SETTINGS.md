# Paramètres

> **Où vous êtes dans le manuel.** Ce chapitre est l'index du menu
> Paramètres.  Il documente directement les pages *Général* et *Statut*
> et renvoie au chapitre dédié pour chaque autre page.  Vérifié par
> rapport à l'interface le 25/10/2026.

Le menu Paramètres est la surface de configuration de la station.  La
plupart des pages appartiennent aux **Admins** ; un
**Program Manager** voit *Mon profil*, *Show Templates*, *Auto DJ* et les
producteurs sous *Archivage* ;
les invités et les DJ ne voient que *Mon profil*.  Voir
[Utilisateurs et rôles](./USERS_AND_ROLES.md) §2 pour la matrice
complète des permissions.

---

## 1. Le menu Paramètres

Navigation de gauche → **Paramètres** ouvre le sous-menu :

| Page | Rôle | Qui | Chapitre |
|---|---|---|---|
| **Mon profil** | Vos nom, e-mail, mot de passe, langue d'interface et fuseau horaire. | tous | [Utilisateurs et rôles](./USERS_AND_ROLES.md) §4 |
| **Général** | Nom et description de la station, langue, début de semaine, API publique, page radio, logo, fond de la page d'accueil, favicon, couleur principale, fondus enchaînés, type de piste des téléversements, playlists d'automatisation, Live Text Info, Radioplayer Feed, TuneIn, Dangerous Options. | Admin | Ce chapitre §2 |
| **Utilisateurs** | Créer, modifier et supprimer des utilisateurs, définir leur type. | Admin | [Utilisateurs et rôles](./USERS_AND_ROLES.md) §3 |
| **Flux** | Flux de sortie (débit, point de montage, codec), entrées pour les connexions en direct, identifiant Master. | Admin | [Flux](./STREAMS.md) |
| **Machine locale** | Carte son, dossier et format d'import, dossier et format d'enregistrement, emplacement de la bibliothèque. | Admin | [Machine locale](./LOCAL_MACHINE.md) |
| **Types de piste** | Types de piste avec leurs préréglages de fondu, crossover et métadonnées du flux et leur analyse des points de repère à l'import. | Admin | [Bibliothèque](./LIBRARY.md) |
| **Types d'émission** | Les types d'émission pour Modifier l'émission → What → **Type d'émission** et les rapports (depuis le 2026-11-16, voir ci-dessous). | Admin | Ce chapitre §1 |
| **Auto DJ** | Remplissage des trous et complément des émissions incomplètes. | Program Manager, Admin | [Auto DJ](./AUTO_DJ.md) |
| **Modèles d'émission** | Aperçu des modèles d'émission enregistrés : renommer, supprimer. | Program Manager, Admin | [Modèles d'émission](./SHOW_TEMPLATES.md) |
| **Archivage** | Producteurs des émissions - une personne ou une équipe chacune (nom, compte facultatif ; un par émission, choisi sous Archivage) ; pour les Admins, en dessous, les utilisateurs cba.media sous lesquels les émissions sont archivées (nom d'utilisateur, mot de passe d'application), test de connexion, limite d'envoi, délai de l'archivage automatique. Jusqu'au 2026-11-03, deux entrées, *Équipe de rédaction* et *Comptes CBA*. | Program Manager (producteurs), Admin | [Archivage](./ARCHIVING.md) |
| **Alertes** | Messages par e-mail et Telegram en cas de silence (dead air), de service arrêté et d'avertissement de pré-vol ; un interrupteur par canal. Depuis le 2026-11-03 ; sous Machine locale depuis le 2026-11-04. | Admin | Ce chapitre §6 |
| **Import / Export** | Utilisateurs, émissions, playlists, smart blocks, webstreams et abonnements podcast en fichiers CSV/JSON, avec aperçu à l'import. | Admin | [Import / Export](./IMPORT_EXPORT.md) |
| **Backup** | Sauvegardes de la base de données et de la configuration, le miroir média, sauvegardes automatiques, restauration. | Admin | [Backup](./BACKUP.md) |
| **Statut** | État des services, espace disque, redémarrages de services, adresses autorisées et bloquées. | Admin | Ce chapitre §3 |

### Types d'émission (depuis le 2026-11-16)

La page **Types d'émission** (sous Types de piste) liste les types
d'émission.  Une
émission en reçoit un sous Modifier l'émission → What → **Type
d'émission** (voir [Calendrier](./CALENDAR.md)).

| Champ | Remarques |
|---|---|
| **Code** | Nom interne court : lettres minuscules, chiffres, `-` et `_`, unique.  Depuis le 2026-12-23, l'[export de réécoute](./RECORD_PER_HOUR.md) l'envoie à RASTAREWIND avec le libellé : si vous le changez, changez-le aussi dans la configuration de RASTAREWIND. |
| **Libellé** | Le nom dans le formulaire de l'émission et dans les rapports. |
| **Compte comme rediffusion** | Les émissions de ce type comptent comme rediffusions dans Analytics → [Programme Minutes](./ANALYTICS.md) §5. |
| **Ordre** | Position dans la liste et dans le formulaire de l'émission. |
| **Émissions** | Combien d'émissions utilisent le type. |
| **Couleur de fond**, **Couleur du texte** | Depuis le 2026-11-24 (migration de base de données 0090) : choisir le type sous Nouvelle émission / Modifier l'émission remplit les couleurs de l'émission ; elles restent modifiables.  Vide = le formulaire laisse cette couleur telle quelle. |
| **Coche « Production propre »**, **Coche « Enregistrer cette émission »** | Depuis le 2026-12-16 (migration de base de données 0095) : choisir le type sous Nouvelle émission / Modifier l'émission coche **Production propre** et / ou **Enregistrer cette émission** de l'émission ; la colonne **Coche automatiquement** les indique.  *Enregistrer cette émission* décoche alors **Lien**, comme un clic à la main. |
| **Choix de la catégorie requis** | Depuis le 2026-12-20 (migration de base de données 0097) : tant que **Catégorie** est un champ obligatoire (Settings → General → *Add/Edit Show*), une émission de ce type ne peut être enregistrée qu'avec une catégorie.  Coché au départ pour chaque type ; décochez-le pour les types dont les émissions n'appartiennent à aucune catégorie - leurs émissions peuvent alors être enregistrées sans catégorie (Nouvelle émission, Modifier l'émission, import d'émissions), et l'astérisque de *Catégorie* disparaît dès que le type est choisi.  La colonne **Catégorie requise** indique Oui / Non. |

Une nouvelle installation apporte Music, Live, Recording, Repeat (compte
comme rediffusion), News et Partner show ; renommez-les, ajoutez-en ou
supprimez-les selon vos besoins.  Un type supprimé laisse ses émissions
sans type.  Les stations qui notaient jusqu'ici le type d'émission dans
le champ genre peuvent le transférer avec
`manage.py transfer_genre_to_show_type` (d'abord à blanc, voir
ARCHITECTURE §23.120).

**Couleurs d'un type** (depuis le 2026-11-24).  La colonne **Couleurs**
les montre sur le nom.  Une émission garde ses propres couleurs : changer
les couleurs d'un type ne change aucune émission à lui seul, et ouvrir
Modifier l'émission ou appliquer un modèle ne recolore pas non plus -
seul le choix du type dans le formulaire le fait.  **Appliquer les couleurs** dans
la ligne d'un type (visible quand le type a des couleurs et des
émissions) donne, après une question, les couleurs du type à toutes ses
émissions ; une couleur que le type laisse vide reste telle que chaque
émission l'a.

**Cases cochées par un type** (depuis le 2026-12-16).  Les cases ne sont
cochées que lorsque le type est choisi à la main dans le formulaire de
l'émission : choisir un autre type ne décoche rien, ouvrir Modifier
l'émission ou appliquer un modèle ne change aucune case, et les émissions
déjà enregistrées restent telles quelles.  **Appliquer production
propre** dans la ligne d'un type qui coche *Production propre* (visible
tant que certaines de ses émissions ne sont pas cochées) la coche, après
une question, pour toutes ses émissions.  Cela modifie aussi les
chiffres des années passées dans Analytics → [Programme
Minutes](./ANALYTICS.md) et Participants.  Ce bouton n'existe pas pour
*Enregistrer cette émission* : il activerait l'enregistrement de tous
les épisodes à venir.

Les sources Line-In se gèrent sous **Tableau de bord → Line Inputs**
(voir [Line-In](./LINE_IN.md)) ; les langues d'interface sont traitées
dans [Langues](./I18N.md).

---

## 2. Général

Paramètres → **Général**.

La page est divisée en **sections repliées** (depuis le 08/10/2026) : le
nom et la description de la station restent en haut, en dessous
*Station*, *Styling*, *Playout*, *Automation* et *Ajouter/modifier une
émission* (depuis le 16/12/2026), puis *Live Text Info*, *TuneIn
Settings* et *Dangerous Options*.  Un clic sur un titre ouvre la
section ; une section qui contient une erreur de validation après
**Enregistrer** s'ouvre d'elle-même.

**Enregistrer** ne prend la page en compte que lorsqu'elle est
entièrement chargée (depuis le 28/11/2026).  Un clic pendant que la page
se charge encore, ou sur une page dont le chargement a été interrompu,
n'enregistre rien et affiche *« Non enregistré : la page n'était pas
encore entièrement chargée ... »* - rechargez la page (F5) et
enregistrez à nouveau.  Auparavant, un tel enregistrement pouvait vider
les champs situés plus bas (Live Text Info, Radioplayer Feed).

### En haut de la page

| Champ | Notes |
|---|---|
| **Nom de station** | Visible partout - titre de page, métadonnées du flux, page radio. |
| **Description de station** | Texte libre, utilisé dans les flux podcast et sur la page radio. |

### Station

| Champ | Notes |
|---|---|
| **Langue par défaut** | Langue d'interface des nouveaux utilisateurs et de l'écran de connexion d'un navigateur qui ne s'est encore jamais connecté, et langue de tous les widgets (dates, jours de la semaine, boutons ; depuis le 25/10/2026). Chaque utilisateur garde sa propre langue de Mon profil. |
| **Fuseau horaire de la station** | Affiché pour information seulement.  Le fuseau horaire de la station se règle dans `config/rastatime.conf` (`general.timezone`) ; chaque utilisateur peut choisir un fuseau d'affichage dans Mon profil. |
| **La semaine commence le** | Premier jour de la semaine dans le calendrier et dans les widgets (Weekly Schedule, Multi-View Schedule). |
| **Public RASTATIME API** | *Enabled* permet aux widgets intégrés dans d'autres sites web de lire les données de programmation. Nécessaire pour les widgets de programme intégrables. |
| **Afficher le bouton de connexion sur la page radio ?** | Affiche un bouton de connexion sur la page radio publique. |
| **Désactiver la page radio publique et rediriger vers la connexion ?** | Les visiteurs de l'adresse de la station arrivent directement à la connexion. |
| **Longueur minimale des mots de passe** (depuis le 09/12/2026) | Le nombre minimal de caractères d'un nouveau mot de passe de compte utilisateur : de 8 à 64, par défaut 12. Les autres règles de mot de passe (pas de mot de passe courant, ni nom d'utilisateur ni noms, au plus 72 octets) sont dans [Utilisateurs et rôles](./USERS_AND_ROLES.md#règles-de-mot-de-passe-depuis-le-09122026). Les mots de passe déjà définis restent valables. |

### Styling

| Champ | Notes |
|---|---|
| **Logo de station** | Image en haut à gauche de chaque page. Jusqu'à 1 Mo, JPG / PNG / GIF / WebP ; **Supprimer** l'efface. |
| **Image de fond de la page d'accueil** | La photo derrière la page d'accueil publique (`/`). JPG, PNG ou WebP jusqu'à 5 Mo ; 1920 px de large et 1 Mo ou moins recommandés. Stockée comme fichier sous `landing/` dans l'emplacement de la médiathèque (le miroir de sauvegarde nocturne l'emporte) ; **Supprimer** rétablit l'image intégrée. Effective au prochain chargement de la page d'accueil (le navigateur garde l'image une semaine, un nouveau téléversement reçoit une nouvelle adresse). Depuis le 2026-10-07. |
| **Favicon de station** | Image dans l'onglet du navigateur. Jusqu'à 200 Ko, PNG / JPG / GIF / ICO. Rendue comme URI data:.  Sans téléversement (ou après **Enlever**), le favicon RASTATIME s'affiche - RASTA / TIME sur jaune (depuis le 2026-12-17). |
| **Couleur principale** | La couleur d'accent de toute l'interface, de la page radio et des widgets — liens, surbrillances, lignes sélectionnées, entrée de menu active et onglet actif de Playout History, barres de progression et de stockage, barres de défilement, flèches de section, bouton lecture et volume du lecteur, onglets, boutons et surbrillances des widgets, le graphique de la page d'erreur. Saisissez `#rrggbb` ou utilisez le sélecteur à côté du champ ; **Rétablir la valeur par défaut** remet l'orange (`#ff5d1a`). Effectif au prochain chargement de page. Choisissez une couleur qui se détache du fond gris foncé ; le texte posé dessus passe de lui-même du blanc au noir. Les couleurs de signalisation (erreurs, avertissements, couleurs des émissions dans le calendrier) et la barre de remplissage des émissions dans le calendrier (toujours orange) ne changent pas. |
| **Couleur secondaire** | La deuxième couleur de l'interface (depuis le 26/10/2026) : la barre de progression de l'émission dans l'en-tête, le repère au bord droit de l'entrée active du menu du tableau de bord (Tracks, Playlists, Smart Blocks, …) et des sous-menus de Settings, Analytics, Help et Widgets, la piste en cours dans les Scheduled Shows du tableau de bord, et les boutons Upload, New Show, New Log Entry, Add, New et semblables. Saisissez `#rrggbb` ou utilisez le sélecteur à côté du champ ; **Rétablir la valeur par défaut** remet le bleu clair (`#1adeff`). Les boutons portent un texte blanc : pour eux, la couleur n'est assombrie qu'autant que la lisibilité l'exige (défaut : `#0e7a8c`, avant `#246b86`) ; le texte sur la ligne de la piste en cours passe de lui-même du noir au blanc. S'applique au prochain chargement de page. |
| **Taille du texte des créneaux d'émission dans le calendrier** | *(Depuis le 17/12/2026)* Taille de l'heure et du nom dans les créneaux d'émission du calendrier (vues jour, semaine et mois) : **85 %** (par défaut, comme avant), 100 %, 115 % ou 130 % du texte du calendrier. S'applique à toute la station, donc à tous ceux qui utilisent le calendrier ; un calendrier ouvert la reprend à sa prochaine ouverture. Un texte plus grand est coupé plus tôt dans les émissions très courtes - une grille plus fine (en haut à gauche du calendrier) leur donne plus de place. Voir [Calendrier](./CALENDAR.md) §1. |

### Playout

| Champ | Notes |
|---|---|
| **Default Track Crossfade Duration (s)** | Le fondu enchaîné entre deux pistes consécutives **de la même émission** : la piste sortante s'estompe pendant que l'entrante monte sur ce nombre de secondes (1 seconde est typique ; 0 = les pistes s'enchaînent sans chevauchement ; jusqu'à 10 secondes pour des transitions douces). La grille place les lignes consécutives avec exactement ce chevauchement. |
| **Default Show Crossfade Duration (s)** | La transition **à la limite d'une émission** (depuis le 2026-09-27) : l'ancienne émission s'estompe sur ce nombre de secondes tandis que le premier titre de la nouvelle démarre aussitôt à plein niveau — une émission qui commence par un jingle ou un indicatif est entendue dès son premier temps. Même forme et même valeur pour chaque bascule entre **entrées** (piste ↔ webstream ↔ Line-In) : la source entrante est à plein niveau immédiatement, la sortante s'estompe en dessous ; 0 = bascule sèche. Un webstream ou un Line-In programmé dans les deux émissions continue sans coupure. Valeur de départ 1 s. Les deux valeurs sont appliquées par la chaîne audio quelques secondes après l'enregistrement (redémarrage planifié à un moment calme ou à une limite de titre) ; « Appliquer maintenant » dans Paramètres → Machine locale force l'application. |
| *Fondu enchaîné par type de piste* | Paramètres → Types de piste → *Crossfade Duration (s)* (depuis le 2026-09-29) remplace la valeur par défaut pour tous les titres de ce type ; vide = valeur par défaut. Entre deux titres, la **plus petite** des deux valeurs s'applique : un type à 0 s'enchaîne toujours bord à bord - le type *Jingles* fourni commence à 0, car des éléments courts, calés à la seconde, ne doivent pas être raccourcis par un fondu de la longueur d'un morceau. Lors d'un passage entre un titre et un flux web ou une entrée ligne, la plus petite valeur entre celle du titre et la Default Show Crossfade Duration s'applique. Un changement des valeurs par défaut ou d'un type de piste recalcule automatiquement les lignes de toutes les émissions à venir ; les lignes déjà commencées ne sont jamais modifiées. |
| *Pas de fondu par type de piste* | Paramètres → Types de piste → *No Fade during Crossover* (depuis le 2026-09-30) est le préréglage du type pour le champ *Crossover* de l'éditeur de piste : chaque titre du type réglé sur *As the track type* garde son niveau plein pendant que le titre voisin entre ou sort en fondu - le chevauchement lui-même reste tel que la durée de fondu du type l'indique. Prévu pour les jingles ou IDs qui doivent trancher sur la fin d'une chanson. Un titre isolé peut toujours être réglé autrement dans l'éditeur de piste ; un titre exclu du crossover n'a pas de chevauchement dans lequel garder son niveau. Une modification atteint le playout au prochain envoi de la grille ; aucune ligne n'est remise en page puisque le chevauchement ne change pas. |
| *Transmettre les métadonnées par type de piste* | Paramètres → Types de piste → *Forward Metadata to the Stream* (depuis le 2026-10-14) est le préréglage du type pour le champ *Métadonnées du flux* de l'éditeur de piste : décoché, chaque piste du type réglée sur *Comme le type de piste* passe sans artiste / titre sur le flux, les lecteurs affichent « Nom de la station - Nom de l'émission » (jingles, identifiants, promos). Une piste peut passer outre dans son éditeur. |
| *Points de repère par type de piste* | Paramètres → Types de piste → (ouvrir un type) → *Analyze cue points* : indique si l'import détecte le cue in et le cue out (silence au début et à la fin) des pistes de ce type. Décidé une seule fois, à l'import, selon le type de la piste - depuis le 2026-11-09 le type que nomme un tag Media Type. La liste des types de piste n'affiche pas ce réglage ; ouvrez le type pour le voir. Une piste importée sans points de repère peut les recevoir plus tard avec **Cue Points** dans la barre d'outils de la bibliothèque. Depuis le 2026-11-28, l'import raccourcit aussi un long fondu de sortie ou d'entrée plus faible que −50 dB à l'antenne (voir Bibliothèque → **Cue Points**). |
| *Niveau sonore par type de piste* | Paramètres → Types de piste → (ouvrir un type) → *Analyser le niveau sonore* et *Gain fixe (dB)* (depuis le 2026-11-13). Coché (par défaut) : les imports du type sont mesurés (ReplayGain, EBU R128) et mis à niveau selon Paramètres → Streams → Loudness Normalization. Décoché : les pistes du type ne sont pas mesurées et passent avec le gain fixe du type (-30 à 30 dB, 0 = le fichier tel quel) au lieu de la correction mesurée - y compris les pistes du type mesurées auparavant ; *Measure missing files* et la ligne « Measured: N of M » les laissent de côté. Prévu pour des spots partageant un même fond sonore : mesuré fichier par fichier, le fond sortirait plus fort ou plus faible d'un spot à l'autre parce que la voix diffère. Le gain fixe s'applique tant que la Loudness Normalization est sur ReplayGain ou EBU R128 et prend effet à la prochaine synchronisation de la grille ; un tag Media Type qui nomme un tel type décide à l'import comme pour les points de repère. |
| *Caractéristiques audio par type de piste* | Paramètres → Types de piste → (ouvrir un type) → *Analyser les caractéristiques audio* (depuis le 2026-11-15). Coché : les pistes du type reçoivent Energy, Brightness, BPM et Key mesurés quelques minutes après le téléversement (voir [Médiathèque](./LIBRARY.md)) ; après la mise à jour de base de données 0087, seul *Music* est coché, un nouveau type commence décoché. Décoché : plus aucune nouvelle mesure ; les valeurs mesurées auparavant restent jusqu'à ce qu'un administrateur lance `manage.py analyze_audio_features --clear-unselected` (les valeurs saisies à la main et les tags BPM restent). Les pistes sans type de piste ne sont jamais mesurées. Avant la mise à jour de base de données 0087, le champ manque et le type de code `music` est mesuré. |
| **Track Type Upload Default** | Le type de piste attribué aux nouveaux téléversements qui n'en fixent pas. Influence les filtres des smart blocks. Depuis le 2026-11-09, un tag **Media Type** du fichier qui nomme un type de piste l'emporte sur lui et sur le type choisi dans la boîte de téléversement (Bibliothèque → *Type de piste depuis le tag Media Type*). |
| **Trim overbooked shows after autoloading?** | Coupe le contenu d'une émission remplie par autoloading qui dépasse la durée de l'émission. |
| *Propriétaire des imports* | Il n'y a pas de réglage : les fichiers pris par le scan d'arrière-plan du dossier d'import local appartiennent au premier compte administrateur (`admin`), ceux importés avec **Scan Now** à l'opérateur qui a cliqué. |

### Automation

| Champ | Notes | Chapitre |
|---|---|---|
| **Intro / Outro Autoloading Playlist** | Jouée une fois au début / à la fin de chaque émission remplie par sa playlist autoloading (pas dans les émissions de dédicaces ou d'infos trafic) ; une émission peut choisir la sienne. None = pas d'intro / d'outro. | [Playlists autoloading](./AUTOLOADING_PLAYLISTS.md) |
| **Pool de demandes musicales (blocs intelligents)** | Les smart blocks dont les auditeurs peuvent demander les titres. | [Demandes de titres](./SONG_REQUESTS.md) |
| **Traffic-Alert Smart Block** | Le bloc des infos trafic. | [Infos trafic](./TRAFFIC_ALERTS.md) |
| **Show-Shift Filler Playlist** | Remplit le trou quand une émission est décalée. | [Démarrage différé](./DELAYED_START.md) |
| **Teaser du jour "bientôt" : minutes avant l'émission** | Un teaser du jour « bientôt » passe lorsque l'émission annoncée commence dans moins de minutes que cette valeur ; un teaser « aujourd'hui » ne passe alors plus.  Par défaut 15, 0 = désactivé. | [Automatisation des teasers](./TEASERS.md) |
| **Teaser du jour "bientôt" : une émission entre les deux, jusqu'à (min)** | Un teaser du jour « bientôt » passe aussi lorsqu'exactement une émission se trouve entre les deux et que l'émission annoncée commence dans ce nombre de minutes au plus.  Par défaut 60, 0 = désactivé. | [Automatisation des teasers](./TEASERS.md) |
| **Overwrite Podcast Episode Metatags** | Fixe artiste, titre et album des épisodes téléchargés d'après le flux du podcast. | [Bibliothèque](./LIBRARY.md) |
| **Generate a smartblock and a playlist upon creation of a new podcast** | Crée un smart block et une playlist correspondants pour chaque nouvel abonnement podcast. | [Bibliothèque](./LIBRARY.md) |

### Ajouter/modifier une émission (depuis le 2026-12-16)

| Champ | Remarques |
|---|---|
| **Champs obligatoires** | Les champs du formulaire de l'émission (section *Quoi*) qui doivent être remplis en plus du nom : **URL**, **Genre**, **Type d'émission**, **Catégorie**, **Description** ; aucun n'est coché au départ.  Ils s'appliquent sous Nouvelle émission et Édition de l'émission ainsi qu'à l'import d'émissions (Paramètres → [Import / Export](./IMPORT_EXPORT.md), l'aperçu nomme le champ manquant) ; un champ obligatoire porte un astérisque.  La modification d'un seul épisode n'est pas concernée.  *Type d'émission* ne compte que s'il existe au moins un type d'émission.  Le nom est toujours obligatoire et ne doit pas rester *Émission sans Titre*.  Depuis le 2026-12-20, un type d'émission peut dispenser ses émissions de **Catégorie** : Settings → Show Types → **Choix de la catégorie requis** décoché. |

Une émission à laquelle il manque une valeur obligatoire la garde
manquante jusqu'à ce que quelqu'un la modifie : la prochaine **Édition de
l'émission** demande la valeur avant d'enregistrer.  Déplacer une
émission dans le calendrier n'est pas concerné.

### Live Text Info

Section repliable sous les Préférences générales (depuis le 2026-09-28).
La ligne « now playing » sous forme de fichier texte pour d'autres
systèmes (site web, afficheurs, agrégateurs) : une ligne UTF-8, toujours
remplacée, écrite par le playout à chaque changement de titre, webstream,
entrée ligne ou DJ.

| Champ | Notes |
|---|---|
| **Écrire la ligne « now playing » dans un fichier texte ?** | Interrupteur principal. |
| **Format du texte en direct** | Les trois mêmes variantes que le Stream Label (Artist - Title / Show - Artist - Title / Station name - Show name) avec les mêmes replis : une source en direct sans artiste ni titre affiche *Station name - Show name*, le silence affiche le texte Off Air. Indépendant du Stream Label. |
| **Publier sur le web** | Le fichier est servi sous `http://<hôte>/live/now-playing.txt` (fichier statique, sans connexion, indépendant de l'interrupteur Public API). Accessible depuis Internet dès que le serveur web l'est, comme les widgets. |
| **Écrire aussi dans un fichier** | Chemin absolu facultatif (cette machine ou un partage réseau). |
| **Envoyer sur un serveur FTP** | Les champs de connexion apparaissent dès que l'interrupteur est activé.  À chaque changement le fichier est envoyé via FTP, FTPS (TLS explicite) ou SFTP vers le chemin distant ; identifiants propres, distincts de l'import FTP. SFTP exige un `curl` avec libssh2 (celui livré avec Git pour Windows ; le curl intégré à Windows ne le peut pas). Les échecs sont journalisés ; le changement suivant réessaie. |
| **Délai (s)** | Depuis le 2026-11-10.  L'auditeur entend un changement quelques secondes après que le playout l'a signalé (traitement audio, tampons du flux, relais du fournisseur, lecteur).  Chaque ligne est retenue autant de secondes et écrite à son propre moment, dans l'ordre – un jingle suivi du titre suivant pendant le délai s'affiche quand même pour sa durée.  0 = immédiatement (défaut), 0..60.  Mesurez le décalage une fois : notez quand `/live/now-playing.txt` change et quand le nouveau titre s'entend sur un lecteur typique. |

La ligne est construite par le moteur audio à partir des métadonnées
qu'il envoie réellement au flux, titres DJ et titres de webstream compris.
Un paramètre modifié s'applique au prochain changement, sans redémarrage.

### Radioplayer Feed

Section dépliable sous Live Text Info (depuis le 2026-11-10).  Les
partenaires de diffusion (par exemple l'application audio d'un
radiodiffuseur public) affichent les stations absentes de la plateforme
Radioplayer à partir d'un flux JSON au format de la requête « events »
de Radioplayer, qu'ils interrogent toutes les quelques secondes.  RASTATIME
y répond à `https://<hôte>/embed/radioplayer-events` - indépendamment de
Live Text Info et de l'interrupteur de l'API publique.

| Champ | Remarques |
|---|---|
| **Fournir le flux « now playing » (événements Radioplayer) ?** | Interrupteur principal.  Désactivé = l'adresse répond 404. |
| **Access key** | Facultatif.  S'il est défini, le flux ne répond qu'avec `?key=<valeur>` dans l'adresse (sinon 403) ; donnez au partenaire l'adresse complète affichée sous l'interrupteur.  Lettres, chiffres, `-` et `_`. |
| **Station ID (rpId)** | L'identifiant attribué par le partenaire, le cas échéant ; sinon vide. |
| **Station description** | `serviceDescription` de chaque entrée ; vide = la description de la station de cette page. |
| **Nombre de pistes précédentes** | Nombre de titres récemment diffusés listés (0..20, défaut 7). |
| **Ignorer les pistes plus courtes que (s)** | Jingles et identifiants de station restent hors des titres précédents et de « now » (défaut 60, 0 = tout). |
| **Intervalle d'interrogation suggéré (s)** | Envoyé comme `pollNext` (5..120, défaut 6). |
| **Délai (s)** | Depuis le 2026-11-10.  Le flux répond avec l'état d'il y a autant de secondes ; maintenant, suivant et les titres précédents changent donc plus tard (0..60, défaut 0).  L'interrogation du partenaire, le cache de 5 s et les systèmes du partenaire ajoutent déjà quelques secondes – commencez par 0 et ne fixez une valeur qu'après avoir comparé l'application du partenaire avec ce qui s'entend. |

Contenu du flux :

* **previous** - les derniers titres de fichiers diffusés, tirés de
  l'historique de diffusion (ce qui est réellement parti à l'antenne),
  du plus ancien au plus récent, comme chansons (`PE_E`) avec titre,
  artiste, début et fin.
* **now** - le titre de fichier en cours comme chanson avec sa
  pochette.  Pour un webstream, une entrée Line-In, un DJ en direct ou
  un jingle, l'**émission** en cours (`PI`, nom et description de
  l'émission, début et fin) ; sans émission, la station elle-même
  (`SI`).
* **next** - le titre suivant de l'émission en cours, sinon l'émission
  suivante.
* **Images** - la pochette du titre, sinon l'image de l'émission, sinon
  la pochette par défaut (Paramètres → Widgets → Player).  Pochettes et
  images d'émission ne sont liées que tant que l'interrupteur de l'API
  publique les sert (§2) ; sinon la pochette par défaut.
* « now » suit la grille comme le widget Stream Player ; lors d'une
  transition il peut différer de quelques secondes de ce qu'on entend.
  Les modifications sur cette page s'appliquent aussitôt (le flux est
  mis en cache 5 s).

### TuneIn Settings

Section repliable sous les Préférences générales. Depuis le 2026-09-28,
le playout envoie lui-même l'information « now playing » à TuneIn ;
auparavant seuls les démarrages de fichiers étaient transmis et
l'affichage disparaissait après cinq minutes.

| Champ | Notes |
|---|---|
| **Push metadata to your station on TuneIn?** (envoyer les métadonnées à TuneIn) | Interrupteur principal. Activé, le playout envoie titre et artiste à chaque démarrage de piste, le nom de l'émission au démarrage d'un webstream ou d'une entrée ligne, et répète la dernière mise à jour toutes les quatre minutes (TuneIn efface un affichage silencieux depuis cinq minutes). Enregistrer avec l'interrupteur activé vérifie les identifiants auprès de TuneIn et refuse les identifiants invalides. |
| **Station ID**, **Partner Id**, **Partner Key** | Depuis votre compte partenaire TuneIn (AIR API). La clé n'apparaît dans aucun journal. |

Un paramètre modifié est pris en compte au prochain envoi ; pas de
redémarrage. Un DJ en direct (Master / Show Source) n'est pas annoncé ;
la dernière piste reste affichée jusqu'au prochain élément programmé.

### Dangerous Options

Repliées par défaut ; les deux boutons demandent confirmation et sont
réservés aux administrateurs.

| Bouton | Effet |
|---|---|
| **Delete All Tracks in Library** | Supprime chaque piste de la bibliothèque et des grilles à venir (upstream). |
| **Clear Calendar** (depuis le 2026-10-14) | Supprime chaque émission qui **n'a pas encore commencé**, avec son contenu, et met fin à toutes les répétitions. L'émission en cours et tout le passé restent, l'historique de diffusion garde ses noms d'émission. Une émission sans épisode restant est effacée. La confirmation indique combien d'épisodes et d'émissions ont été retirés. |

> **Sous le capot.** Les valeurs sont des lignes de la table `cc_pref`
> (clé / valeur).  Les valeurs par utilisateur (langue, fuseau horaire,
> mises en page des tableaux) sont des lignes `cc_pref` liées à
> l'utilisateur.  La configuration de service qui ne peut pas résider
> dans la base (accès à la base, chemins, fuseau horaire de la station,
> clé API) se trouve dans `config/rastatime.conf`.

---

## 3. Statut

Paramètres → **Statut**.  De haut en bas :

| Section | Contenu |
|---|---|
| **Version de RASTATIME** | La version installée. |
| **Composants** | Bibliothèques PDO et PostgreSQL, configuration de la base et de RabbitMQ, et les services Windows RASTATIME-PLAYOUT, -WORKER, -API, -ANALYZER, -ICECAST et -APACHE avec leur état. Un service affiché arrêté est le signal d'aller voir (`Get-Service RASTATIME-*` dans PowerShell, ou le runbook [`CRASH_RECOVERY`](../../operator/CRASH_RECOVERY.md)). |
| **Espace disque** | Espace libre et utilisé du stockage. |
| **Redémarrages de services** | Un bouton **Redémarrer** par service (Analyzer, API, Apache, Icecast, Playout, Worker), avec ce que fait le service et quand un redémarrage aide, plus **Redémarrer tous les services** (l'interface est injoignable environ 10 secondes). |
| **Adresses autorisées** | Adresses et réseaux qu'aucun frein de connexion ne bloque jamais, chacun avec un commentaire et sa date d'ajout. |
| **Adresses bloquées** | Chaque adresse ou utilisateur actuellement bloqué par niveau (connexion web, connexion DJ, pare-feu) avec **Unblock** et **Allow**. |

Les deux listes d'adresses sont décrites dans
[Utilisateurs et rôles](./USERS_AND_ROLES.md) §8.

Ce que coûte un redémarrage :

| Service | Effet d'un redémarrage |
|---|---|
| **Playout** | Le pilote de la grille redémarre ; pas pendant une émission en direct.  Le moteur audio (Liquidsoap) est un service à part (RASTATIME-LIQUIDSOAP) et continue de jouer ce qu'il a en file. |
| **Icecast** | Tous les auditeurs et toutes les sources sont déconnectés ; les sorties se reconnectent en quelques secondes, les auditeurs doivent se reconnecter. Seulement dans une fenêtre calme. |
| **Apache** | L'interface web est injoignable quelques secondes. |
| **API**, **Worker**, **Analyzer** | Le travail en arrière-plan s'interrompt brièvement ; aucun effet sur le flux. |

> **Conseil opérateur.** Ne redémarrez que le service qui pose
> problème.  La séquence complète se trouve dans
> [`RESTART_ORDER`](../../operator/RESTART_ORDER.md).

Les **avertissements preflight** ne sont pas une section de cette page :
ils apparaissent comme bannière sur chaque page.  Un exemple : **échec de
téléchargement de podcast** (depuis le 08/10/2026) - quand un
téléchargement d'épisode automatique ou manuel échoue, un avertissement
nomme le podcast, l'épisode, le nombre de tentatives, la dernière
tentative et la raison (code HTTP ou « API unreachable »).  Il disparaît
de lui-même quand le téléchargement réussit plus tard ou que le podcast
est retiré.  Vérifiez le flux et l'adresse de téléchargement de
l'épisode sous Bibliothèque → Podcasts.

---

## 4. Foire aux questions

### « J'ai changé un paramètre mais rien ne se passe. »

La plupart des paramètres s'appliquent immédiatement ou au prochain
chargement de page.  Exceptions :

| Paramètre | S'applique |
|---|---|
| Fondus enchaînés, flux, carte son | Au redémarrage de la chaîne audio - planifié automatiquement à un moment calme ; **Appliquer maintenant** dans Paramètres → Machine locale le force. |
| Couleurs principale et secondaire, logo, favicon | Au prochain chargement de page (F5). |
| Votre propre langue | Au prochain chargement de page ; l'écran de connexion de ce navigateur suit à partir de la prochaine connexion (auparavant la langue par défaut). |
| Live Text Info, TuneIn | Au prochain changement de titre ou de source (le délai Live Text compte à partir de ce changement). |
| Radioplayer Feed | Aussitôt (le flux est mis en cache 5 s). |

### « Y a-t-il un menu Outils, une visionneuse de journaux ou une console DB ? »

Non.  Les scripts de maintenance se trouvent sur la machine de la
station sous `infra\scripts` (par exemple
`infra\scripts\maintenance\rescan-playability.py`) et sont décrits dans
la documentation opérateur.  Les journaux se trouvent dans
`C:\RASTATIME\logs`.

### « Comment sauvegarder ou restaurer les paramètres ? »

Paramètres → **Backup** sauvegarde la base de données (avec chaque ligne
`cc_pref`) et la configuration ; pour la restauration voir
[Backup](./BACKUP.md).  `config/rastatime.conf` contient des mots de
passe - ne le placez jamais tel quel dans un gestionnaire de versions.

### « Quels paramètres un Program Manager peut-il ouvrir ? »

*Mon profil*, *Show Templates*, *Auto DJ* et les producteurs
sous *Archivage*.  Tout le reste sous
Paramètres appartient aux Admins.  Voir [Utilisateurs et rôles](./USERS_AND_ROLES.md) §1-§2.

---

## 5. Moteur de playout (Liquidsoap)

> **Paramètre niveau service**, pas un paramètre UI.  Le service NSSM
> RASTATIME-PLAYOUT peut porter `RASTATIME_PLAYOUT_ENGINE=liquidsoap`
> dans son environnement ; c'est la seule valeur acceptée.  Opérateur
> uniquement ; non exposé dans l'UI web.

Depuis le 2026-09-10, Liquidsoap est le **seul** moteur de playout.
L'ancien moteur mpv (avec ses streamers FFmpeg pour les sorties
Icecast) et le plan VLC jamais achevé ont été retirés du code après
que Liquidsoap a porté en production chaque type d'élément de grille
(fichiers, webstreams, entrées ligne, enregistrement, sources DJ)
depuis le 2026-05-28.

Ce que Liquidsoap fournit :

- **Enregistrement** capté sur le bus audio interne (post-switch,
  post-crossfade, post-amplify) — bit-identique à ce qu'entendent les
  auditeurs.  Format et débit suivent Paramètres → Machine locale →
  Show Recording (par défaut MP3 320 kbps).
- **Expérience auditeur** : les points de montage Icecast restent
  ouverts à travers les changements de piste/émission — pas de
  reconnexion, pas de remise à zéro des compteurs.
- **Routage des sources DJ** natif via `input.harbor` + `switch(...)`
  de Liquidsoap — les clients DJ Master / Show se connectent
  directement au harbor géré par Liquidsoap (port 8001 par défaut,
  voir [Flux](./STREAMS.md)).

**Si le service refuse de démarrer** avec

```
CRITICAL __main__: RASTATIME_PLAYOUT_ENGINE='mpv' is not supported - Liquidsoap is the only playout engine since 2026-09-10 ...
```

l'environnement du service nomme encore le moteur retiré : définir
`RASTATIME_PLAYOUT_ENGINE=liquidsoap` (ou retirer la variable) dans
l'environnement NSSM de `RASTATIME-PLAYOUT`, puis redémarrer le service.
`RASTATIME_MPV_PATH` / `RASTATIME_MPV_LOG_LEVEL` sont ignorés et
peuvent être supprimés.

**Le démarrage du moteur est visible dans le journal playout :**

```
INFO __main__: Playout engine: Liquidsoap (telnet target 127.0.0.1:1234).
```

---

## Où aller ensuite

* Suivez le lien du tableau du §1 vers le chapitre dédié d'une page
  Paramètres.
* [Utilisateurs et rôles](./USERS_AND_ROLES.md) — qui peut ouvrir quelle
  page.
* [`docs/operator/INSTALL.md`](../../operator/INSTALL.md) — les
  paramètres réglés à l'installation.

## 6. Alertes (depuis le 2026-11-03)

Settings → **Alerts** (Admins).  RASTATIME envoie un message quand
l'antenne devient muette, quand un service ne répond plus ou quand un
avertissement pré-vol apparaît, et une levée d'alerte dès que le
problème a disparu.

| Champ | Signification |
|---|---|
| **Dead air after (seconds)** | Un silence sur le bus d'antenne (sous -50 dB, source de secours silencieuse comprise) de cette durée déclenche *Dead air* ; 2 s d'audio lèvent l'alerte.  5 à 3600, 30 par défaut.  Le seuil est compilé dans le moteur audio et s'applique à son prochain redémarrage planifié. |
| **Reminder every (minutes)** | Tant qu'un problème reste ouvert ; 0 = pas de rappel.  Au plus 20 messages par canal et par heure. |
| **Services** | Playout (surveillé par le service API), API, Apache, Icecast, Analyzer et Worker, contrôlés chaque minute ; deux échecs d'affilée déclenchent une alerte. |
| **Pre-flight warnings** | Chaque type d'avertissement du bandeau déclenche une alerte une fois et la lève quand il disparaît. |
| **Send alerts by e-mail** | Active le canal e-mail (depuis le 2026-11-04 ; avant, un seul interrupteur principal pour les deux canaux).  Les champs du canal apparaissent tant que la case est cochée ; l'enregistrement est refusé sans serveur, expéditeur et destinataire. |
| **E-mail (SMTP)** | Serveur, port, chiffrement (STARTTLS, SSL/TLS, aucun), nom d'utilisateur et mot de passe (authentification ; le mot de passe n'est jamais réaffiché), expéditeur, destinataires séparés par des virgules.  Depuis le 16/12/2026, l'e-mail de réinitialisation du mot de passe de la page de connexion part lui aussi par ce serveur et cet expéditeur - avec ou sans la case ; les destinataires ne sont pas utilisés pour lui. |
| **Send alerts by Telegram** | Active le canal Telegram (depuis le 2026-11-04) ; ses champs apparaissent tant que la case est cochée ; l'enregistrement est refusé sans jeton de bot et identifiant de chat. |
| **Telegram** | Jeton du bot de @BotFather (écriture seule) et identifiants de chat séparés par des virgules ; le bot doit être membre du chat ou du groupe et avoir reçu un message.  Un identifiant de groupe commence par un moins. |
| **Send test e-mail / message** | Après enregistrement : un message de test avec les réglages enregistrés, envoyé par le service playout. |

Les deux canaux désactivés : rien n'est envoyé, l'état reste suivi.  Les
réglages enregistrés avant le 2026-11-04 continuent de fonctionner : un
canal compte comme activé tant que l'ancien interrupteur principal était
activé et que le canal est configuré.  Le service playout et le service
API lisent les interrupteurs par canal après leur prochain redémarrage ;
d'ici là, ils suivent l'ancien interrupteur principal, activé dès qu'un
canal l'est.

Les messages ressemblent à `[Station] ALERT: Dead air` avec l'heure, le
détail et le service émetteur, `STILL OPEN` pour les rappels et `OK`
pour la levée d'alerte.  Les redémarrages planifiés du moteur audio
(nuit, réglages) suspendent les nouvelles alertes pendant trois minutes.


Depuis le 2026-12-03, l'alerte de silence et sa levée indiquent aussi
ce qui était à l'antenne au début du silence : l'émission du calendrier
avec son horaire (`Show on air: Name (10:00-11:00).` ou `No show in
the calendar.`) et un DJ connecté (`Show DJ 'login' connected.`,
`Master DJ 'login' connected.`).  L'émission vient du calendrier ; un
épisode sans contenu est donc nommé lui aussi.

Pas encore couvert : une liaison montante morte (aucun canal ne quitte
le studio), une interface web lente plutôt qu'arrêtée, et Signal,
WhatsApp ou SMS (voir BACKLOG).
