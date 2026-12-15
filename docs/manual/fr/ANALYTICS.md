# Analytics

> **Où vous êtes dans le manuel.** Ceci est un chapitre de
> **Sortie et infrastructure**, un compagnon de
> [Streams](./STREAMS.md). Streams couvre la *configuration* de
> vos sorties et leur surveillance en direct ; ce chapitre couvre
> le **rétroviseur** — ce qui est réellement passé à l'antenne, et
> combien de personnes écoutaient pendant ce temps.

Le menu **Analytics** de la barre de navigation regroupe neuf
pages :

| Page | Question à laquelle elle répond |
|---|---|
| **Playout History** | Qu'est-ce que la station a réellement diffusé, minute par minute ? |
| **History Templates** | Quelles colonnes le journal de diffusion doit-il enregistrer et exporter ? |
| **Listener Stats** | Combien d'auditeurs étaient connectés à chaque flux, au fil du temps ? |
| **Statistiques d'auditeurs par émission** | Quelle audience chaque *émission* a-t-elle réalisée ? |
| **Music by Country** (musique par pays) | D'où vient la musique diffusée (quota musical) ? Une année à la fois, CSV. Voir § 7 (depuis le 2026-11-08). |
| **Programme Minutes** (minutes de programme) | Combien de minutes de productions propres sont passées à l'antenne dans une année ? Une année à la fois, CSV. Voir § 5 (depuis le 2026-11-03 ; jusqu'au 2026-11-04, partie du « Yearly Report », le rapport annuel). |
| **People Involved** (participants) | Combien de personnes ont fait les productions propres de la station dans une année ? Voir § 6 et [Archivage](./ARCHIVING.md) § 6 (depuis le 2026-11-03, entrée de menu propre depuis le 2026-11-04). |
| **Archive Status** (état de l'archivage) | Chaque épisode est-il arrivé sur cba.media ? Envois en cours et en attente, ce que l'archivage automatique a devant lui, problèmes, historique, CSV. Voir [Archivage](./ARCHIVING.md) § 7 (depuis le 2026-11-04). |
| **Listen Again** (réécoute) | Combien de fois les épisodes ont-ils été lus dans le lecteur de réécoute RASTAREWIND ? Apparaît dès que son interrupteur est activé. Voir § 8 (depuis le 2026-12-10). |

Les deux premières existent pour la **traçabilité** — déclarations
de droits d'auteur, journaux réglementaires, appels du type « quel
était ce titre à 14 h 32 ? ». Les deux dernières existent pour les
**décisions de programmation** — quels créneaux et quelles
émissions attirent réellement un public.

---

## 1. Playout History

**Analytics → Playout History** montre tout ce que le moteur de
diffusion a réellement envoyé à l'antenne, quelle que soit la façon
dont c'est arrivé dans la grille (émission du calendrier, Auto DJ,
override manuel, DJ en direct).

En haut, un **sélecteur de plage date/heure** avec **Filtre de l'historique** restreint chaque vue à une fenêtre — par défaut, le jour
courant.

Trois onglets en dessous (les DJ ne voient que le troisième, avec les
émissions qu'ils animent ; ils y ajoutent, modifient et suppriment des
entrées - les Program Managers et les Admins modifient toutes les
entrées) :

* **Fichier de Log** — le journal brut de diffusion, une ligne par
  élément joué, avec ses heures de début / fin et les colonnes de
  métadonnées définies par votre modèle actif (voir §2). C'est la
  vue que vous exportez pour les sociétés de gestion des droits.
* **Résumé du fichier** — la même fenêtre agrégée **par piste** :
  combien de fois chaque fichier est passé sur la période. Triable
  par n'importe quelle colonne.
* **Résumé de l'émission** — la même fenêtre groupée **par
  épisode**. Dépliez une émission pour voir ce qui y est passé.

> **Astuce opérateur.** Le Log Sheet enregistre ce que le *moteur*
> a joué. Un DJ en direct qui parle sur le flux ne laisse aucune
> ligne ici — seule la lecture de fichiers et de webstreams est
> journalisée.

> **Comment ça marche sous le capot.** Le service playout écrit
> une ligne par élément diffusé dans `cc_playout_history` (plus
> `cc_playout_history_metadata`) au moment où l'élément démarre.
> Les trois onglets sont des vues DataTables sur
> `/playouthistory/{playout-history-feed,file-history-feed,show-history-feed}`,
> toutes filtrées côté serveur selon la plage choisie.

