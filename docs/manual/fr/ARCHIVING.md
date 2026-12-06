# Archivage : producteurs, épisodes, archive en ligne, participants

> **Où vous en êtes dans le manuel.** Paramètres → **Archivage**
> (producteurs, comptes CBA) ; Calendrier → formulaire de
> l'émission, section **Archivage** ; Calendrier → clic droit sur un
> épisode → **Compléments** → **Archiver en ligne** ; Statistiques → **Participants**
> et **État de l'archivage** (dans l'interface anglaise : Settings →
> Archiving, Archiving, Archive Online, Analytics → People Involved et
> Archive Status).  Lisez d'abord
> [Calendrier](./CALENDAR.md) et
> [Enregistrement par émission](./RECORD_PER_SHOW.md) - le son d'un
> épisode archivé est l'enregistrement de l'émission.
>
> **Ce que fait cette fonction.** Elle archive les épisodes de vos
> émissions sur [cba.media](https://cba.media) (l'archive des radios
> libres autrichiennes) sans téléversement à la main, et compte les
> personnes qui font le programme pour les statistiques annuelles.
>
> **Pourquoi « Archivage ».** Dans RASTATIME, « publier » désigne le
> podcast de la station (My Podcast).  Mettre un épisode sur cba.media
> s'appelle donc *archiver en ligne*, pour ne pas confondre les deux.

Un *épisode* est une occurrence d'une émission dans le calendrier : la
« Matinale » de lundi prochain est un épisode, celle du lundi suivant
le suivant.

**Où en sont les étapes.**

| Étape | Quoi | État |
|---|---|---|
| 1 | Producteur, réglages de l'émission, données d'épisode, participants | depuis le 2026-11-03 |
| 2 | Archiver un épisode en ligne à la main depuis le calendrier | depuis le 2026-11-03 |
| 3 | Archiver chaque épisode automatiquement après l'enregistrement | depuis le 2026-11-03 |

---

## 1. Producteurs

**Paramètres → Archivage** liste dans sa partie supérieure,
**Producteurs**, qui fait les émissions - une personne ou une équipe
chacune.  Chaque émission choisit un producteur (§3).  (Jusqu'au
2026-11-04 *Équipes de rédaction* ; cba.media les appelle *rédaction*.)

| Champ | Signification |
|---|---|
| **Nom** | Tel qu'il doit apparaître sur cba.media (comme rédaction) et dans les statistiques. |
| **E-mail (facultatif)** | Pour votre propre usage. |
| **Utilisateur (facultatif)** | Relie le producteur à un compte RASTATIME, p. ex. celui de la personne responsable. Un producteur n'a pas besoin de compte. |
| **Actif** | Seuls les producteurs actifs sont proposés dans le formulaire de l'émission.  Un producteur désactivé reste dans les émissions qui l'ont déjà. |

**Edition** charge le producteur dans le formulaire au-dessus du
tableau ; **Supprimer** le retire de chaque émission après
confirmation.  La colonne **Émissions** compte les émissions d'un
producteur.

Les Program Managers et les Admins ouvrent cette page ; les Program
Managers ne voient que cette partie.

---

## 2. Comptes CBA

Chaque émission est archivée sous un utilisateur cba.media - les
épisodes apparaissent sous son nom.  La partie inférieure de
**Paramètres → Archivage**, **Comptes CBA**, contient ces utilisateurs ;
seuls les Admins la voient.

