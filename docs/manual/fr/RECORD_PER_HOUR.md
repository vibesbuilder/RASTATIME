# Enregistrement 24/7 (Record-per-Hour)

> **Où vous êtes dans le manuel.** Ceci est la fonction
> **Enregistrement 24/7** à l'échelle de la station,
> configurée dans
> [Paramètres → Machine locale](./LOCAL_MACHINE.md). C'est le
> compagnon permanent de l'[Enregistrement par
> émission](./RECORD_PER_SHOW.md).

L'**Enregistrement 24/7** enregistre en continu tout ce qui
passe à l'antenne — 24 heures sur 24, indépendamment des
émissions — et le découpe en **un fichier par heure d'horloge** -
ou, depuis le 2026-12-17, en tranches de 30, 15 ou 10 minutes
(**Split every**, §3.1).  Il capture les trous que l'enregistrement
par émission manque
(remplissage Auto-DJ, silences entre émissions, contenu non
planifié, urgences), ce qui en fait l'outil adapté aux
**archives de conformité, à la réécoute / rattrapage et à la
sauvegarde d'urgence**.

Comme l'enregistreur par émission, c'est une **prise de
sortie** parallèle sur le bus audio interne de Liquidsoap : il
ne change rien à la planification ou à la lecture — il écoute
l'audio à l'antenne et l'écrit sur le disque.

---

## 1. Enregistrement 24/7 vs. par émission

Les deux enregistreurs sont indépendants et peuvent tourner en
même temps, dans des **dossiers séparés**.

| | Par émission | 24/7 |
|---|---|---|
| **Portée** | Un fichier par émission marquée « enregistrer » | Un fichier par heure d'horloge (ou toutes les 30 / 15 / 10 minutes), toujours actif |
| **Capture** | Seulement pendant une émission enregistrée | Tout, 24/7 (y compris trous, remplissage, urgences) |
| **Configuré** | Par émission (Calendrier) | Une fois (Paramètres → Machine locale) |
| **Nom de fichier** | `<YYYY-MM-DD HH-MM-SS> - <émission>.<ext>` par défaut, réglable (depuis le 2026-12-17) | `<YYYY-MM-DD HH-MM>.<ext>` (début de la tranche ; `HH-00` en heures pleines) |
| **Qualité** | MP3 320 kbps fixe | Format + débit au choix (défaut 192 kbps MP3) |
| **Fichiers de repères** | Non | Oui (`.cues.json` par fichier) |

> **Pourquoi deux enregistreurs ?** Le mode par émission donne
> un fichier propre, titré par émission, pour les émissions qui
> vous importent. Le mode 24/7 donne une archive ininterrompue
> de toute la diffusion pour la conformité et la réécoute.
> Beaucoup de stations utilisent les deux.

---

## 2. Comment ça marche

