# Calendrier

> **Où vous êtes dans le manuel.** C'est l'un des chapitres
> **Opération de diffusion quotidienne**. Beaucoup d'autres
> chapitres se terminent par "glissez depuis la bibliothèque
> sur une émission dans le calendrier" — ce chapitre
> explique le côté récepteur. Lisez d'abord
> [Bibliothèque](./LIBRARY.md) si ce n'est pas déjà fait.

Le **Calendrier** est l'endroit où vous planifiez ce qui
passe à l'antenne. Chaque créneau de temps d'antenne est
soit :

- Une **émission** que vous avez placée sur le calendrier,
  soit
- Du temps d'antenne que l'[Auto DJ](./AUTO_DJ.md) remplit
  (si activé), soit
- Le fallback configuré / silence (quand aucun des deux ne
  s'applique).

Ce chapitre couvre tout ce que vous pouvez faire *avec* le
calendrier. Ce qui se joue *à l'intérieur* d'une émission
— pistes, smart blocks, playlists — est couvert dans
[Bibliothèque](./LIBRARY.md) et les chapitres par
fonctionnalité.

---

## 1. La page Calendrier

Calendrier → ouvre la vue semaine par défaut.

```
  ┌──────────────────────────────────────────────────────────────────────┐
  │  ◀ Aujourd'hui ▶        18-24 mai 2026          [jour][sem.][mois]  │
  ├──────┬──────────┬──────────┬──────────┬──────────┬──────────┬──────────┤
  │      │   Lun 18 │   Mar 19 │   Mer 20 │   Jeu 21 │   Ven 22 │   Sam 23 │
  ├──────┼──────────┼──────────┼──────────┼──────────┼──────────┼──────────┤
  │ 08   │■ Matinale■        │■ Matinale │■ Matinale │■ Matinale │          │
  │      │■         ■        │■          │■          │■          │          │
  │ 09   │           │           │           │           │           │          │
  │ 10   │■ Music    │           │           │■ Info     │■ Music    │          │
  │      │■ Hour     │           │           │■          │■ Hour     │          │
  │ 11   │           │           │           │           │           │          │
  └──────┴──────────┴──────────┴──────────┴──────────┴──────────┴──────────┘
```

### Changer de vue

| Bouton | Ce que vous voyez |
|---|---|
| **Jour** | Un jour, lignes d'heures, grands espaces pour les créneaux vides. Le mieux pour la planification "qu'est-ce qui passe aujourd'hui". |
| **Semaine** | Sept jours, par défaut. Le mieux pour la planification de programme hebdomadaire. |
| **Mois** | Une grille mensuelle, émissions affichées comme barres colorées à travers les jours. Le mieux pour la vue d'ensemble "la semaine de X est-elle pleine ?". |

Les boutons fléchés avancent par la plage visible (un jour
/ une semaine / un mois à la fois). Le bouton
**Aujourd'hui** revient à la période actuelle.

Une émission qui dépasse minuit apparaît en deux parties dans les
vues jour et semaine, une sur chaque jour. Les deux parties
affichent l'horaire complet de l'émission (p. ex. *23:08 - 0:08*),
et non la portion qui tombe sur ce jour.

La taille de l'heure et du nom dans les créneaux d'émission se règle
pour toute la station sous **Settings → General → Styling → Taille du
texte des créneaux d'émission dans le calendrier** (depuis le
17/12/2026 ; 85 % par défaut).

### Exporter la vue en PDF (depuis le 21/11/2026)

Le bouton d'export à gauche de *Jour / Semaine / Mois* (une page avec
une flèche, info-bulle *Exporter la vue actuelle en PDF*) propose deux
mises en page.  Chacune ouvre une petite boîte de dialogue, puis
**Export** enregistre le PDF (A4) :

| Mise en page | Dialogue | Contenu |
|---|---|---|
| **Liste** | *Orientation* (*Paysage* / *Portrait*) et *Période* : un **Jour** ou la **Semaine** autour d'une *Date*, ou une **Période libre** *Du* - *Au* (92 jours au maximum) | une page par jour : heure de début - fin et l'émission, avec la couleur de l'émission |
| **Calendrier** (vues jour et semaine) | *Orientation* | le jour ou la semaine affiché(e) en grille horaire : la semaine avec sept jours sur une page, le jour en colonnes de six heures (paysage) ou de huit heures (portrait) |

Les champs de date sont préremplis avec la période affichée ;
**Export** sans changement donne donc la vue que vous regardez.  La
semaine suit le premier jour de la semaine de la station (Settings →
General).  La liste n'a pas besoin d'être affichée : elle lit les
émissions de n'importe quelle période.  Le dialogue mémorise la
dernière orientation dans ce navigateur.

Les heures sont en heure de la station ; le nom du fichier indique la
mise en page et les dates (p. ex. `calendar-list-2026-11-21.pdf`).  Dans
la grille de la semaine, les émissions de moins de 20 minutes environ
(paysage) ou 15 minutes (portrait) sont une ligne colorée sans texte,
comme à l'écran ; la grille du jour a de la place pour une ligne de
texte même pour un court flash d'informations.  Le PDF est créé dans
votre navigateur - rien n'est envoyé au serveur.

### Ce que les couleurs signifient