> **Un titre supprimé garde son historique (depuis le 2026-10-08).**
> Chaque ligne de fichier porte le titre, le créateur, la durée, le
> compositeur et le copyright du moment de la diffusion. Supprimer le
> titre de la bibliothèque vide seulement la référence au fichier ; la
> ligne reste et s'affiche à partir de ces valeurs - comme les lignes
> de webstream et de line-in. L'onglet *File Summary* compte les titres
> qui existent encore. Avant, LibreTime supprimait les lignes avec le
> titre.

---

## 2. History Templates

**Analytics → History Templates** contrôle **quelles colonnes de
métadonnées** le Log Sheet et le File Summary enregistrent et
affichent. Il existe deux types de modèles — **Log Sheet
Template** et **File Summary Template** — et exactement un de
chaque est le modèle par défaut actif.

Ajoutez des champs par nom et type (chaîne / entier / date …),
ordonnez-les, puis **Définir le modèle par défaut**. Les nouvelles lignes
d'historique enregistrent les champs du modèle actif *au moment de
la diffusion* ; changer de modèle ne réécrit pas les anciennes
lignes.

> **Astuce opérateur.** Configurez votre modèle **une fois,
> avant** d'avoir besoin de votre premier rapport de droits, puis
> n'y touchez plus. Les champs d'origine (artiste, titre,
> date/heure de diffusion) satisfont la plupart des obligations
> déclaratives.

---

## 3. Listener Stats

**Analytics → Listener Stats** trace le nombre d'**auditeurs
connectés simultanément par point de montage** sur la plage
choisie, une ligne colorée par montage (p. ex. `rastatime`,
`rastatime-aac`). Utilisez le même sélecteur de date/heure que
dans Playout History ; les cases de la légende activent ou
masquent chaque montage.

Les chiffres proviennent de votre serveur de streaming : ils
comptent donc les auditeurs *directs* du flux. Les auditeurs
derrière un relais, un CDN ou un agrégateur apparaissent comme
**une seule** connexion.

> **Comment ça marche sous le capot.** Le service playout
> interroge toutes les **120 secondes** le `/admin/stats.xml` de
> chaque serveur Icecast configuré, avec les identifiants admin de
> la configuration du flux, et stocke un point de données par
> montage dans `cc_listener_count`. Seuls les flux dont le **Admin
> Password** est renseigné dans **Settings → Streams** sont
> interrogés ; les flux sans mot de passe sont ignorés avec un
> avertissement dans `logs/playout.log`.
> *(Rétabli sous Windows dans RASTATIME 2026-08-30 — sur les
> versions antérieures, ce graphique restait vide car aucun
> collecteur ne tournait.)*

**Statut de collecte de données de flux** (l'encadré à droite, depuis le
26/10/2026) : une ligne par flux actif avec son point de montage.
**OK** signifie que la dernière requête a réussi.  Sinon, la ligne
indique la cause et depuis quand : Icecast refuse l'utilisateur/mot de
passe admin (vérifiez-les dans **Settings → Streams**), est
injoignable, ne répond pas à temps, envoie une page de statistiques
illisible ou répond par une autre erreur.  À la première requête
réussie après le problème, la ligne revient d'elle-même à OK - avant
le 26/10/2026, une erreur restait affichée pour de bon et disait
toujours « vérifier utilisateur/mot de passe admin ».  Un flux sans
Admin Password indique qu'aucune statistique n'est collectée pour lui.

**Graphique vide ?** Par ordre de probabilité :

1. Le service **RASTATIME-PLAYOUT** ne tourne pas (c'est lui qui
   héberge le collecteur).
2. Le **Mot de Passe Admin** du flux dans **Settings → Streams** est
   vide ou incorrect — cherchez dans `logs/playout.log` un
   avertissement de saut ou un HTTP 401.
3. Vous regardez une plage antérieure au début de la collecte —
   les données ne s'accumulent qu'à partir du premier passage du
   collecteur.

### Points de montage externes et relais (depuis le 2026-12-02)

De nombreuses stations confient leur flux à un fournisseur qui le relaie
aux auditeurs.  Le serveur du fournisseur récupère le flux une fois (une
connexion ici) et les auditeurs se connectent *là-bas* ; ils
n'apparaissaient donc pas dans ce graphique.  Le cadre **External Mount
Points** (points de montage externes) sous le graphique
(administrateurs seulement) ajoute de tels points de montage :