Un second bloc Liquidsoap `output.file` prend le même bus audio
interne qui alimente les sorties Icecast publiques, et bascule
vers un nouveau fichier à chaque limite de la durée choisie (chaque
heure pleine, ou toutes les 30 / 15 / 10 minutes selon l'horloge) :

```liquidsoap
output.file(
  id="recording_hourly",
  reopen_when=rec247_reopen,   # vrai quand une nouvelle tranche commence
  fallible=true,
  %ffmpeg(format="mp3", %audio(codec="libmp3lame", b="192k")),
  {rec247_path()},             # <dossier>/<YYYY-MM-DD>/<YYYY-MM-DD HH-MM>.mp3
  bus,
)
```

Le bloc n'est rendu dans le script Liquidsoap en cours
d'exécution **que lorsque vous activez la fonction** ; sinon
c'est un commentaire sans effet et le flux en direct reste
intact.

> **Écrit par Liquidsoap.** Comme l'enregistrement par
> émission, le 24/7 est assuré par `output.file` de Liquidsoap
> sur le bus interne (Liquidsoap est le seul moteur de playout
> depuis le 2026-09-10).

---

## 3. Activer l'enregistrement 24/7

**Paramètres → Machine locale → « 24/7 Recording Folder »** (la
section juste au-dessus de « Show Recording Folder ») :

| Champ | Signification |
|---|---|
| **Enable** | Interrupteur principal. Un dossier est requis si activé. |
| **Folder path** | Chemin absolu sur cette machine — créé à l'enregistrement s'il n'existe pas. Dans ou hors de l'arborescence du projet (p. ex. `C:\rastatime\recordings-247` ou `D:\rec247`). Gardez-le **séparé** du Show Recording Folder. |
| **Format** | MP3 / AAC / OGG (Vorbis) / Opus. Défaut **MP3**. |
| **Bitrate** | 96–320 kbps. Défaut **192** (qualité archive, ~moitié du disque de 320). |
| **Split every** | *(depuis le 2026-12-17)* 60 / 30 / 15 / 10 minutes - la fréquence à laquelle un nouveau fichier commence. Défaut **60**. Prend effet sans redémarrage, voir [§3.1](#31-split-every-depuis-le-2026-12-17). |
| **Delete after (days)** | Fenêtre de nettoyage automatique. `0` = conserver indéfiniment. |
| **Copy finished hours to** | *(depuis le 2026-12-06)* Second dossier qui reçoit une copie de chaque heure terminée, voir [§6.5](#65-copier-les-heures-terminées-vers-un-second-dossier-depuis-le-2026-12-06). Vide = désactivé. Aucun redémarrage du playout nécessaire. |
| **Delete the original after the copy** | *(depuis le 2026-12-06)* Désactivé par défaut ; supprime une heure du dossier 24/7 dès que sa copie est vérifiée, voir [§6.5](#65-copier-les-heures-terminées-vers-un-second-dossier-depuis-le-2026-12-06). |

Cliquez **Save**, puis **redémarrez le service de diffusion**
pour appliquer (voir [§5](#5-appliquer-les-modifications)). La
ligne de statut vous le rappelle.

> **Sous le capot.** Save stocke les clés cc_pref
> `local_247_recording_{enabled,folder,format,bitrate,retention_days}`.
> Au démarrage du playout, elles sont lues et rendues dans
> `rastatime.liq` ; le démon de nettoyage et l'écrivain de
> repères les lisent aussi.

### 3.1 Split every *(depuis le 2026-12-17)*

**Split every** fixe la durée d'un fichier de l'enregistrement 24/7 :
**60 minutes** (par défaut, un fichier par heure d'horloge comme
avant), **30**, **15** ou **10 minutes**.  Les fichiers commencent
toujours selon l'horloge - avec 15 minutes à 14:00, 14:15, 14:30 et
14:45 - et portent le nom de leur début : `2026-12-17 14-15.mp3`.
Avec 60 minutes, les noms restent `HH-00` comme avant.

Pourquoi des tranches plus courtes : le
[dossier de copie](#65-copier-les-heures-terminées-vers-un-second-dossier-depuis-le-2026-12-06)
et l'[export de réécoute](#66-export-de-réécoute-vers-rastarewind-depuis-le-2026-12-06)
ne prennent un fichier qu'une fois terminé.  Avec 60 minutes, une
émission qui se termine à 14:07 attend la fin du fichier de 14:00 à
15:00 ; avec 15 minutes, seulement jusqu'à 14:15.  Mesurée sur les
émissions d'un mois, l'attente entre la fin d'une émission et la fin
de son fichier est en moyenne de 26 minutes avec 60, 10 avec 30,
moins de 3 avec 15 et 2 avec 10 minutes (au plus 59 / 29 / 14 / 9),
plus les quelques minutes dont la copie ou l'export ont besoin.

Une modification **n'écourte jamais un fichier** : elle prend effet à
la première heure pleine située au moins dix minutes après le clic
sur **Save** (enregistré à 14:52 : à partir de 16:00 ; à 14:49 : à
partir de 15:00).  D'ici là, la ligne sous le champ indique en orange
quelle durée s'applique jusqu'à quand.  **Aucun redémarrage n'est
nécessaire** - le playout transmet la nouvelle durée à l'enregistreur
lors de sa prochaine actualisation, et l'enregistreur change de
lui-même à cette heure pleine.  Enregistrer à nouveau la durée en
vigueur annule une modification qui n'a pas encore commencé.

Bon à savoir :

- Des tranches plus courtes donnent plus de fichiers : 24 par jour
  avec 60 minutes, 48 avec 30, 96 avec 15 et 144 avec 10 (chacun avec
  son fichier de repères si quelque chose y a commencé ou fini).
  L'espace disque reste le même.
- Le nettoyage (§6) supprime des dossiers de jour entiers et n'est
  pas concerné.
- Avec l'export de réécoute activé, RASTAREWIND reçoit des tranches
  nommées `HH-MM` et doit les enchaîner sans couture ; la page affiche
  un avertissement.  **Convenez d'une durée inférieure à 60 minutes
  avec l'équipe RASTAREWIND avant de changer** (interface révision g,
  voir §6.6).

---

## 4. Où vivent les enregistrements

```
   <dossier>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.<ext>
   <dossier>\<YYYY-MM-DD>\<YYYY-MM-DD HH-MM>.cues.json
```

Exemple (dossier `C:\rastatime\recordings-247`, MP3, **Split every**
60 minutes) :

```
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.mp3
   C:\rastatime\recordings-247\2026-06-05\2026-06-05 14-00.cues.json
```

Avec 15 minutes, l'heure à partir de 14:00 donne quatre fichiers,
`2026-06-05 14-00`, `14-15`, `14-30` et `14-45`.

Les heures sont l'**horloge locale de l'ordinateur du studio**,
pour que le nom de fichier corresponde à ce qui était à
l'antenne ; un nom est le début de son fichier.  Les fichiers
basculent à chaque limite ; la transition est sans couture (aucun
trou audible entre les fichiers).

### 4.1 Fichiers de repères (cue sidecars)

À côté de chaque fichier audio horaire se trouve un **fichier
de repères** JSON qui marque ce qui s'est passé pendant cette
heure, pour qu'un futur lecteur de rattrapage saute directement
à une émission ou une piste :

```json
{
  "version": 1,
  "recording": "2026-06-05 14-00.mp3",
  "hour_start": "2026-06-05T14:00:00",
  "audio_start": "2026-06-05T14:00:00",
  "audio_start_offset": 0.0,
  "marks": [
    {"t": 0.0,   "kind": "show",  "event": "start", "name": "Après-midi"},
    {"t": 0.0,   "kind": "track", "event": "start", "show": "Après-midi",
                 "title": "Song A", "artist": "Artist A"},
    {"t": 183.4, "kind": "track", "event": "end"},
    {"t": 600.0, "kind": "webstream", "event": "start", "show": "Infos"}
  ]
}
```

`t` est le décalage **en secondes depuis le début de l'heure** -
plus exactement depuis le début du fichier : avec **Split every**
inférieur à 60 minutes, `hour_start` est le début de la tranche
(14:15:00, la clé garde son nom) et le fichier de repères porte en
plus `segment_minutes` (15).  `kind` vaut `track` / `show` / `webstream` / `linein` ; `event`
vaut `start` / `end`. Les limites d'émission sont déduites d'un
changement d'émission, donc elles couvrent toute émission ayant
du contenu. Une piste qui chevauche une limite a son `start`
dans le fichier de repères du fichier précédent et son `end` dans
le nouveau.

Depuis le 16/09/2026, le fichier de repères note aussi quand le
fichier audio de l'heure a été créé : `audio_start` (heure locale)
et `audio_start_offset` (secondes après `hour_start`). Une heure
complète a un décalage de 0 ; la première heure partielle après un
redémarrage - chaque jour après le redémarrage de 04:00 - commence
plus tard, et un lecteur se positionne alors à
`t - audio_start_offset` dans ce fichier.

> **L'heure répétée du passage à l'heure d'hiver (depuis le 28/10/2026).**
> Quand les horloges reculent, l'heure murale affiche 02:xx deux fois.
> L'enregistreur écrit le second passage dans `<heure>-00.2.<ext>`, et le
> fichier de repères fait de même : la seconde heure réelle reçoit
> `<heure>-00.2.cues.json`.  Chaque fichier porte `hour_start_utc` et
> `utc_offset`, ses `parts` ne listent que les fichiers audio de sa propre
> heure, et `t` compte depuis le début de cette heure.  Un redémarrage
> dans une heure normale ajoute toujours une seconde partie audio au même
> fichier.

---

## 5. Appliquer les modifications

> **Depuis le 16/09/2026, aucun redémarrage manuel n'est nécessaire.**
> La diffusion remarque une modification enregistrée à son prochain
> rafraîchissement de la grille (sous deux minutes), régénère le script
> et redémarre Liquidsoap au prochain moment calme - ou, avec un
> programme 24/7, entre deux pistes fichier. Les auditeurs restent
> connectés via les montages de secours ; la première heure après le
> redémarrage est un fichier partiel (voir `audio_start` au §4.1) ; un
> redémarrage en cours d'heure continue dans un second fichier de cette
> heure (`… HH-00.2.mp3`, le fichier de repères liste les parties), seules
> les quelques secondes du redémarrage manquent. Les
> étapes ci-dessous restent la voie manuelle.

Les réglages 24/7 sont lus au démarrage du playout et intégrés
au script Liquidsoap. Après avoir enregistré une modification
(Enable, dossier, format, débit), **redémarrez le service de
diffusion** pour qu'il re-génère le script :

- Redémarrez le service Windows **RASTATIME-PLAYOUT** (il
  re-génère `rastatime.liq` et redémarre
  **RASTATIME-LIQUIDSOAP**).
- Choisissez un moment à faible audience — le redémarrage cause
  une brève (~5 s) reconnexion du flux.

L'exception est la valeur **Delete after (days)** : le démon de
nettoyage la relit à chaque cycle, une modification de la seule
rétention prend donc effet dans l'heure sans redémarrage.
**Split every** ne demande pas non plus de redémarrage (§3.1).

> **Retour arrière.** Décochez Enable, enregistrez, et
> redémarrez — le bloc enregistreur n'est plus rendu et le flux
> se comporte exactement comme avant. Les fichiers déjà
> enregistrés restent sur le disque.

---

## 6. Nettoyage automatique (rétention)

Quand **Delete after (days)** est supérieur à 0, un démon dans
le service de diffusion purge des dossiers journaliers entiers
dès qu'ils atteignent cet âge. Il tourne environ une fois par
heure.

Il ne touche jamais que les dossiers journaliers nommés
`YYYY-MM-DD` **à l'intérieur du dossier 24/7** — votre Show
Recording Folder et tous les autres fichiers ne sont jamais
affectés. `0` désactive le nettoyage (conserver indéfiniment).

---

## 6.5 Copier les heures terminées vers un second dossier *(depuis le 2026-12-06)*

**Copy finished hours to** désigne un second dossier - en général
sur un lecteur réseau.  Environ deux minutes après la fin d'une
heure - ou d'une tranche plus courte, voir **Split every** (§3.1) -,
son fichier audio (plus une seconde partie `… .2.<ext>` si
l'enregistreur en a commencé une) et son fichier de repères s'y
trouvent :

- dans le même dossier journalier que dans le dossier 24/7
  (`<dossier>\<YYYY-MM-DD>\…`), noms de fichier inchangés ; le
  fichier de repères arrive après son audio ;
- chaque fichier **une fois** : un fichier que quelqu'un a déplacé
  n'est pas remis ;
- seulement les heures terminées après la définition (ou la
  modification) du dossier, et aucune de plus de 14 jours ;
- rien n'est jamais supprimé ni écrasé à destination -
  **Delete after (days)** ne s'applique qu'au dossier 24/7 ; un
  autre fichier du même nom reste, la copie reçoit ` (2)` ;
- la copie arrive d'abord sous un nom provisoire (`.part`), est
  relue et comparée à l'original par somme de contrôle (SHA-256),
  et ne reçoit son vrai nom qu'ensuite.

Saisissez le dossier comme **chemin réseau**
(`\\serveur\partage\dossier`) ; la page refuse une lettre de lecteur
connecté et un dossier situé dans le dossier 24/7.  La copie est
faite par la même tâche Windows **RASTATIME-RecordingCopy** que pour
les enregistrements d'émission - voir
[Enregistrement par émission, section 4](./RECORD_PER_SHOW.md#depuis-le-dossier-de-copie-depuis-le-2026-11-14)
pour l'enregistrement unique de la tâche.  La ligne sous le champ
montre le dernier rapport de la tâche ; les lignes de la copie 24/7
dans `logs\recording-copy.log` commencent par `24/7:`.

**Delete the original after the copy** (désactivé par défaut)
supprime une heure (audio et fichier de repères) du dossier 24/7 dès
que

- sa copie a été relue et trouvée identique lors de sa création,
- le fichier n'a pas changé depuis (même taille et même horodatage),
- l'heure s'est terminée il y a au moins dix minutes, et
- tant que l'[export de réécoute](#66-export-de-réécoute-vers-rastarewind-depuis-le-2026-12-06)
  est activé : RASTAREWIND a reçu l'heure, ou celle-ci est sortie de
  la fenêtre d'export.

Un fichier copié avant le 2026-12-06 ne porte pas de somme de
contrôle et n'est jamais supprimé.  La ligne sous le dossier de copie
compte aussi les originaux supprimés.

> **Les enregistrements ne font pas partie de la
> [sauvegarde](./BACKUP.md).**  Avec la suppression activée, la
> copie est le seul fichier restant - faites pointer le dossier de
> copie vers un lecteur lui-même sauvegardé ou redondant.

---

## 6.6 Export de réécoute vers RASTAREWIND *(depuis le 2026-12-06)*

RASTAREWIND est un lecteur de réécoute (« écouter à nouveau ») sur
son propre serveur.  Paramètres → Machine locale → **Catch-up Export
(RASTAREWIND)** lui envoie par SFTP chaque heure terminée de
l'enregistrement 24/7 - chaque tranche terminée si **Split every**
(§3.1) est inférieur à 60 minutes.  L'envoi commence environ deux
minutes après la fin du fichier ; avec le transfert, il est en général
complet sur le serveur environ cinq minutes après sa fin.  Ce qui
part :

- le ou les fichiers audio de l'heure ou de la tranche, inchangés ;
- un fichier méta par fichier audio (`<nom>.meta.json` : taille,
  somme de contrôle SHA-256, heure de début et de fin ; *depuis le
  2026-12-17* aussi le début et la durée de sa tranche,
  `segment_start` et `segment_minutes`) ;
- le fichier de repères, réduit : sans adresses de flux, sans noms
  d'entrée ligne ;
- un extrait de données `rastatime-export.json` avec le nom de la
  station, les émissions (*depuis le 2026-12-23* avec leur type
  d'émission), les épisodes et le journal de diffusion de la fenêtre -
  champs publics uniquement, ni personnes, ni identifiants de
  connexion, ni chemins du serveur ;
- avec les cases sous **Images** *(depuis le 2026-12-10)* : les images
  des émissions, le logo de la station et les pochettes des titres
  diffusés (voir « Images » ci-dessous).

Chaque fichier arrive d'abord en `.part` et ne reçoit son vrai nom
qu'une fois complet.  RASTATIME ne supprime jamais rien sur le
serveur ; RASTAREWIND retire lui-même les anciennes heures.
L'interface exacte est décrite dans
[`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md).

### Mise en place

1. Demandez à l'opérateur de RASTAREWIND le serveur SFTP et le port,
   le nom d'utilisateur, le dossier de réception et l'empreinte SHA256
   de la clé d'hôte du serveur.
2. Cliquez **Create key pair**.  La page affiche la clé publique (une
   ligne `ssh-ed25519 AAAA… rastatime-export`) et son empreinte.
   Envoyez cette ligne à l'opérateur de RASTAREWIND.  La clé privée
   reste sur cette machine (`config\rewind\`, lisible uniquement par
   SYSTEM et les Administrateurs) et n'est affichée nulle part.
3. Saisissez les données du serveur et l'empreinte, choisissez la
   valeur **Window (days)**, cochez **Enable** et cliquez **Save**.

La ligne sous **Enable** indique la dernière exécution, la dernière
heure livrée, les heures encore en attente et le moment du dernier
envoi de l'extrait de données - ou l'erreur de la dernière exécution.

| Champ | Signification |
|---|---|
| **SFTP server** / **Port** | nom d'hôte ou adresse IP et port SSH (en général 22) |
| **User name** | le compte SFTP ; il se connecte avec la paire de clés, il n'y a pas de mot de passe |
| **Inbox folder** | dossier sur le serveur, avec `/` ; vide si le compte arrive directement dans le dossier de réception.  Il doit exister ; les dossiers journaliers qu'il contient sont créés |
| **Host key fingerprint** | `SHA256:` suivi de 43 caractères.  RASTATIME ne se connecte qu'à un serveur ayant exactement cette clé ; une clé différente arrête l'export et la ligne de statut liste ce que le serveur a proposé |
| **Window (days)** | aujourd'hui plus ce nombre de jours complets précédents ; 1-60, défaut 7 (un dimanche, tout le dimanche de la semaine précédente est encore là).  Les heures plus anciennes ne sont pas envoyées |
| **Days ahead** | « Jours à venir », 0-60, défaut 0 = désactivé : l'extrait de données contient aussi les épisodes prévus pour le reste de la journée et ce nombre de jours complets suivants - voir « Les jours à venir » ci-dessous |
| **Upload limit (kbit/s)** | 0 = aucune limite ; par exemple 4000 sur une liaison montante de 10 Mbit/s laisse de la place pour le flux |
| **Key pair** | **Create key pair** / **Replace key pair**.  Le remplacement bloque l'export jusqu'à ce que la nouvelle clé publique soit saisie sur le serveur |
| **Pictures** | **Send show pictures and the station logo** / **Send track covers**, décochées par défaut - voir « Images » ci-dessous |
| **Statistics** | **Fetch the listening figures (Analytics → Listen Again)**, décochée par défaut - voir « Chiffres d'écoute » ci-dessous |

### Images *(depuis le 2026-12-10)*

Le lecteur de RASTAREWIND peut afficher l'image de chaque émission et,
dans une étape ultérieure, la pochette de chaque titre diffusé.  Deux
cases sous **Images** (**Pictures**) décident de ce qui est envoyé ;
elles restent décochées jusqu'à ce que vous les cochiez :

- **Envoyer les images des émissions et le logo de la station** -
  l'image définie pour une émission dans le calendrier, et le logo de
  Paramètres → Général ;
- **Envoyer les pochettes des titres** - la pochette de 512 pixels de
  chaque fichier de la médiathèque diffusé dans la fenêtre.  Les
  pochettes sont l'œuvre d'autres personnes : leur affichage sur le
  web est une question de droits et relève de la décision de la
  station.

Ne cochez une case que lorsque l'opérateur de RASTAREWIND a confirmé
que la réception accepte les images.  Ensuite :

- les images arrivent dans un dossier `images/` sur le serveur, juste
  avant l'extrait de données, chacune nommée d'après sa somme de
  contrôle - le nom ne révèle rien du studio ;
- seuls les fichiers JPEG, PNG et WebP jusqu'à 2 Mo sont envoyés ; les
  autres formats, les fichiers plus grands et les fichiers manquants
  sont laissés de côté, et l'émission ou le titre n'a alors pas
  d'image ;
- une image est envoyée une fois ; elle l'est de nouveau si elle a
  changé, si elle revient après une pause, pour une nouvelle cible ou
  si vous décochez puis recochez sa case ;
- la première livraison d'une fenêtre de 7 jours avec pochettes fait
  environ 150 Mo, ensuite quelques Mo par jour (images des émissions et
  logo : quelques Mo) ; l'**Upload limit** s'applique aussi aux images ;
- un problème d'images ne retient jamais une heure ni l'extrait de
  données : la ligne sous **Activer** affiche alors en orange « Images
  non envoyées : … », et les images suivent avec le prochain extrait.
  Sinon elle indique combien d'images le dernier extrait nomme.

### Chiffres d'écoute *(depuis le 2026-12-10)*

RASTAREWIND compte les lectures de son lecteur et dépose les totaux
dans un fichier `outbox/stats.json` sur son serveur - des chiffres par
jour et par épisode avec les numéros que RASTATIME a donnés à ses
émissions et épisodes ; ni adresses, ni appareils.  Si **Statistics**
est coché, l'export récupère ce fichier à la fin de la session qui
envoie l'extrait de données, au plus toutes les 15 minutes - en pratique
une fois par heure -, et **Analytics → Listen Again** (réécoute) affiche
les chiffres (voir [Analytics](./ANALYTICS.md) § 8).

- Il faut l'export activé et la migration de base de données 0094 ;
  tant que la migration manque, la ligne sous **Activer** l'indique.
- Un fichier absent n'est pas une erreur : RASTAREWIND ne l'écrit que
  pendant qu'il compte.  La ligne sous **Activer** affiche alors en
  orange « Chiffres d'écoute : no outbox/stats.json on the server » ;
  les heures sont livrées comme d'habitude.
- Un fichier que RASTATIME ne comprend pas (autre format ou autre
  version, chiffres hors de ses jours) n'est pas repris ; les chiffres
  récupérés auparavant restent.
- Le fichier couvre les 30 derniers jours.  Chaque récupération
  remplace ces jours ; les jours plus anciens restent dans RASTATIME,
  l'historique dépasse donc 30 jours.
- Sinon la ligne indique quand les chiffres ont été récupérés pour la
  dernière fois.

### Les jours à venir *(depuis le 2026-12-22)*

Si **Jours à venir** (**Days ahead**) est supérieur à 0, l'extrait de
données indique aussi à RASTAREWIND les épisodes prévus : émission,
début, fin et texte de l'épisode, pour le reste de la journée et ce
nombre de jours complets suivants.  Le lecteur peut alors dire quand une
émission repasse à l'antenne.  Rien d'autre n'est envoyé - ni audio, ni
nom de personne.

- 30 est une valeur raisonnable.  RASTAREWIND affiche les dates dès que
  son récepteur les prend en charge ; un récepteur plus ancien ignore la
  liste, vous pouvez donc l'activer à tout moment.
- Un changement dans le calendrier - un épisode déplacé, annulé ou
  ajouté - arrive avec l'extrait suivant : après le prochain morceau
  d'enregistrement, au plus tard une heure après.
- RASTATIME crée lui-même les dates des émissions répétées aussi loin,
  quelques minutes après l'enregistrement du réglage.  Vous n'avez pas à
  parcourir le calendrier.
- Les émissions qui n'ont que des dates à venir figurent aussi dans
  l'extrait, avec leur image si **Envoyer les images des émissions et le
  logo de la station** est coché.
- La ligne sous **Activer** indique combien d'épisodes prévus le dernier
  extrait contenait, et jusqu'à quand.  Avec 0, la liste disparaît dès
  l'extrait suivant.

### Types d'émission *(depuis le 2026-12-23)*

L'extrait de données indique le type de chaque émission (Settings →
[Types d'émission](./SETTINGS.md)), avec son code et son libellé.  Dans
RASTAREWIND, une station peut nommer des types dont les émissions ne
doivent pas figurer dans la liste des émissions du lecteur - les
rediffusions, par exemple.  Leurs épisodes restent parmi les jours et
peuvent être écoutés.

- Il n'y a rien à activer.  Un récepteur plus ancien ignore les types.
- Un changement - un autre type pour une émission, un autre libellé -
  arrive avec l'extrait suivant, au plus tard une heure après.
- RASTAREWIND reconnaît un type à son code ou à son libellé.  Le code
  reste le même quand vous changez le libellé.  Si vous changez le code
  d'un type nommé dans RASTAREWIND, changez-le aussi là-bas.
- Une émission sans type est envoyée sans type et reste dans la liste.

### Bon à savoir

- L'export tourne dans le service **RASTATIME-WORKER**, chaque
  minute, dans son propre thread (les envois vers cba.media ne sont
  pas retardés).  Ses lignes dans `logs\worker-stdout.log` portent
  `rastatime_worker.rewind`.
- Le premier démarrage, et chaque agrandissement de la fenêtre,
  envoie ce que le dossier 24/7 contient encore de la fenêtre, les
  heures les plus anciennes d'abord - à 128 kbps environ 1,4 Go par
  jour.  Définissez une **Upload limit** si la liaison montante est
  faible.
- **Delete after (days)** de l'enregistrement 24/7 doit valoir au
  moins la fenêtre plus un (ou 0 = conserver), sinon les heures
  manquées pendant une panne disparaissent avant d'avoir pu être
  envoyées ; la page affiche un avertissement.
- Avec **Delete the original after the copy** (section 6.5) activé,
  une heure reste dans le dossier 24/7 jusqu'à ce que RASTAREWIND
  l'ait reçue, ou jusqu'à ce qu'elle soit sortie de la fenêtre.
- Chaque heure n'est livrée qu'une fois ; les livraisons sont
  consignées dans la base de données.  Un changement de serveur, de
  port, de nom d'utilisateur ou de dossier de réception compte comme
  une nouvelle cible : toute la fenêtre est renvoyée.
- **Split every** inférieur à 60 minutes change ce que reçoit
  RASTAREWIND : des tranches nommées `<YYYY-MM-DD HH-MM>` au lieu
  d'heures (interface révision g).  Convenez-en d'abord avec l'équipe
  RASTAREWIND ; la modification elle-même prend effet à une heure
  pleine, aucune tranche n'est écourtée.
- Une heure pendant laquelle rien n'a commencé ni fini (une émission
  ou un flux qui la traverse) n'a pas de fichier de repères - c'est
  normal ; l'extrait de données la couvre quand même.  *Depuis le
  2026-12-11*, l'extrait de données indique en outre jusqu'à quand
  chaque heure se trouve complète sur le serveur (`delivered_until`) ;
  RASTAREWIND met donc une telle heure en ligne quelques minutes après
  sa fin, au lieu d'attendre l'heure suivante.

---

## 7. L'exclusion antivirus est OBLIGATOIRE

> ⚠️ Même mise en garde que pour [Enregistrement par émission §3.5](./RECORD_PER_SHOW.md)
> — et elle compte encore plus ici, car l'enregistreur 24/7
> écrit **en continu**.

Les antivirus en temps réel (Bitdefender, Windows Defender, …)
analysent chaque écriture dans le fichier en croissance et
peuvent verrouiller l'encodeur assez longtemps pour perdre de
l'audio. **Ajoutez le dossier 24/7 à la liste d'exclusions de
votre antivirus** avant d'activer l'enregistreur.

Si un fichier horaire ressort trop court alors que tout le
reste va bien, les causes habituelles sont l'analyse antivirus
ou une machine surchargée (le « rattrapage de latence » de
Liquidsoap sous forte charge CPU/disque peut perdre de l'audio
d'enregistrement). Le premier fichier après activation est
toujours une heure partielle — c'est attendu.

---

## 8. Planifier l'espace disque

L'enregistrement 24/7 ne s'arrête jamais ; dimensionnez le
disque pour la journée entière × la fenêtre de rétention :

| Débit | 1 heure | 1 jour | 1 semaine |
|---|---|---|---|
| 128 kbps | ~58 Mo | ~1,4 Go | ~9,5 Go |
| 192 kbps *(défaut)* | ~86 Mo | ~2,1 Go | ~14 Go |
| 320 kbps | ~145 Mo | ~3,4 Go | ~24 Go |

Avec **Delete after (days)** défini, l'empreinte est bornée :
environ `taille d'un jour × jours de rétention`. Les fichiers
de repères sont minuscules (quelques Ko par heure).

---

## 9. Foire aux questions

### « Pourquoi le premier fichier est-il plus court qu'une heure ? »

L'enregistreur démarre quand vous activez + redémarrez, en
général en milieu d'heure — le premier fichier ne couvre donc
que le reste de cette heure (ou de cette tranche). Chaque fichier
suivant est une heure d'horloge complète (ou une tranche complète
de la durée réglée sous **Split every**).

### « Après un redémarrage, un fichier dépasse sa fin de quelques secondes »

Après avoir ouvert un fichier, l'enregistreur n'en commence pas
d'autre pendant cinq secondes.  Si le playout redémarre Liquidsoap
moins de cinq secondes avant une limite, le fichier d'avant la limite
continue donc ces quelques secondes, et le fichier suivant commence
d'autant plus tard (son fichier de repères indique de combien :
`audio_start_offset`).  Aucun son n'est perdu et les noms restent
justes.  Jusqu'au 2026-12-17, cette pause était de deux minutes ; un
fichier d'avant peut donc dépasser sa fin de deux minutes au plus.

### « Une heure est ressortie de quelques minutes trop courte — un bug ? »

Presque toujours une charge externe, pas l'enregistreur : une
analyse antivirus (voir [§7](#7-lexclusion-antivirus-est-obligatoire))
ou une machine surchargée faisant perdre de l'audio à
Liquidsoap pendant le rattrapage de latence. Un écart de 1–3
secondes est l'alignement normal des trames MP3.

### « Puis-je enregistrer en 24/7 et par émission en même temps ? »

Oui. Ce sont des prises `output.file` indépendantes sur le même
bus, écrivant dans des dossiers séparés. Les deux tournent
ensemble sans coordination supplémentaire.

### « Capture-t-il DJ en direct / webstream / entrée ligne ? »

Oui — il prend le bus à l'antenne, donc ce que les auditeurs
entendent est enregistré, quelle que soit la source. (Les
repères pour une prise de contrôle DJ-harbor en direct sont une
limite v1 connue — l'audio est quand même enregistré, le
segment en direct peut juste ne pas avoir son propre repère.)

### « Puis-je changer le format / débit plus tard ? »

Oui — changez-le dans les Paramètres et redémarrez le service
de diffusion. Les fichiers existants gardent leur format
d'origine ; les nouvelles heures utilisent le nouveau réglage.
**Split every** fonctionne sans redémarrage et à partir d'une heure
pleine (§3.1).

---

## Pour aller plus loin

* [Enregistrement par émission](./RECORD_PER_SHOW.md) —
  l'enregistreur compagnon par émission.
* [Paramètres → Machine locale](./LOCAL_MACHINE.md) — où vous
  configurez les deux enregistreurs.
* [Streams](./STREAMS.md) — la sortie à l'antenne que les deux
  enregistreurs prennent.
* [`docs/operator/BACKUP.md`](../../operator/BACKUP.md) —
  politique de rétention / copie hors-machine.
* [`docs/integration/RASTAREWIND_EXPORT.md`](../../integration/RASTAREWIND_EXPORT.md) —
  l'interface de l'export de réécoute (section 6.6).