Chaque émission porte sa propre couleur de fond et couleur
de texte (définies sur le formulaire d'édition de
l'émission). Utilisez ceci pour :

- Distinguer les émissions récurrentes des ponctuelles
  (ex. toutes les émissions récurrentes sur fond sombre).
- Mettre en évidence les programmes par genre (info =
  rouge, musique = bleu, communauté = vert).
- Marquer la programmation spéciale (live à distance =
  jaune).

La couleur n'a aucune signification fonctionnelle — elle
est purement visuelle.

### La barre de remplissage par émission

À l'intérieur de chaque bloc d'émission se trouve une
fine barre horizontale en bas. Elle montre le **niveau de
remplissage** — quel pourcentage de la durée de l'émission
est réellement planifié.

| Barre de remplissage | Signification |
|---|---|
| (vide) | 0 % planifié — l'émission tombe sur fallback / silence |
| À moitié pleine | Environ la moitié de la durée est planifiée |
| Pleine | 100 % — chaque seconde de l'émission a du contenu |
| Pointe rouge solide | Plus de 100 % — des items auraient dépassé la fin du créneau et ont été coupés |

> **Conseil opérateur.** La barre de remplissage se met à
> jour automatiquement toutes les 60 secondes, donc quand
> une [Autoloading Playlist](./AUTOLOADING_PLAYLISTS.md)
> construit une émission en arrière-plan, vous pouvez
> regarder la barre passer de vide à pleine sans recharger
> la page. Avant 2026-05-20, vous deviez recharger
> manuellement ; corrigé dans le commit 9484db6.

> **Comment ça marche sous le capot.** Le pourcentage de la
> barre est `cc_show_instances.time_filled /
> (ends_at − starts_at)` × 100, récupéré via l'endpoint
> JSON `/Schedule/event-feed`. Le rafraîchissement de
> 60 s est `setInterval(refetchEvents, 60_000)` dans
> `full-calendar-functions.js`, gardé par
> `$cal.is(":visible")` pour que le poll AJAX se mette en
> pause quand l'opérateur est sur un autre onglet.

> Depuis le 2026-10-06, `time_filled` est la longueur mise en page (du
> début de l'émission à la fin de la dernière ligne, chevauchements de
> crossfade compris) : une émission que la barre montre pleine l'est
> vraiment.

### Marques d'avertissement des épisodes passés (depuis le 2026-12-20)

La marque rouge « Show is empty » et la marque jaune « Show is
partially filled » sont des avertissements de planification.  Un
épisode terminé est jugé d'après l'historique de diffusion : si
quelque chose y a été diffusé, il n'affiche aucune des deux marques -
même quand une piste diffusée a été supprimée ensuite de la
bibliothèque (supprimer un fichier le retire du contenu programmé de
tous les épisodes, passés compris ; l'historique garde l'entrée).  Un
épisode terminé dans lequel rien n'a été diffusé garde la marque rouge.

---

## 2. Créer une émission

Deux routes :

### 2.1 Depuis la grille du calendrier

Cliquez sur n'importe quelle cellule vide du calendrier.

- Un clic simple sur une cellule en vue **semaine** ou
  **jour** ouvre **Nouvelle émission** à cette heure.
- Un clic simple sur un jour en vue **mois** ouvre
  **Nouvelle émission** à 09:00 ce jour-là.
- Clic droit sur n'importe quelle cellule vide affiche un
  menu contextuel avec **Nouvelle émission** + **Appliquer
  un modèle**.

### 2.2 Depuis la barre d'outils

Calendrier → **+ Nouvelle émission** en haut à droite de
la page. Par défaut "maintenant + 1 heure" avec 60 minutes
de durée.

### Le formulaire Nouvelle émission

Le formulaire est divisé en sections repliables. **Quoi**
et **Quand** sont obligatoires ; le reste peut rester aux
valeurs par défaut.

| Section | But |
|---|---|
| **Modèles** | Pré-remplir le formulaire depuis un [Modèle d'émission](./SHOW_TEMPLATES.md) enregistré, ou enregistrer le formulaire actuel comme modèle après avoir terminé. Caché lors de l'édition d'un seul épisode d'une émission récurrente. |
| **Quoi** | Nom, URL, genre, description, animateurs, couleurs de fond / texte, image de l'émission. Le libellé visible sur le calendrier. |
| *Champs obligatoires* | Les champs marqués d'un astérisque doivent être remplis avant que l'émission puisse être enregistrée (depuis le 2026-12-16) : toujours le **Nom**, qui ne doit pas rester *Émission sans Titre*, et les champs choisis sous Paramètres → [Général](./SETTINGS.md#ajoutermodifier-une-émission-depuis-le-2026-12-16) → *Ajouter/modifier une émission* (URL, genre, type d'émission, catégorie, description).  Une valeur manquante est signalée sous son champ à l'enregistrement.  Modifier l'épisode n'est pas concerné : les champs de l'émission y sont en lecture seule.  Depuis le 2026-12-20, *Catégorie* n'est pas obligatoire pour une émission dont le type a **Choix de la catégorie requis** décoché (Settings → Show Types) ; l'astérisque suit le type choisi. |
| **Quand** | Date / heure de début, durée, date de fin, répétitions, **Autoriser le démarrage différé** (laisser cette émission commencer en retard quand la précédente a dépassé — voir [Démarrage différé d'émission](./DELAYED_START.md)). |
| **Entrée Live Stream** | Permettre aux animateurs distants de prendre l'émission via Show DJ (nom d'utilisateur + mot de passe par émission). |
| **Enregistrement** | Cocher pour enregistrer la sortie à l'antenne de l'émission dans un fichier. Voir [Enregistrement par émission](./RECORD_PER_SHOW.md).  Depuis le 2026-12-16, un type d'émission peut cocher **Enregistrer cette émission** pour vous (voir *Type d'émission*) ; comme un clic à la main, cela décoche **Lien**. |
| **Genre** / **Catégorie** | Texte libre ; les deux proposent comme suggestions les valeurs déjà utilisées par d'autres émissions (une orthographe différente forme quand même son propre groupe, choisissez donc une suggestion quand l'une convient).  La catégorie existe depuis le 2026-11-10 (elle apparaît une fois la migration de base de données 0082 exécutée).  Analytics → [Minutes de programme](./ANALYTICS.md) évalue les minutes par genre, par catégorie et par genre et catégorie.  Une fois l'émission terminée, Modifier l'émission n'est plus proposé : la catégorie se modifie alors sous Compléments → Catégorie (depuis le 2026-12-02). |
| **Type d'émission** | Un des types d'émission sous Paramètres → [Types d'émission](./SETTINGS.md) (depuis le 2026-11-16 ; apparaît dès que la migration de base de données 0088 a été exécutée).  Analytics → [Programme Minutes](./ANALYTICS.md) additionne les minutes par type d'émission et compte l'émission comme rediffusion lorsque son type est marqué *Compte comme rediffusion*.  Depuis le 2026-11-24, un type avec des couleurs remplit *Couleur de fond* et *Couleur du texte* (Style) quand vous le choisissez ; vous pouvez encore les changer.  Depuis le 2026-12-16, un type peut aussi cocher **Production propre** et **Enregistrer cette émission** quand vous le choisissez (Paramètres → [Types d'émission](./SETTINGS.md), après la migration de base de données 0095).  Seul un choix à la main le fait : choisir un autre type ne décoche rien, et ouvrir Modifier l'émission ou appliquer un modèle ne change aucune case. |
| **Own production** (production propre) | Cocher pour les productions propres de la station : les minutes diffusées de l'émission comptent dans Analytics → [Minutes de programme](./ANALYTICS.md), ses participants dans Analytics → Participants (depuis le 2026-11-03).  Se trouve dans la section **Quoi** ; l'icône d'aide à côté l'explique en bref.  Une fois l'émission terminée : Compléments → Participants (depuis le 2026-12-02).  Un type d'émission peut la cocher pour vous (depuis le 2026-12-16, voir *Type d'émission*). |
| **Host names** (noms des animateurs) | Apparaît avec **Hosts involved** tant que **Own production** est cochée (depuis le 2026-11-24, après la migration de base de données 0089) : les noms des animateurs présents dans chaque épisode. Choisissez un nom parmi les suggestions ou saisissez-en un nouveau et appuyez sur Entrée ; le × retire un nom. Un nom correspond à une personne : une personne qui anime plusieurs émissions compte **une fois** dans Analytics → [Participants](./ANALYTICS.md). Avec des noms, **Hosts involved** en affiche le nombre et ne se saisit plus. Noms et nombre sont enregistrés dans les modèles ; Modifier l'épisode affiche les noms en lecture seule. Tous les noms : Analytics → Participants → **Host Names**. |
| **Hosts involved** (animateurs) | Apparaît sous **Own production** dès que la case est cochée (depuis le 2026-11-04 ; *Number of involved people* jusqu'au 2026-11-07) : combien d'animateurs participent à chaque épisode, 0-999. Compte une fois par an dans Analytics → [Participants](./ANALYTICS.md), quel que soit le nombre d'épisodes diffusés ; les invités d'un seul épisode se saisissent dans Compléments → Participants (**Guests involved**) et s'ajoutent. Décocher la case garde le nombre, il cesse seulement de compter. Avec des **Host names** (depuis le 2026-11-24), le champ compte les noms.  Une fois l'émission terminée : Compléments → Participants (depuis le 2026-12-02). |
| **Autoloading Playlist** | Attacher une playlist pour remplir chaque épisode automatiquement. Voir [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md). |
| **Qui** | Animateurs supplémentaires au-delà du principal défini sous Quoi. |
| **Archivage** | Producteur, compte CBA, réglages cba.media et archivage automatique de l'émission (en lecture seule dans Modifier l'épisode depuis le 2026-11-04). Voir [Archivage](./ARCHIVING.md). Depuis le 2026-11-03. |
| **Style** | Couleur de fond, couleur de texte, image d'émission (visible seulement ici pour les émissions ponctuelles ; pour les émissions récurrentes, celles-ci restent constantes à travers les épisodes). |

> **Conseil opérateur.** Si vous êtes sur le point de
> remplir le même nom, animateurs, couleurs et autoloading
> playlist que la semaine dernière, arrêtez et vérifiez
> d'abord le menu déroulant **Modèles**. Si le modèle
> existe, le choisir pré-remplit six des sept sections en
> un clic. S'il n'existe pas, créez-le maintenant via le
> bouton **Enregistrer comme modèle** au bas de la
> section.

### Pourquoi le formulaire rejette votre enregistrement

Raisons courantes :

| Erreur | Cause |
|---|---|
| "Cannot schedule overlapping shows." | Une autre émission occupe déjà une ou plusieurs secondes du créneau. RASTATIME n'autorise pas les émissions qui se chevauchent. Depuis le 2026-12-10, une deuxième ligne indique le conflit : date et heures de l'épisode, l'émission qui gêne et ses heures. |
| "Start time must be in the future." | Les émissions ponctuelles doivent commencer au moins 1 minute à partir de maintenant. |
| "End time must be after start time." | Auto-explicatif ; vérifiez la durée et la date de fin. |
| "You are not allowed to schedule show *X*." | Vous avez voulu programmer du contenu dans une émission dont vous n'êtes pas animateur. Les DJ programment dans les émissions qu'ils animent ; les Program Managers et les Admins dans toutes. |

Si le formulaire rejette avec un toast générique "Save
failed" et aucun message par champ visible, vérifiez le
log opérateur (`C:\rastatime\logs\error.log`). RASTATIME
2026-05-17 a ajouté un logging diagnostic pour l'état
pass/fail des sous-formulaires, donc "validateShowForms
FALSE: what=1 when=0 …" devrait apparaître, pointant le
sous-formulaire fautif.

---

## 3. Modifier une émission existante

Cliquez sur l'émission → menu contextuel → choisissez une
action.

### Menu d'action

| Action | Effet | Disponible quand |
|---|---|---|
| **Planifier les pistes** | Ouvrir le show-builder pour ajouter / retirer / réordonner les items. | Toujours |
| **Appliquer un modèle** | Tamponner un [Modèle d'émission](./SHOW_TEMPLATES.md) sur cette émission ; remplace les champs du formulaire. | Émissions futures seulement |
| **Enregistrer comme modèle** | Enregistrer les paramètres actuels de l'émission comme nouveau modèle. | Toujours |
| **Voir** | Vue en lecture seule des métadonnées + planning de l'émission. *Start* et *Length* de chaque ligne sont la ligne de planning telle que posée (Length = cue-out moins cue-in, comme dans le show builder ; depuis le 2026-10-23) ; les totaux en bas sont la longueur posée du contenu (points de cue et chevauchements de crossfade compris) face à la durée de l'émission. | Toujours |
| **Compléments → Teasers** | Depuis le 2026-11-10 dans le sous-menu **Compléments** (avec Archiver en ligne, Participants et, depuis le 2026-12-02, Catégorie).  Les jingles qui annoncent cette émission - changer le type, retirer, en lier d'autres ; voir [Automatisation des teasers](./TEASERS.md). Depuis le 2026-10-16. | Admin / PM |
| **Compléments → Archiver en ligne** | Titre, accroche, description et image de cet épisode, avant ou après sa diffusion, et « Archiver en ligne maintenant » sur cba.media ; voir [Archivage](./ARCHIVING.md). Depuis le 2026-11-03 (d'abord nommé *Épisode...*). | Admin / PM / animateurs de l'émission (archiver : Admin / PM) |
| **Compléments → Participants** | Deux parties.  **L'émission (tous les épisodes)** : **Own production**, **Host names** et **Hosts involved** - les mêmes valeurs que dans Modifier l'émission → Quoi, ici aussi pour une émission terminée (depuis le 2026-12-02) ; les noms et les animateurs apparaissent tant que Own production est cochée.  Elles appartiennent à l'émission : une modification s'applique à tous ses épisodes, y compris passés, et aux rapports de chaque année.  **Cet épisode** : les invités de cet épisode (**Invités**, Guests involved, 0-999), comptés en plus des animateurs de l'émission dans Analytics → [Participants](./ANALYTICS.md).  Depuis le 2026-11-10 (avant, les invités faisaient partie d'Archiver en ligne). | Admin / PM / animateurs de l'émission (les valeurs de l'émission : Admin / PM ; les animateurs les voient en lecture seule) |
| **Compléments → Catégorie** | La catégorie de l'émission - texte libre avec les catégories utilisées comme suggestions, comme dans Modifier l'émission - aussi pour une émission terminée, quand Modifier l'émission n'est plus proposé (depuis le 2026-12-02).  Elle appartient à l'émission : une modification s'applique à tous ses épisodes, y compris passés, et à Analytics → [Minutes de programme](./ANALYTICS.md) de chaque année. | Admin / PM |
| **Modifier → Modifier l'épisode** | Modifier seulement cet épisode d'une émission récurrente. | Émissions récurrentes seulement |
| **Modifier → Modifier l'émission** | Modifier la définition d'émission (nom, heure, répétitions, etc.). | Émissions futures ou actuelles |
| **Annuler l'émission** | Terminer l'émission *maintenant* — sensé seulement pour l'émission actuellement en cours. | Émission actuelle seulement |
| **Supprimer → Supprimer l'épisode** | Retirer seulement cet épisode d'une émission récurrente. | Émissions récurrentes, futures seulement |
| **Supprimer → Supprimer l'épisode et tous les suivants** | Retirer cet épisode et tous les épisodes suivants de l'émission. | Émissions futures seulement |
| **Vider le planning** | Effacer le contenu planifié de l'émission mais garder le créneau vide. | Émissions futures seulement |

> **Pourquoi "Modifier l'émission" vs "Modifier
> l'épisode".** Une émission hebdomadaire est une
> *définition* avec plusieurs *épisodes*. Modifier la
> définition change chaque épisode futur (ex. déplacer
> l'émission du lundi au mardi). Modifier un seul
> épisode crée une surcharge par épisode (ex. cette
> semaine seulement, l'animateur est différent). La
> surcharge d'épisode survit à la prochaine édition de
> définition mais ne se propage pas aux frères et sœurs.
>
> **Modifier** et **Supprimer** ouvrent chacun un sous-menu,
> l'épisode en premier.  Une émission non récurrente n'affiche
> que **Modifier l'émission** et **Supprimer** ; un épisode
> déjà modifié seul d'une émission récurrente n'affiche que
> **Modifier l'épisode** / **Supprimer l'épisode** (appelés
> *Edit Instance* / *Delete Instance* jusqu'au 2026-11-10).

### Les modifications s'appliquent à partir de l'épisode modifié (depuis le 2026-12-29)

**Modifier l'émission**, ouvert depuis un épisode d'une émission
récurrente, indique la date de cet épisode comme date de début, à l'heure
de la série ; une ligne sous la date dit ce que cela signifie.  Ce que
vous modifiez sous **Quand** et **Répétition** - date, heure, durée,
jours de la semaine, type de répétition, mois - s'applique **à partir de
cette date de début** :

- **Les épisodes à venir avant la date de début restent tels quels.**
  Ils ne sont ni supprimés ni déplacés, et la vérification des
  chevauchements ne regarde pas leurs dates.  Ils restent des épisodes de
  l'émission - le nom, les animateurs, la couleur et les autres valeurs
  de l'émission s'appliquent toujours à eux -, mais les modifications
  ultérieures de la date, de l'heure ou de la répétition ne les
  atteignent plus.  Modifiez ou retirez un tel épisode séparément avec
  **Modifier l'épisode** ou **Supprimer l'épisode**.
- **Les épisodes à partir de la date de début reprennent la
  modification.**  Si le rythme reste le même (mêmes jours de la semaine
  et même type de répétition, date de début sur une date de la série),
  ils sont mis à jour ; le contenu planifié suit une nouvelle heure de
  début.  Avec un autre type de répétition ou un autre jour de la
  semaine, ou avec une date de début qui n'est pas une date de la série,
  ils sont supprimés et recréés à partir de la date de début, selon les
  deux règles de la section suivante.
- **Rien de modifié sous Quand et Répétition** - par exemple seulement
  la description ou les animateurs - n'est pas une modification de la
  série ; peu importe alors depuis quel épisode vous avez ouvert la
  boîte de dialogue.
- Pour modifier toute la série à venir, ouvrez **Modifier l'émission**
  depuis son prochain épisode, ou ramenez la date de début à cet épisode.

Exemple : une émission toutes les 2 semaines doit durer 15 minutes de
plus à partir du 13 janvier, et le 30 décembre une autre émission la suit
directement.  Ouvrez **Modifier l'émission** depuis l'épisode du
13 janvier et modifiez l'heure de fin : l'épisode du 30 décembre garde sa
durée, chaque épisode à partir du 13 janvier reçoit la nouvelle.

Non concernés : le déplacement ou l'allongement d'un épisode à la souris
dans le calendrier (comme auparavant, cela ne concerne que cet épisode)
et l'activation ou la désactivation de la **répétition** (comme
auparavant, cela reconstruit l'émission).

Jusqu'au 2026-12-29, une date de début plus tardive signifiait « la série
commence plus tard » : les épisodes à venir avant cette date étaient
supprimés.

### Épisodes supprimés lors de la modification de l'émission (depuis le 2026-12-10)

Certaines modifications dans **Modifier l'émission** suppriment les
épisodes à venir à partir de la date de début et les recréent : une
**date de début** qui n'est pas une date de la série pour une émission
répétée toutes les 2, 3 ou 4 semaines ou chaque mois, un autre **type de
répétition**, et l'activation ou la désactivation de la **répétition**
(qui concerne tous les épisodes à venir).  Deux règles s'appliquent à une
telle modification :

- **Chaque date est vérifiée.**  Si un nouvel épisode chevauchait une
  autre émission, le formulaire refuse avec "Cannot schedule overlapping
  shows" et indique la date - même un jour où vous aviez supprimé
  l'épisode (par exemple pour faire place à une émission spéciale).
  Déplacez d'abord la date de début ou l'émission spéciale.
- **Les épisodes supprimés restent supprimés.**  Un épisode retiré avec
  **Supprimer → Supprimer l'épisode** est de nouveau supprimé à la même
  date après l'enregistrement ; il ne revient pas non plus dans un
  créneau libre.

Si le premier épisode de l'émission est passé, la boîte de dialogue
indique comme date de début un épisode de la série, à l'heure de la
série - l'épisode depuis lequel vous l'avez ouverte (voir ci-dessus),
sinon le suivant, et non un épisode ponctuel ou décalé de la même
émission (depuis le 2026-12-10).  Si vous laissez cette date inchangée,
ce n'est
pas une nouvelle date de début : les épisodes sont mis à jour.
Auparavant, l'enregistrement d'une émission répétée toutes les 2, 3 ou
4 semaines ou chaque mois recréait dans ce cas tous ses épisodes à venir,
et le contenu planifié était perdu.

Une émission répétée **chaque mois selon le jour de la semaine** (par
exemple chaque 4e jeudi) ne recrée plus ses épisodes lorsque vous
l'enregistrez sans nouvelle date de début (depuis le 2026-12-10) : les
épisodes sont mis à jour, les épisodes supprimés et le contenu planifié
sont conservés.  Auparavant, chaque enregistrement supprimait et recréait
tous les épisodes à venir d'une telle émission, et les épisodes supprimés
revenaient.

Jusqu'au 2026-12-10, une telle modification pouvait faire revenir un
épisode supprimé par-dessus une autre émission : la vérification sautait
la date à cause de l'épisode supprimé, l'enregistrement recréait
l'épisode.

### Ce que "Modifier l'épisode" ne peut pas faire

- Ne peut pas appliquer un Modèle d'émission. Les modèles
  s'appliquent seulement aux émissions entières parce que
  tamponner un modèle sur un épisode se propagerait
  silencieusement aux frères et sœurs (violant le modèle
  de tampon unidirectionnel) ou n'aurait aucun effet sur
  eux (ce qui tromperait l'opérateur). RASTATIME
  2026-05-19 supprime la section Modèles dans le
  formulaire Modifier l'épisode pour cette raison.
- Ne peut pas changer le début/fin de l'épisode à un
  moment hors du motif de répétition de l'émission parent.
- Ne peut pas modifier la section **Archivage** : elle
  affiche les valeurs de l'émission en lecture seule
  (depuis le 2026-11-04). La description et l'image de
  cet épisode se modifient dans **Compléments → Archiver
  en ligne**, ses invités dans **Compléments →
  Participants**.

---

### Ce que « Modifier l'épisode » peut changer depuis le 2026-11-03 : le chargement automatique

La section **Autoloading Playlist** du formulaire d'épisode est
modifiable.  **Use the show's autoloading settings** (coché par défaut)
garde l'épisode sur la playlist, l'intro, l'outro et la répétition de
l'émission.  Décochez-la et les champs ci-dessous ne s'appliquent qu'à
cet épisode - une autre playlist, pas de chargement automatique, une
autre intro ou outro.  **Repeat of show** reste un réglage de
l'émission.

La règle **« seulement avant le remplissage »** : le build de chargement
automatique tourne environ une heure avant le début.  Une fois
l'épisode rempli, la section affiche une note et ne peut plus être
modifiée ; videz l'épisode dans le Show Builder et il est rempli à
nouveau avec les réglages actuels.

---

## 4. Émissions récurrentes

Une émission récurrente est une définition avec plusieurs
épisodes matérialisés avec empressement jusqu'à un
horizon configurable (par défaut ~3 mois).

### Créer une émission récurrente

Dans la section **Quand**, cochez **Se répète**. Trois
sous-champs apparaissent :

| Champ | Signification |
|---|---|
| **Type de répétition** | Hebdomadaire / Bihebdomadaire / Trihebdomadaire / Mensuelle. |
| **Choisir les mois** (depuis le 2026-10-14) | Répétition mensuelle seulement : cochez les mois où l'émission a lieu, les douze par défaut. Décochez juillet et août pour une pause estivale, ou gardez un mois sur trois pour une émission trimestrielle. Se combine avec *Repeat By* (jour du mois / jour de la semaine). Décocher un mois sur une émission existante supprime ses épisodes à venir dans ce mois. |
| **Jours** | Quels jours de la semaine (pour Hebdomadaire / Bihebdomadaire / Trihebdomadaire). |
| **Date de fin** | Optionnelle — quand la récurrence s'arrête. Laisser vide pour répéter indéfiniment. |

> **Conseil opérateur.** Une émission mensuelle qui se
> répète "le troisième vendredi" n'est *pas* directement
> supportée. Le plus proche est "hebdomadaire, vendredi,
> mais lié à un cycle de 4 semaines" — plus facile de
> planifier les quatre épisodes mensuels comme
> émissions ponctuelles.

### Modifier une émission récurrente

- **Modifier l'émission** change la définition : chaque
  épisode futur reprend le changement. Les épisodes
  passés restent tels qu'ils étaient.
- **Modifier l'épisode** crée une surcharge par
  épisode (voir ci-dessus).
- **Supprimer l'épisode** retire seulement cet
  épisode.
- **Supprimer l'épisode et tous les suivants** retire cet
  épisode et tous les épisodes futurs de la série.
- **Annuler après suppression** (depuis le 2026-10-28) : une
  suppression depuis le menu du calendrier n'atteint pas le
  serveur tout de suite. L'émission disparaît du calendrier et un
  message en bas de page décompte dix secondes avec le lien
  **Annuler**. Un clic dessus ramène l'émission intacte ; si le
  compte arrive à zéro, la suppression s'exécute comme avant.
  Fermer la page pendant ces dix secondes envoie quand même la
  suppression. *Annuler l'émission* pour l'émission à l'antenne
  n'est pas différé et agit aussitôt, comme toujours.

> **Comment ça marche sous le capot.** Les émissions
> récurrentes écrivent une ligne `cc_show` + une ligne
> `cc_show_days` par jour de répétition + des lignes
> `cc_show_instances` pour chaque épisode matérialisé.
> L'horizon de matérialisation est configuré sous
> Paramètres → Préférences générales. Étendre l'horizon
> est O(N) sur les émissions récurrentes existantes ; le
> runbook de mise à jour couvre comment gérer ceci.

---

### Rediffusion d'une autre émission (depuis le 2026-10-18)

> **Plus un compteur depuis le 2026-11-16.**  Ce réglage ne fait que copier le contenu.
> Qu'une émission compte comme rediffusion dans Analytics → Programme
> Minutes dépend de son **type d'émission** (*Compte comme rediffusion*) - de
> même pour People Involved et l'archivage CBA automatique.

Beaucoup d'émissions passent une fois et sont rediffusées une fois,
un autre jour ou une autre semaine.  Ouvrez le formulaire **Edit
Show** de la rediffusion, section **Rediffusion** (juste au-dessus
d'Autoloading Playlist), et
choisissez l'original sous **Rediffusion de l'émission**.  Dès lors
chaque épisode de la rediffusion est rempli automatiquement :

- **Émissions proposées par la liste** *(depuis le 2026-10-27)* :
  toute émission à venir ou en cours, et une émission déjà diffusée
  (dans les 60 derniers jours) seulement si son dernier épisode peut
  être rediffusé entièrement - uniquement des pistes, ou son
  enregistrement est importé.  Une émission en direct passée sans
  enregistrement n'est pas proposée : choisissez l'original avant sa
  diffusion.  Une source déjà enregistrée reste sélectionnable.
- **Quand** : peu avant le début de la rediffusion (environ une
  heure, la même avance que le chargement automatique), pas à la fin
  de l'original - les corrections faites à l'original après sa
  diffusion sont donc reprises.
- **Quoi** : le contenu du **dernier épisode terminé** de
  l'original - fichiers et flux web dans leur ordre avec les points de
  repère et fondus diffusés, jingles compris.  La playlist de
  chargement automatique remplit ensuite le temps restant.
- **Entrées live et webstreams** *(depuis le 2026-10-20, webstreams
  depuis le 2026-10-21)* : si l'original est
  enregistré et que **Copier les enregistrements d'émission dans la
  bibliothèque** est actif (Paramètres → Machine locale → Show
  Recording), chaque ligne line-in ou webstream de l'original est remplacée par la
  tranche correspondante de son enregistrement - les points de repère
  d'entrée et de sortie sont les décalages de la ligne par rapport au
  début de l'émission, la rediffusion joue donc exactement ce qui est
  passé en direct entre les titres.  Un original sans aucune ligne
  (émission purement live) est rediffusé à partir du seul
  enregistrement.  Le remplissage attend l'import de l'enregistrement,
  mais pas au-delà de cinq minutes avant le début de la rediffusion ;
  sans enregistrement, un webstream est copié comme ligne live et un
  line-in reste dehors, comme avant.
  L'enregistrement est protégé contre la suppression tant qu'une
  rediffusion en attente en a besoin.
- **Si l'original n'a pas encore été diffusé** (première semaine,
  épisode annulé) : la rediffusion est laissée à sa playlist de
  chargement automatique.
- **Durée** : une rediffusion plus courte est coupée à sa fin comme
  toute émission surbookée ; une plus longue est complétée par sa
  playlist de chargement automatique.
- **Chaînes** permises (C rediffuse B, B rediffuse A) ; une boucle
  est refusée à l'enregistrement.  « Rediffusion de l'émission » ne
  se combine pas avec **Link**.
- **Supprimer une piste** diffusée par l'original est refusé tant
  qu'une rediffusion l'attend (« encore nécessaire pour la
  rediffusion ... du ... »).  Un fichier disparu du disque hors de
  RASTATIME est sauté et compté.

Dans le calendrier, une rediffusion porte une **icône de
rediffusion** (deux flèches, depuis le 2026-10-21) au lieu de la
marque rouge « vide » ou « partiellement remplie », comme l'horloge
d'une émission à chargement automatique - elle se remplit toute
seule ; le survol de l'icône indique le nom de l'original.

**View Show** sur une rediffusion remplie dit « Rediffusion de
l'émission A du <date> à <heure> » et, si des lignes ont été sautées,
combien.  Un épisode qui a déjà du contenu (rempli à la main)
n'est jamais écrasé.  Les émissions live enregistrées ne peuvent pas
encore être rediffusées ainsi (étape 2, voir BACKLOG).

## 5. Glisser-déposer

Deux types de glisser sont supportés sur le calendrier :

### 5.1 Déplacer une émission

Cliquez et glissez n'importe quel bloc d'émission future
vers une heure / un jour différent.

- L'émission s'accroche à l'intervalle de grille choisi dans la
  liste en haut à gauche de la grille horaire (1, 5, 10, 15, 30
  ou 60 minutes ; 10 minutes tant que vous n'en avez pas choisi
  un autre, enregistré par utilisateur).
- Le glissement respecte la règle de non-chevauchement :
  déposer sur un créneau occupé est rejeté avec un flash
  rouge.
- Pour une émission récurrente, seulement *cet
  épisode* est déplacé — le reste de la série reste.

### 5.2 Redimensionner une émission

Survolez le bord inférieur d'une émission ; le curseur
devient une double flèche. Glissez vers le bas pour
allonger, vers le haut pour raccourcir.

- Elle s'accroche au même intervalle de grille qu'un
  déplacement.
- Un redimensionnement ne peut pas pousser l'émission
  au-delà d'une émission voisine (chevaucherait) ou en
  dessous de 5 minutes (la durée minimale d'émission).

### Ce qui ne peut pas être glissé

- Émissions passées (ne peut pas changer l'histoire
  rétroactivement).
- L'émission actuellement à l'antenne (utilisez plutôt
  **Annuler l'émission**).
- Toute émission, sauf si vous êtes Program Manager ou Admin
  (les DJ ne déplacent ni ne redimensionnent d'émissions).

---

## 6. Le menu contextuel du calendrier — Référence complète

Clic droit sur n'importe quelle émission :

| Groupe | Items |
|---|---|
| Contenu | Planifier les pistes, Vider le planning |
| Édition | Modifier l'épisode, Modifier l'émission, Appliquer un modèle, Enregistrer comme modèle |
| Cycle de vie | Annuler l'émission (actuelle seulement), Supprimer l'épisode, Supprimer l'épisode et tous les suivants |
| Info | Voir l'émission, Voir le fichier enregistré (si un enregistrement existe) |
| Compléments | Teasers, Archiver en ligne, Participants, Catégorie |

Le menu s'adapte à l'état de l'émission — ex. **Voir le
fichier enregistré** n'apparaît qu'après que
l'enregistrement a fini d'écrire.

---

## 7. La ligne de maintenant

Une fine ligne rouge traverse le calendrier à l'heure
actuelle. La ligne se met à jour chaque minute. Les
émissions entièrement à gauche de la ligne sont passées ;
les émissions que la ligne croise actuellement sont à
l'antenne.

> **Conseil opérateur.** Si vous déboguez "pourquoi la
> mauvaise émission joue maintenant" — alignez la ligne de
> maintenant contre le calendrier. L'émission à l'antenne
> est le bloc que la ligne de maintenant intersecte. S'il
> n'y a pas de bloc, l'[Auto DJ](./AUTO_DJ.md) prend le
> relais (si activé) ou fallback / silence joue.

---

## 8. Opérations en masse

Calendrier → menu déroulant **Actions en masse** en haut
à droite :

| Action | Effet |
|---|---|
| **Appliquer un modèle aux émissions sélectionnées** | Cochez plusieurs émissions futures sur la grille ; l'action en masse re-tamponne chacune depuis le même modèle. |
| **Supprimer les émissions sélectionnées** | Supprimer chaque émission sélectionnée. Le résumé de confirmation liste chacune. |

Pour des replanifications plus grandes (ex. "décaler tout
la semaine prochaine d'une heure à cause de l'heure
d'été"), le calendrier ne supporte pas actuellement une
action de décalage en masse. La solution de contournement
est de définir la semaine décalée comme un Modèle
d'émission séparé et de l'appliquer.

---

## 9. Foire aux questions

### "J'ai planifié une émission mais rien ne joue à l'heure de début."

Trois possibilités :

1. L'émission est vide (la barre de remplissage montre
   0 %). Ouvrez Planifier les pistes et ajoutez au moins
   un item.
2. L'émission a une
   [Autoloading Playlist](./AUTOLOADING_PLAYLISTS.md) mais
   la playlist est vide.
3. Le service **RASTATIME-PLAYOUT** ne tourne pas.
   Vérifiez avec `Get-Service RASTATIME-PLAYOUT`. Voir
   [`CRASH_RECOVERY`](../../operator/CRASH_RECOVERY.md)
   si c'est le cas.

### "Une émission peut-elle contenir une autre émission ?"

Non. Les émissions sont plates. Une émission contient des
items de planning (pistes, smart blocks, webstreams,
line-ins). Pour grouper du contenu lié, utilisez une
playlist (qui peut être imbriquée dans une autre playlist
par référence).

### "Deux émissions peuvent-elles se chevaucher si ce sont des DJ différents ?"

Non. La règle de "non-chevauchement" est au niveau station
parce qu'il n'y a qu'une sortie. Pour gérer "deux
productions simultanées", utilisez deux streams de sortie :
chaque émission cible un stream spécifique.

### "Quelle est la durée maximale d'émission ?"

Techniquement 24 heures. Opérationnellement, vous devriez
diviser tout ce qui dépasse quelques heures en plusieurs
émissions — le show-builder est conçu pour des émissions
de durée typique (15 min – 4 h).

### "Que se passe-t-il la nuit du changement d'heure ?"

Les émissions sont définies en heure locale et y restent : une
émission à 08:00 passe à 08:00 avant comme après le changement.  Une
émission qui chevauche le changement se termine à son heure de fin
locale : « 22:00 pendant 8 heures » se termine à 06:00 la nuit
d'automne (neuf heures réelles, le chargement automatique remplit
l'heure supplémentaire) et à 06:00 la nuit de printemps (sept heures
réelles).  Ni trou ni chevauchement avec l'émission suivante.  Dans
l'heure de transition elle-même (02:00–03:00) : une émission dont
l'heure de fin n'existe pas au printemps se termine une heure plus
tard ; une émission entièrement dans l'heure sautée garde sa durée ;
une heure de fin qui existe deux fois en automne est prise à sa
première occurrence.  Depuis le 2026-10-16 ; auparavant, une émission
à cheval sur le changement finissait une heure trop tôt (automne) ou
trop tard (printemps).

### "Puis-je importer / exporter le calendrier en ICS ?"

Oui — export ICS en lecture seule à
`/Calendar/ics/format/ics`. Utile pour syndiquer le
planning public à un site web ou un autre système de
calendrier. L'import n'est pas supporté.

---

## Où aller ensuite

* [Modèles d'émission](./SHOW_TEMPLATES.md) — arrêtez de
  taper les mêmes paramètres d'émission chaque semaine.
* [Autoloading Playlists](./AUTOLOADING_PLAYLISTS.md) —
  laisser les émissions se remplir elles-mêmes depuis une
  playlist.
* [Auto DJ](./AUTO_DJ.md) — laisser le système remplir
  les trous de calendrier pour vous.
* [Enregistrement par émission](./RECORD_PER_SHOW.md) —
  capturer ce qui était à l'antenne dans un fichier.