- Une ligne par point de montage : **Type** (AzuraCast, Icecast ou
  Shoutcast), la **Listen address** (adresse d'écoute) telle que les
  auditeurs l'utilisent, et **Active**.  Une adresse AzuraCast ressemble
  à `https://radio.example.org/listen/station/mount` ; RASTATIME lit
  l'API now-playing publique de la station, une requête pour tous ses
  points de montage.  Icecast est lu depuis `status-json.xsl`,
  Shoutcast depuis `statistics?json=1`.  Aucun mot de passe n'est
  nécessaire ni enregistré.
- Toutes les deux minutes, avec les flux propres à la station, chaque
  point de montage actif devient une ligne à part dans le graphique,
  nommée d'après le serveur et le point de montage (p. ex.
  `radio.example.org/live`).  Avec plus d'un point de montage, le
  graphique montre aussi une ligne **Total**, la somme de tous les points
  de montage.
- **Not counted on the local mount points (user agent contains)** (non
  comptés sur les points de montage locaux) : les connexions de relais du
  fournisseur sur les points de montage propres à la station
  compteraient sinon deux fois - ici et comme auditeurs du fournisseur.
  Les connexions dont l'agent utilisateur contient l'un de ces textes
  sont laissées de côté (un par ligne, majuscules et minuscules
  indifférentes ; suggéré : `Liquidsoap`).  Les appareils de
  surveillance qui gardent une connexion ouverte peuvent être écartés de
  la même façon.  `logs/playout-stdout.log` indique à chaque changement
  ce qui est laissé de côté (`listener stats: /mount - 2 connection(s)
  not counted (...)`).
- Le cadre d'état reçoit une ligne par point de montage externe actif :
  **OK**, ou depuis quand le serveur est injoignable, ne répond pas à
  temps, n'envoie pas de statistiques lisibles ou ne répertorie plus le
  point de montage.
- Show Listener Stats compte aussi les points de montage externes.  Les
  chiffres d'avant le 2026-12-02 contiennent les relais et non les
  auditeurs du fournisseur ; ne comparez donc qu'à partir de cette date.

**Save** (enregistrer) s'applique dès la prochaine requête, dans les
deux minutes.

---

## 4. Show Listener Stats

**Analytics → Show Listener Stats** replie les mêmes données
d'audience **par épisode** : pour chaque émission de
la plage choisie, vous obtenez le nombre **moyen** et le nombre
**maximum** d'auditeurs simultanés pendant son passage à
l'antenne.

C'est la page des décisions de programmation — comparez les
chiffres d'une émission sur plusieurs semaines, ou deux émissions
sur le même créneau.

> **Les chiffres d'émission exigent des données d'émission.** Une
> émission diffusée avant le début de la collecte (ou pendant un
> arrêt du playout) affiche des zéros — l'agrégation ne peut
> replier que les points de données existant dans
> `cc_listener_count` pour la fenêtre horaire de l'émission.

## 5. Minutes de programme (depuis le 2026-11-03)

Les chiffres de la déclaration annuelle aux autorités se trouvent sur
deux pages, chacune avec un sélecteur d'année (heure de la station ;
l'année en cours jusqu'à aujourd'hui) : **Analytics → Programme
Minutes** (cette section) et **Analytics → People Involved** (§ 6).
Jusqu'au 2026-11-04, les deux formaient une seule page, le « Yearly
Report » (rapport annuel).

Cochez **Own production** (production propre) dans une émission (Edit
Show → What ; l'icône d'aide à côté l'explique en bref ; unique ou
récurrente, les modèles et l'Import/Export la portent comme
`own_production`).  La page compte
les épisodes des émissions cochées diffusés dans l'année - terminés, non
supprimés, sans ancienne rediffusion - avec leur durée **planifiée**,
arrondie en minutes par émission et par mois.  Les émissions dont le
**type d'émission** est marqué *Compte comme rediffusion* (Paramètres →
[Types d'émission](./SETTINGS.md), depuis le 2026-11-16 ;
avant, celles configurées comme [Rediffusion d'une autre
émission](./CALENDAR.md)) ont leur propre colonne (premières diffusions /
rediffusions), car la plupart des autorités les déclarent séparément.  Les émissions sans la case
apparaissent grisées avec leurs minutes sous « autres émissions (non
comptées) », pour voir ce qui manque.  Un tableau par mois et
**Download CSV (minutes)** (par émission avec genre et catégorie,
totaux, par mois) complètent la section.