| Champ | Signification |
|---|---|
| **Nom du compte** | Votre nom pour le compte, p. ex. la personne ou la station. |
| **Nom d'utilisateur CBA** | Le nom d'utilisateur sur cba.media. |
| **Mot de passe d'application** | Créé sur cba.media dans le profil de l'utilisateur (*mot de passe d'application* WordPress, pas le mot de passe de connexion). RASTATIME l'enregistre et ne l'affiche plus jamais ; un champ vide garde celui enregistré. |

* **Tester la connexion** demande à cba.media, avec les données
  enregistrées, qui est l'utilisateur et s'il peut téléverser (rôles
  admin, author, podcaster, stationmanager, channelmanager).  Rien n'est
  téléversé.
* **Supprimer** retire le compte ; les émissions qui l'utilisent n'ont
  plus de compte jusqu'à ce que vous en choisissiez un autre.
* **Limite d'envoi** - l'envoi partage la ligne internet avec les flux
  des auditeurs ; RASTATIME envoie donc au plus à ce débit (par défaut
  4 Mbit/s : une heure d'audio à 320 kbit/s prend environ cinq minutes).
* **Archivage automatique** - combien de minutes après la fin d'un
  épisode les émissions avec *Archiver automatiquement* (§3) l'envoient
  (par défaut 30) : le temps de compléter l'épisode ou de cocher *Ne pas
  archiver cet épisode automatiquement*.
* **Lien par e-mail** (depuis le 2026-11-24) - lorsqu'un
  envoi est terminé, chaque producteur actif de l'émission ayant une
  adresse e-mail (§1) reçoit le lien vers la nouvelle publication, un
  e-mail par producteur.  Désactivé tant que vous ne cochez pas *Envoyer le
  lien par e-mail aux producteurs*.  L'objet et le texte sont les vôtres, avec
  les variables `{name}` (le producteur), `{show}`, `{title}` (de la
  publication), `{date}` et `{time}` (de l'épisode), `{link}` et
  `{station}` ; un champ vide reprend le texte par défaut.  Pour une
  publication de visibilité *private*, le texte *Ajouté pour une
  publication privée* suit, car un tel lien ne fonctionne que pour le compte CBA
  lui-même.  L'e-mail part après chaque envoi terminé, aussi après
  **Archive again** - pas lorsqu'une publication est liée à la main
  (§7).  Il passe par le serveur SMTP et l'expéditeur de Paramètres →
  [Alertes](./SETTINGS.md) §6 ; sans eux, la section le signale et rien n'est
  envoyé.  Un e-mail échoué ne change jamais l'envoi ; Archive Status
  affiche le résultat (§7).

---

## 3. Réglages de l'émission : section « Archivage »

Modifiez une émission (calendrier → clic droit → **Modifier
l'émission**, ou une nouvelle émission) et ouvrez la section
**Archivage**, entre **Who** et **Style** - comme les autres sections,
elle s'affiche repliée ; cliquez sur son titre.  Les valeurs valent
pour chaque épisode de l'émission tant qu'un épisode ne définit pas les
siennes.

| Champ | Signification |
|---|---|
| **Producteur** | Qui fait l'émission - une personne ou une équipe, choisi dans la liste (un par émission, §1). Le nom est transmis à cba.media comme rédaction et apparaît dans Statistiques → Participants. |
| **Compte CBA** | L'utilisateur CBA sous lequel les épisodes sont archivés (§2). |
| **Visibilité sur cba.media** | *Public* (répertorié), *Non répertorié* (accessible seulement par son adresse) ou *Privé* (visible seulement par l'utilisateur CBA). |
| **ID du podcast CBA** | Le numéro du podcast (série) sur cba.media auquel appartiennent les épisodes. Sans lui, cba.media garde l'article privé. |
| **Licence** | Licence des épisodes. L'icône d'aide montre quelle licence répond aux questions du formulaire web de la CBA (voir ci-dessous). |
| **Thème CBA** | Le thème (catégorie) sur cba.media, choisi dans la liste que RASTATIME récupère une fois par jour. Avant la première récupération, le champ prend le numéro. |
| **Langues** | Jusqu'à trois codes de langue connus de la CBA, p. ex. `de, en`. |
| **Mots-clés** | Mots-clés pour cba.media, séparés par des virgules. |
| **Accroche par défaut** | Utilisée pour chaque épisode sans accroche propre. |
| **Contient de la musique protégée** | Les épisodes contiennent habituellement de la musique protégée (AKM) ; cba.media restreint alors le téléchargement. |
| **Archiver automatiquement** | Archiver chaque nouvel épisode sur cba.media tout seul (§5, *Automatiquement*). Nécessite un compte CBA, un thème, une langue et une licence ; à côté de la case : depuis quand elle est activée. Si l'émission n'a pas de description, une remarque sous la case indique qu'un épisode sans la sienne reçoit alors le nom de l'émission comme texte. |
| **Sections depuis l'historique de diffusion** | Depuis le 2026-12-06 (affiché après la migration de base de données 0091). Un épisode dont personne n'a enregistré les sections dans Archiver en ligne (§4) les reçoit de l'historique de diffusion lors de l'envoi : chaque titre musical avec son titre et son créateur, les blancs de 20 secondes ou plus comme parole sous la licence de l'émission. Seulement avec l'enregistrement, et seulement s'il couvre toute l'émission. |

**Quelle licence ?**  Le formulaire web de la CBA pose trois questions ;
la licence y répond :

| Licence | Citer l'auteur ? | Usage commercial ? | Adaptations ? |
|---|---|---|---|
| CC BY | oui | oui | oui |
| CC BY-NC | oui | non | oui |
| CC BY-ND | oui | oui | non |
| CC BY-NC-ND | oui | non | non |
| CC0 | non | oui | oui |

*Tous droits réservés* n'autorise rien de cela sans demander ;
*CC Sampling+* permet de réutiliser des extraits, l'œuvre entière
seulement à des fins non commerciales ; *Domaine public* ne garde aucun
droit.

Le nombre de participants ne se trouve plus dans cette section (depuis
le 2026-11-04) : il se trouve dans la section **What**, sous
**Production propre**, comme **Animateurs** (Hosts involved, 0-999 ;
*Nombre de participants* jusqu'au 2026-11-07), et apparaît dès que
**Production propre** est cochée - il compte dans Statistiques →
Participants (§6).

Dans **Modifier l'épisode**, la section s'affiche **en lecture
seule** avec les valeurs de l'émission (depuis le 2026-11-04 ; avant,
elle n'apparaissait pas) : elle appartient à l'émission entière.  Les
données d'un seul épisode se modifient dans **Archiver en ligne** (§4).

> **D'où vient le numéro du podcast ?**  Ouvrez le podcast sur
> cba.media ; le numéro figure dans son adresse ou sur sa page (la CBA
> ne liste les podcasts d'une station qu'aux utilisateurs connectés).

---

## 4. Données de l'épisode : « Archiver en ligne »

Clic droit sur un épisode dans le calendrier → **Compléments** →
**Archiver en ligne** (jusqu'au 2026-11-03 *Épisode...*).  L'entrée est disponible
avant et après la diffusion - l'image peut être ajoutée après
l'émission - pour les Admins, les Program Managers et les animateurs de
l'émission.

Les **Invités** (Guests involved) ont leur propre fenêtre depuis le
2026-11-10 : clic droit sur l'épisode → **Compléments** →
**Participants**.  Les invités de cet épisode (0-999), comptés en plus
des animateurs de l'émission (depuis le 2026-11-07 ; avant, le champ
s'appelait *Participants* et remplaçait la valeur de l'émission).  Vide
signifie aucun invité ; la ligne sous le champ indique les animateurs
de l'émission.  Ouvert aux mêmes utilisateurs qu'Archiver en ligne
(Admins, Program Managers, animateurs de l'émission).

| Champ | Signification |
|---|---|
| **Titre** | Vide : le nom de l'émission et la date, affichés en gris comme suggestion. |
| **Accroche** | Un court résumé. Vide : l'accroche par défaut de l'émission. |
| **Description** | Le texte de l'épisode, sur cba.media le texte de l'article. Vide : la description de l'émission ou, si elle n'en a pas, le nom de l'émission (affiché en gris). C'est le seul endroit pour la modifier (Modifier l'épisode ne l'affiche plus). |
| **Date de production** | Exigée par cba.media. Vide : le jour de la diffusion. À renseigner si l'épisode a été produit plus tôt. |
| **Ne pas archiver cet épisode automatiquement** | Pour les tests, les épisodes annulés ou les problèmes de droits. S'applique avec l'archivage automatique (§5) ; l'archivage manuel reste possible. |
| **Image de l'épisode** | Facultative, JPG ou PNG jusqu'à 10 Mo. Choisir un fichier le téléverse aussitôt ; **Retirer l'image** le supprime. Sans image, cba.media affiche celle du podcast. |
| **Licence de l'image** / **Légende** | Licence et crédit de l'image (p. ex. le photographe), légende jusqu'à 500 caractères. |

La colonne de droite montre ce que l'épisode reprend de l'émission
(producteur, compte CBA, podcast, licence, visibilité) ; la
ligne du haut indique si l'épisode a été diffusé et si son
enregistrement est dans la bibliothèque.

**Sauvegarder** enregistre les champs de texte ; l'image est enregistrée
dès qu'elle est choisie.  Les images d'épisode se trouvent dans le
dossier de la bibliothèque sous `imported/episode-images/<occurrence>/`
et font partie du miroir des médias de la [Sauvegarde](./BACKUP.md).

> **Planifier près de la diffusion.**  Quand le rythme de répétition
> d'une émission change, le calendrier recrée ses épisodes futurs,
> et leurs données d'épisode disparaissent avec eux.  (**Modifier
> l'épisode** pour un seul épisode les conserve.)  Saisissez titres et
> images pour les prochaines semaines plutôt que des mois à l'avance.

### Sections (chapitres sur cba.media)

Depuis le 2026-12-06 (après la migration de base de données 0091),
**Archiver en ligne** contient sous les champs le bloc **Sections
(chapitres sur cba.media)** : les titres musicaux et les parties
parlées de l'épisode avec leurs heures dans l'enregistrement.
cba.media les affiche comme chapitres de l'article.  Avec **Retirer la
musique protégée du téléchargement et du flux podcast**, cba.media
coupe en plus la musique protégée du fichier destiné au téléchargement
et au flux podcast ; le lecteur sur cba.media garde l'épisode entier.

* **Le lecteur** en haut lit l'enregistrement de l'épisode (affiché
  quand l'enregistrement est dans la bibliothèque ; la ligne à côté
  indique sa durée).
* Chaque section a un **début** et une **fin** dans l'enregistrement
  (minutes:secondes comme `12:34`, ou `1:02:34`, dixièmes permis), un
  **type** (*Musique* ou *Parole*), une **licence** et, en option, un
  **titre**, un **créateur** et une **description**.  Choisir le type
  règle la licence habituelle : *Tous droits réservés* pour la
  musique, la licence de l'émission pour la parole.
* **⏱** à côté d'une heure reprend la position du lecteur, **▶** lit
  la section depuis son début, **✕** la supprime (une section
  musicale de l'historique cesse seulement d'être un chapitre, voir
  plus bas).
* **Ajouter une section** en ajoute une d'une minute après la dernière
  section (ou à la position du lecteur).
* **Remplir depuis l'historique de diffusion** remplit la liste avec ce
  qui a été diffusé (voir ci-dessous).  Vérifiez les sections, puis
  **Sauvegarder**.
* **Sauvegarder** enregistre les sections avec les autres champs ;
  elles accompagnent le prochain envoi de l'enregistrement.
  Sauvegarder une liste vide signifie « n'envoyer aucune section ».
  **Oublier les sections enregistrées** les supprime ; l'envoi prend
  alors celles de l'historique de diffusion si l'émission est réglée
  ainsi (*Sections depuis l'historique de diffusion*, §3).
* Les animateurs de l'émission peuvent modifier les sections et cocher
  la case, comme les Admins et les Program Managers.

La ligne sous le titre indique ce qui accompagne l'envoi : les
sections enregistrées, celles de l'historique de diffusion, ou aucune.
Après l'envoi, elle indique combien ont été envoyées.  Dès lors, le
bloc est en lecture seule, car l'interface de la CBA ne peut pas
modifier un article ; modifiez les chapitres sur cba.media.

**Ce que donne l'historique de diffusion**

| Dans l'historique de diffusion | Section |
|---|---|
| Un fichier de la bibliothèque du type de piste *Music* | *Musique*, *Tous droits réservés*, avec le titre et le créateur du fichier.  Là où le titre suivant entre en fondu enchaîné, la section se termine où commence le suivant. |
| Jingles, informations, publicités, teasers et temps sans rien dans l'historique | Ensemble, à partir de 20 secondes : *Parole* sous la licence de l'émission. |
| DJ en direct, entrées ligne, webstreams, fichiers d'émission préproduits (type de piste *Show*), enregistrements, fichiers supprimés, fichiers sans type de piste | **Aucune section.**  L'historique ne sait pas ce qu'ils contiennent ; les déclarer comme parole affirmerait qu'ils ne contiennent aucune musique de tiers. |

L'historique ne correspond à l'enregistrement que si l'enregistrement
couvre toute l'émission (à 5 secondes près) ; sinon la boîte de
dialogue le signale et ne remplit rien.  Une émission en direct
diffusée par une entrée ligne ou une connexion DJ ne reçoit donc
aucune section de l'historique.  Saisissez-les à la main avec le
lecteur.

> **Retirer la musique protégée** ne coupe que la musique qui est une
> section.  La musique sans section reste dans le fichier coupé.  Ne
> cochez la case que si chaque morceau de musique de tiers est une
> section.  Les sections de parole sous la licence *Tous droits
> réservés* sont coupées aussi ; la boîte de dialogue avertit quand il
> y en a.

**Les sections musicales sont des entrées de l'historique de diffusion**

Depuis la migration de base de données 0093 (2026-12-06), les sections
musicales ne sont plus une copie : elles *sont* les entrées de
l'historique de diffusion (Playout History) à l'intérieur de
l'enregistrement.  Une ligne au-dessus de la liste le rappelle.  Ce que
vous modifiez dans la boîte de dialogue modifie l'historique, et ce qui
est modifié dans l'historique apparaît dans la boîte de dialogue.  Les
heures tiennent compte du **Début d'enregistrement** (Paramètres →
Machine locale).

* Chaque section musicale indique sa provenance : *fichier de la
  bibliothèque*, *saisi à la main*, *épisode précédent ou suivant* (un
  titre qui déborde sur cet enregistrement).
* Les **heures** se modifient pour les entrées de cet épisode.  Le
  **titre et l'auteur** seulement pour les entrées saisies à la main ;
  ceux d'un fichier de la bibliothèque se modifient dans la
  bibliothèque.  L'historique accepte 128 caractères pour le titre et
  pour l'auteur.
* **✕** sur une section musicale en fait *pas un chapitre* : elle
  devient grise et ne part pas sur cba.media, mais l'entrée reste dans
  l'historique.  **En refaire un chapitre** annule cela.  Un titre que
  le suivant recouvre presque entièrement (fondu enchaîné) devient
  gris lui aussi.
* Une nouvelle section de type *Musique* devient une nouvelle entrée de
  l'historique lorsque vous cliquez sur **Sauvegarder** - saisissez son
  titre ; elle ne doit pas se situer dans le futur.
* Les sections de parole, la licence et la description restent
  attachées à la section, comme avant.  **Remplir depuis l'historique
  de diffusion** ne remplace que les sections de parole ; la musique
  est déjà dans la liste.
* Si quelqu'un a modifié l'historique de l'épisode pendant que la boîte
  de dialogue était ouverte, **Sauvegarder** refuse et demande de la
  rouvrir.

Si l'enregistrement ne couvre pas toute l'émission, les heures de
l'historique ne lui correspondent pas : les sections restent libres
(non liées), comme décrit plus haut.

---

## 5. Archiver en ligne

Le bloc du bas de **Archiver en ligne** - **Archive en ligne
(cba.media)** - montre l'état de l'épisode sur cba.media.  Les Admins
et les Program Managers archivent d'ici, et depuis le 2026-12-06 les
animateurs de l'émission aussi (avant, les animateurs ne voyaient que
l'état).

1. Complétez ce que le bloc liste sous *Avant de pouvoir archiver cet
   épisode* - en général le compte CBA, le thème, la langue et la
   licence de l'émission.  Une description n'est pas obligatoire : sans
   description sur l'épisode ni sur l'émission, le nom de l'émission
   devient le texte de l'article.
2. Cliquez **Archiver en ligne maintenant** et choisissez le son :
   * **L'enregistrement de cet épisode** - la copie que
     [Enregistrement par émission](./RECORD_PER_SHOW.md) a mise dans la
     bibliothèque ;
   * **Un fichier de la bibliothèque** - recherche par titre ou auteur,
     p. ex. le fichier préproduit sans jingles (MP3, OGG et Opus
     seulement ; la CBA n'accepte pas le M4A).  Les animateurs ne
     trouvent que les fichiers qui leur appartiennent.
3. **Démarrer le Téléversement**.  Le service en arrière-plan
   (RASTATIME-WORKER) prend la tâche en charge en 15 secondes environ ;
   le bloc montre la progression puis le lien vers l'article.  Tant que
   des sections modifiées (§4) ne sont pas sauvegardées, la boîte de
   dialogue demande de les sauvegarder d'abord.

Le titre, l'accroche, la description, l'image, les sections et les
réglages de l'émission sont lus au début de l'envoi.  **Les
modifications après l'envoi se font sur cba.media** - l'interface de la
CBA ne permet ni de modifier ni de remplacer un article.

Les sections n'accompagnent que **l'enregistrement**, pas un autre
fichier de la bibliothèque : celles enregistrées ou, si personne n'en a
enregistré, celles de l'historique de diffusion lorsque l'émission a
*Sections depuis l'historique de diffusion* (§3).

| État | Signification, que faire |
|---|---|
| *En attente de l'envoi* | Ajouté ; le worker le démarre sous peu. |
| *Envoi vers cba.media : n %* | En cours, limité à la limite d'envoi (§2). |
| *Archivé sur cba.media comme article n* | Terminé ; le numéro mène à l'article. |
| *En attente d'une nouvelle tentative* | cba.media était injoignable ou occupé ; RASTATIME réessaie après 2, 5, 15, 30 minutes ... pendant 24 heures au plus. |
| *L'envoi a échoué : raison* | Données manquantes, ou cba.media a refusé (p. ex. mauvais mot de passe d'application, thème inconnu). Corrigez la cause et **Archiver en ligne maintenant** à nouveau. |
| *Impossible de savoir si l'article a été créé* | La connexion s'est coupée pendant l'envoi. L'article existe peut-être - vérifiez sur cba.media, puis **Lier un article existant** ou archivez à nouveau. RASTATIME ne répète jamais ce cas tout seul, pour qu'aucun épisode n'apparaisse deux fois. |

**Lier un article existant** sert pour un article déjà présent sur
cba.media - téléversé là-bas à la main, ou après un envoi *incertain*.
Saisissez son numéro (ou son adresse avec `?p=<numéro>`) et cliquez sur
le bouton : RASTATIME marque l'épisode comme archivé et n'envoie rien.
Un champ vide retire le lien.  L'icône d'aide à côté du bouton dit la
même chose.

> **Arrêter le worker** ne fait que suspendre les envois ; la diffusion
> n'est pas touchée.  Une tâche en cours est vérifiée après le
> redémarrage : si aucun octet n'était parti, elle recommence, sinon
> elle se termine comme *impossible de savoir*.

### Automatiquement

Si **Archiver automatiquement** est coché dans la section *Archivage*
de l'émission (§3), RASTATIME archive tout seul chaque nouvel épisode,
toujours avec l'enregistrement :

1. L'épisode se termine ; [l'enregistrement par émission](./RECORD_PER_SHOW.md)
   place l'enregistrement dans la bibliothèque en quelques secondes
   (l'émission doit enregistrer, et *Copy Show Recordings into Library*
   doit être activé sous Paramètres → Local Machine).
2. Après le délai d'attente (Paramètres → Archivage, 30 minutes par
   défaut), le service d'arrière-plan vérifie l'épisode et met l'envoi
   en file, avec la visibilité de l'émission.
3. S'il manque encore quelque chose (l'enregistrement, un thème ...),
   l'épisode attend et est revérifié toutes les cinq minutes,
   jusqu'à 24 heures.  Ensuite l'archivage abandonne ; la boîte de
   dialogue affiche *L'archivage automatique a abandonné* avec la
   raison.

Les sections accompagnent l'envoi comme lors d'un envoi à la main
(ci-dessus).

Jamais archivés automatiquement :

* les épisodes terminés **avant** que la case soit cochée - rien n'est
  rattrapé ; archivez les épisodes plus anciens à la main ;
* les rediffusions et les émissions dont le **type d'émission** compte comme
  rediffusion (Paramètres → Types d'émission ; jusqu'au 2026-11-16
  les émissions créées comme *Rediffusion d'une autre émission*) ;
* les épisodes avec **Ne pas archiver cet épisode automatiquement**
  (§4) ;
* les épisodes déjà archivés ou liés, ou dont quelqu'un a lancé l'envoi
  à la main - l'archivage automatique n'y touche pas ;
* les épisodes dont l'enregistrement couvre moins de la moitié de
  l'émission (p. ex. un enregistrement interrompu).

**Archiver en ligne** indique dans le bloc *Archive en ligne* ce que
l'archivage automatique prévoit pour l'épisode, p. ex. *Archivé
automatiquement à partir du 2026-11-10 14:30, dès qu'il ne manque plus
rien ci-dessous*.

Quand un envoi automatique échoue, reste incertain ou est abandonné, le
bandeau d'avertissement en haut de la page cite l'épisode pendant sept
jours, jusqu'à ce qu'il soit archivé à la main ou que son article soit
lié ; les Program Managers et les Admins y trouvent un lien vers
**Statistiques → État de l'archivage** (§7).

> **Non détecté :** un programme de remplacement diffusé à la place
> d'une émission en direct (l'animateur n'est pas venu) est archivé comme
> l'émission.  Activez l'archivage automatique pour les émissions qui
> fonctionnent de façon fiable ; si cela arrive, supprimez l'article sur
> cba.media.

---

## 6. Participants

**Statistiques → Participants** compte les participants par production
propre et par année (heure de la station) - les chiffres des
statistiques annuelles.  Seules les émissions avec **Production
propre** (Modifier l'émission → What) comptent.  Une émission dont la
case est décochée garde ses nombres mais est laissée de côté.

Depuis le 2026-11-07, le décompte suit les personnes, pas les épisodes :

* Les **Animateurs** (Hosts involved ; Modifier l'émission → What, juste
  sous **Production propre**) sont les personnes présentes dans chaque
  épisode.  Ils comptent **une fois par émission et par an**, quel que
  soit le nombre d'épisodes diffusés.
* Les **Noms des animateurs** (Host names ; depuis le 2026-11-24, juste sous **Production propre**) nomment ces animateurs.  Une personne dont le nom est saisi compte **une fois par an**, même si elle anime plusieurs émissions ; une émission avec des noms compte leur nombre, une émission sans noms ses *Animateurs*.
* Les **Invités** (Guests involved ; Compléments → Participants dans
  le calendrier) sont les invités d'un épisode.  Ils comptent **dans
  chaque épisode** et s'additionnent.
* **Participants** = animateurs + invités.

Exemple : une émission hebdomadaire avec 2 animateurs a été diffusée
40 fois ; trois épisodes avaient des invités (1, 2 et 1).
Participants : 2 + 4 = 6.

* **Année** - l'année en cours montre le décompte à ce jour.
* **Seulement les émissions sans valeur** - les productions propres
  diffusées qui n'ont pas encore d'*Animateurs*.  Traitez cette liste
  une fois ; mettez `0` pour les programmes automatisés ou relayés.
* **Télécharger le CSV** - le tableau et les totaux comme fichier de
  tableur.

Comptent les épisodes **diffusés** dans l'année (terminés, non
supprimés).  Les rediffusions de l'ancien type LibreTime sont exclues.
Les émissions dont le **type d'émission** compte comme rediffusion (depuis
le 2026-11-16 ; avant, celles configurées comme [répétition d'une autre
émission](./CALENDAR.md)) apparaissent avec la mention **Rediffusion** et
ne comptent rien : leurs personnes sont déjà comptées avec l'original.
Elles n'apparaissent jamais sous *Émissions sans valeur*.

| Colonne / total | Signification |
|---|---|
| **Productions propres diffusées** (total) | Productions propres avec au moins un épisode diffusé dans l'année, rediffusions comprises. |
| **Épisodes diffusés** | Épisodes de l'émission dans l'année. |
| **Animateurs** | Les animateurs de l'émission, une fois par an : le nombre de ses noms, ou son nombre si elle n'a pas de noms.  Le total compte chaque personne nommée une fois, plus les nombres des émissions sans noms. |
| **Noms des animateurs** | Les noms des animateurs de l'émission (depuis le 2026-11-24). |
| **Invités** | Les invités de tous les épisodes diffusés de l'émission additionnés. |
| **Participants** | Animateurs + invités ; le total est le chiffre pour les statistiques. |
| **Émissions sans valeur** (total) | Productions propres (sans rediffusions) sans *Animateurs* ; en orange tant qu'il y en a. |
| **Émissions sans noms** (total) | Productions propres qui comptent encore avec un nombre seulement - l'animateur d'une telle émission qui anime aussi une autre émission est compté deux fois. |

Une personne dont le nom est saisi compte une fois, quel que soit le nombre d'émissions qu'elle anime ; la page la liste sous **Animateurs dans plusieurs émissions (comptés une fois)** et indique ce que donnerait l'addition par émission.  Les émissions sans noms comptent toujours une fois par émission - RASTATIME ne peut pas savoir que deux d'entre elles partagent un animateur.  Un invité qui revient compte dans chaque épisode.  Les producteurs ne sont pas comptés.  Le CSV contient les noms et les personnes présentes dans plusieurs émissions.

**Noms des animateurs** (bouton sur la page, en anglais *Host Names*, depuis le 2026-11-24) liste chaque nom avec ses émissions.  **Edition** ouvre un formulaire : renommer le nom dans toutes les émissions ; **Même personne que** + **Fusionner** réunit deux orthographes d'une même personne (les émissions de la première reçoivent la seconde) ; **Supprimer** retire le nom de toutes les émissions - une émission qui n'a plus de noms n'a alors plus de valeur *Animateurs* et apparaît sous *Seulement les émissions sans valeur*.  Deux personnes différentes portant le même nom se distinguent dans le nom, par exemple "Alex Example (B)".

Les Program Managers et les Admins ouvrent cette page.

---

## 7. État de l'archivage

**Statistiques → État de l'archivage** (depuis le 2026-11-04, en anglais
Analytics → Archive Status) montre sur une seule page si les épisodes
arrivent sur cba.media.  Les Program Managers et les Admins l'ouvrent ;
le bandeau d'avertissement y renvoie.

* **En cours et en attente** - l'envoi en cours (la part envoyée, mise à
  jour toutes les quelques secondes) et ceux en attente : du service
  d'arrière-plan, ou d'une nouvelle tentative après un problème de
  connexion (heure et raison).  **Annuler** arrête un envoi en attente.
  Un envoi en cours ne peut pas être annulé - il appartient au service
  d'arrière-plan jusqu'à sa fin.
* **À venir (archivage automatique)** - les épisodes des émissions avec
  *Archiver automatiquement* des 7 prochains jours et ceux déjà diffusés
  mais pas encore en file d'attente, avec leur échéance :

  | Statut | Signification |
  |---|---|
  | *Pas encore diffusé - prévu ...* | L'épisode est encore à venir. |
  | *Diffusé - prévu ...* | Le délai d'attente (Paramètres → Archivage) court. |
  | *Prévu - ajouté à la prochaine vérification* | Rien ne manque ; le service d'arrière-plan l'ajoute dans les cinq minutes. |
  | *En attente, au plus tard jusqu'à ...* | Quelque chose manque (colonne **Manque**) ; ensuite l'archivage automatique abandonne. |
  | *Pas d'archivage automatique : ...* | *Ne pas archiver cet épisode automatiquement* est coché. |

  Avant la diffusion, **Manque** indique déjà ce qui manque à l'émission
  (compte CBA, thème, langue, licence) - le temps de compléter
  l'émission.
* **Problèmes (30 derniers jours)** - envois manuels ou automatiques
  échoués, restés incertains ou abandonnés, tant que l'épisode n'a pas
  d'article.  **Archiver à nouveau** remet le même audio en file
  d'attente (l'enregistrement, si ce fichier a disparu).  Après un envoi
  *incertain*, la page demande d'abord confirmation, car l'article
  existe peut-être : vérifiez sur cba.media et utilisez **Lier un
  article…** (numéro ou adresse) s'il y est.  La ligne disparaît dès que
  l'épisode est archivé ou lié.
* **Historique** - chaque envoi avec heure, émission, épisode, qui l'a
  lancé (*Automatique* ou le login), statut, lien vers l'article, audio,
  taille, durée et remarque.  Filtre par année, mois, statut, lancé par
  et nom de l'émission ; **Télécharger le CSV** prend toute la liste
  filtrée (la page affiche les 500 plus récents).

Depuis le 2026-11-24, la note d'un envoi terminé indique aussi à qui
le lien a été envoyé par e-mail, ou pourquoi pas (*Lien par e-mail*,
§2) ; le CSV l'a dans la colonne *E-mail du lien*.

La page se recharge d'elle-même quand un envoi commence ou se termine.

---

## 8. Questions fréquentes

### « Archiver en ligne maintenant manque. »

Le bouton apparaît pour les Admins et les Program Managers, et
seulement tant que l'épisode n'est ni archivé ni en attente d'envoi.

### « Tester la connexion signale que le nom d'utilisateur ou le mot de passe est refusé. »

Utilisez le *mot de passe d'application* du profil sur cba.media, pas
le mot de passe de connexion ; les espaces qu'il contient n'ont pas
d'importance.  Vérifiez le nom d'utilisateur.

### « Le thème est un champ numérique, pas une liste. »

Le service en arrière-plan récupère la liste des thèmes une fois par
jour.  Après une nouvelle installation ou avant que RASTATIME-WORKER
n'ait tourné, le champ prend le numéro.

### « Les commentaires sur cba.media ? »

L'interface de téléversement de la CBA n'a pas de réglage pour cela ;
le réglage par défaut de l'utilisateur CBA s'applique.

### « J'ai choisi un producteur, mais l'émission n'apparaît pas dans la vue. »

La vue ne liste que les émissions **diffusées** dans l'année choisie.
Une nouvelle émission apparaît dès que son premier épisode est terminé.

### « La section Archivage est grisée. »

Dans **Modifier l'épisode**, elle est en lecture seule - la section
appartient à l'émission entière ; pour un épisode, utilisez **Archiver
en ligne**.  Elle est aussi grisée si vous n'êtes ni Program Manager ni
Admin.

### « Un épisode n'a pas été archivé automatiquement. »

Ouvrez **Archiver en ligne** : le bloc *Archive en ligne* indique
pourquoi - l'interrupteur est désactivé, *Ne pas archiver
automatiquement* est coché, l'épisode s'est terminé avant l'activation,
il attend encore quelque chose, ou l'archivage a abandonné et pourquoi.
Archivez-le à la main depuis là.  **Statistiques → État de
l'archivage** (§7) liste tous ces épisodes d'un coup.

### « Remplir depuis l'historique de diffusion ne trouve aucune section. »

La boîte de dialogue indique pourquoi : il n'y a pas d'enregistrement
dans la bibliothèque, l'enregistrement ne couvre pas toute l'émission,
ou l'émission a été diffusée en direct, depuis une entrée ligne, un
webstream ou un seul fichier préproduit - des parties dont
l'historique ne sait rien (§4, *Ce que donne l'historique de
diffusion*).  Saisissez les sections à la main avec le lecteur.  Le
message *l'API n'a pas répondu* signifie que le service RASTATIME-API
n'est pas joignable ; réessayez plus tard.

### « Sauvegarder indique que l'historique de diffusion a été modifié entre-temps. »

Les sections musicales sont des entrées de l'historique de diffusion
(§4).  Pendant que la boîte de dialogue était ouverte, quelqu'un en a
modifié ou supprimé une dans Playout History, ou le **Début
d'enregistrement** a été modifié.  Fermez la boîte de dialogue,
rouvrez-la et refaites votre modification ; rien n'a été enregistré.

### « Où sont Équipe de rédaction et Comptes CBA ? »

Depuis le 2026-11-03, les deux se trouvent sur une seule page,
**Paramètres → Archivage** : les producteurs en haut (jusqu'au
2026-11-04 *Équipes de rédaction*), les
comptes CBA avec la limite d'envoi et le délai d'attente en dessous
(Admins seulement).

---

## Pour aller plus loin

* [Calendrier](./CALENDAR.md) - le formulaire de l'émission et le menu
  contextuel.
* [Enregistrement par émission](./RECORD_PER_SHOW.md) - l'enregistrement
  qui devient le son de l'épisode.
* [Analytics](./ANALYTICS.md) - les autres pages de statistiques.
* [Paramètres](./SETTINGS.md) - chaque page du menu Paramètres.