**Par type d'émission, genre et catégorie** (depuis le 2026-11-10 ; type
d'émission depuis le 2026-11-16, par défaut ; *Group by* propose aussi
**Show type**) : sous les mois, les
mêmes minutes regroupées par **Genre**, **Catégorie** ou **Genre et
catégorie** des émissions (au choix sous *Grouper par*), avec les
colonnes épisodes des productions propres, minutes des productions
propres en première diffusion et en rediffusion, minutes des autres
émissions et total.  Les valeurs sont regroupées sans tenir compte des
majuscules / minuscules ni des espaces autour et affichées dans leur
orthographe la plus fréquente ; les émissions sans valeur forment la
ligne *Sans genre* / *Sans catégorie*.  **Télécharger le CSV** exporte
le regroupement choisi.  Les minutes sont arrondies par groupe, une
somme peut donc différer d'une minute ou deux des totaux par émission.
La catégorie se définit dans l'émission (Edit Show → What, texte libre
avec suggestions ; migration de base de données 0082).

**Par nom d'animateur** (depuis le 2026-11-24) : *Grouper par* → **Nom de
l'animateur** (*Host name*) affiche les mêmes minutes par personne saisie
sous Edit Show → What → *Host names* (voir le chapitre Calendrier).  Une
émission avec plusieurs animateurs compte entièrement pour chacun d'eux -
la ligne d'une personne répond à « combien de minutes cette personne
a-t-elle animé » -, les lignes additionnées dépassent donc le total ; la
ligne *Total* compte chaque émission une fois.  Une émission ne compte
qu'avec ses propres noms : une émission de rediffusion sans noms propres
figure dans la ligne *Sans noms*, comme toute autre émission sans noms.

Les Program Managers et les Admins ouvrent cette page.

## 6. Participants (depuis le 2026-11-03)

**Analytics → People Involved** (participants) compte les personnes qui
ont fait les **productions propres** de la station dans une année.
Depuis le 2026-11-07 : **People involved** (participants) = les **Hosts
involved** (animateurs ; Edit Show → What, sous **Own production** ; le
champ apparaît dès que la case est cochée), comptés **une fois par
an**, + les **Guests involved** (invités) de chaque épisode diffusé
(Extras → People Involved, Compléments → Participants, dans le
calendrier), comptés **par épisode**.  Seules
les émissions avec **Own production** comptent - une émission sans la
case garde son nombre mais est laissée de côté jusqu'à ce qu'elle soit
de nouveau cochée ; les émissions dont le type compte comme
rediffusion (depuis le 2026-11-16 ; avant *Repeat of*) apparaissent dans
la liste mais ne comptent rien.  **Only shows without a value** et **Download CSV** aident pour
la déclaration annuelle.  Depuis le 2026-11-24, les émissions peuvent porter les **Host names** (noms des animateurs ; Edit Show → What) : une personne avec un nom compte une fois, quel que soit le nombre d'émissions qu'elle anime ; **Host Names** sur la page les liste, les renomme et les fusionne.  Les détails se trouvent dans
[Archivage](./ARCHIVING.md) § 6.

Les Program Managers et les Admins ouvrent cette page.

## 7. Musique par pays (depuis le 2026-11-08)

**Analytics → Music by Country** (musique par pays) montre d'où vient
la musique diffusée dans une année - le quota musical de la station.
Une année à la fois (heure de la station ; l'année en cours jusqu'à
aujourd'hui).

Sont comptées les diffusions de la Playout History (§ 1) des pistes
dont le type a le code `music` (Settings → Track Types) ; les pistes
d'un autre type ou sans type ne comptent pas.  Chaque diffusion compte
avec le pays de sa piste tel qu'il est aujourd'hui (Edit Track →
**Pays**, lu dans le tag `Country` à l'import - voir
[Bibliothèque](./LIBRARY.md)) ; corriger un pays corrige donc aussi les
diffusions passées.  Une piste sans pays compte comme **Aucun pays** ;
une combinaison comme `Germany/Switzerland` forme une ligne à part.

La page montre les minutes de musique, les diffusions, le nombre de
pays et la part des minutes avec un pays ; un tableau par pays
(diffusions et minutes avec leurs parts, triées par minutes, *Aucun
pays* en dernier) ; un tableau par mois (diffusions, minutes, minutes
avec un pays et leur part) ; et les **25 titres musicaux les plus
diffusés sans pays** - saisissez leur pays pour compléter le rapport.
**Télécharger le CSV** ajoute un tableau des minutes par pays et par
mois.

Ne sont pas comptées, faute de figurer dans la Playout History : la
musique jouée en direct par les DJ, les entrées ligne et les webstreams,
ainsi que les diffusions de pistes supprimées depuis.  L'historique
commence avec la première diffusion enregistrée de l'installation ; la
page l'indique s'il commence plus tard dans l'année.

Les Program Managers et les Admins ouvrent cette page.

## 8. Réécoute (depuis le 2026-12-10)

**Analytics → Listen Again** (réécoute) montre combien de fois les
épisodes ont été lus dans le lecteur de réécoute RASTAREWIND (voir
[Enregistrement 24/7, section 6.6](./RECORD_PER_HOUR.md#66-export-de-réécoute-vers-rastarewind-depuis-le-2026-12-06)).  RASTAREWIND compte les
lectures à partir du journal de son serveur web et dépose les totaux
dans un fichier sur son serveur ; l'export de réécoute récupère ce
fichier une fois par heure, dans la session qu'il ouvre de toute façon.
L'entrée de menu apparaît dès que **Statistics** → *Fetch the listening
figures* est coché sous Settings → Local Machine → Catch-up Export (la
migration de base de données 0094 est nécessaire).

Choisissez la **Période** - les 7, 30, 90 ou 365 derniers jours ou tous
les jours, jusqu'au jour le plus récent avec des chiffres.  La page
affiche :

- les lectures, les heures livrées, la part des lectures sur téléphones
  et tablettes, les auditeurs par jour en moyenne et le jour le plus
  chargé ;
- un graphique des lectures (barres) et des heures livrées (ligne) par
  jour ;
- les émissions classées par lectures, avec les épisodes écoutés ; une
  émission supprimée depuis apparaît comme « Émission n° id
  (supprimée) » ;
- les 20 épisodes les plus écoutés, avec le début de la diffusion et le
  nombre de jours avec lectures ;
- combien de jours après la diffusion les lectures ont eu lieu (le jour
  même, 1 à 6 jours plus tard, 7 jours ou plus) ;
- les lectures par heure de la journée - sur les jours du dernier
  fichier récupéré (30 jours), quelle que soit la période choisie ;
- un tableau par jour : lectures, heures, lectures sur téléphones et
  tablettes, auditeurs, visiteurs.

Ce que signifient les chiffres :

- Une **lecture** correspond à ce qu'un appareil récupère d'un épisode
  sans longue pause, dès que cela représente quelques secondes d'audio ;
  RASTAREWIND fixe les règles exactes.  Sauter à l'intérieur d'un
  épisode ne crée pas de nouvelle lecture.
- Les **heures livrées** sont l'audio envoyé aux auditeurs - une limite
  supérieure de ce qui a été écouté, car les navigateurs chargent à
  l'avance.
- Les **auditeurs** sont les appareils ayant au moins une lecture dans
  la journée, les **visiteurs** les appareils dont le lecteur a récupéré
  le programme ce jour-là.  Un appareil est une adresse avec un
  navigateur : deux personnes derrière une même adresse avec le même
  navigateur comptent une fois, une personne avec un téléphone et un
  ordinateur deux fois.  Qui écoute cinq jours figure dans cinq chiffres
  journaliers ; c'est pourquoi les auditeurs ne sont jamais additionnés
  sur plusieurs jours - la page affiche à la place la moyenne par jour
  et le jour le plus chargé.
- Les jours sont des jours calendaires de la station.  Une lecture est
  comptée quand elle est terminée ; les chiffres d'aujourd'hui et
  d'hier peuvent donc encore augmenter.
- Le fichier couvre les 30 derniers jours ; RASTATIME conserve les
  jours plus anciens, si bien que l'historique dépasse 30 jours à partir
  de la première récupération.  Avant le premier jour compté, il n'y a
  pas de chiffres - ce qui n'est pas la même chose que zéro.
- La page indique quand RASTAREWIND a établi les chiffres et quand ils
  ont été récupérés.  Si une récupération échoue - pas de fichier sur le
  serveur (RASTAREWIND ne l'écrit que pendant qu'il compte), un fichier
  que RASTATIME ne comprend pas -, elle le signale en orange et garde
  les chiffres existants.
- Le fichier ne contient que des totaux et les numéros des émissions et
  des épisodes : ni adresses, ni appareils, ni noms.

Les Hosts, les Program Managers et les Admins ouvrent cette page, comme
Listener Stats.
