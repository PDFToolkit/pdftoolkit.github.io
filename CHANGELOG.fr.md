# Historique de la documentation

[English](CHANGELOG.md) · [Français](CHANGELOG.fr.md)

## [0.21.0] - 2026-12-12

- Sélectionner PDF vers HTML 0.10.0, Reader 0.8.2 et Codecs 0.1.2, et publier leurs guides français/anglais et leur API depuis les sources publiées exactes. Une image illisible garde désormais un substitut de mêmes dimensions et un diagnostic qui en donne la raison, au lieu d’arrêter la conversion de son document. Un JPEG que les navigateurs affichent comme le PDF le définit est conservé sans être décodé, y compris les fichiers progressifs dont le segment Adobe porte des octets d’application et ceux que seul un profil ICC embarqué ou un bloc Exif distinguait, recopiés sans eux.
- Sélectionner la démo 0.4.5, reconstruite avec ces versions. Décrire en français et en anglais ce que deviennent les images d’un fichier importé et les limites de la démo : un JPEG conservé n’est pas décodé, les images décodées sont imputées à un budget de 300 000 instructions de source, et la limite de 30 secondes arrête toujours toute la conversion.
- Préserver les onze exemples de la galerie et toutes les autres sélections de paquets.

## [0.20.1] - 2026-12-09

- Sélectionner la démo 0.4.4. Quand un import ne peut pas démarrer parce qu’une capacité du navigateur manque à la page, son message nomme désormais cette capacité ; seule une page sans contexte sécurisé est invitée à utiliser HTTPS ou localhost. Les onze exemples de la galerie, les paquets du moteur et toutes les autres sélections de paquets sont préservés.
- Expliquer en français et en anglais pourquoi WebAssembly peut être absent d’une page dans un navigateur qui le prend en charge : la préférence Firefox `javascript.options.wasm`, ou la permission `wasm` de NoScript. Les deux donnent le même rapport local, et la démo ne contourne aucune de ces restrictions.
- Préciser que le rapport reçu de l’environnement Firefox 157 est reproduit dans de vrais moteurs lancés avec WebAssembly désactivé, sans exécuter NoScript lui-même ; sa cause dans cet environnement reste à confirmer.

## [0.20.0] - 2026-12-04

- Sélectionner HTML vers PDF 0.6.0 et publier sa couverture des polices et de la mise en forme du texte en français et anglais depuis la source exacte publiée.
- Ajouter le témoin des polices de trois pages et celui de la mise en forme du texte de deux pages : la galerie native compte huit exemples et seize pages PDF, avec les routes existantes préservées.
- Générer les deux exemples avec les scripts du module ; conserver les rapports PDF/navigateurs indépendants complets, le catalogue de fontes explicite et les captures navigateur. Vérifier les empreintes des sources, fontes, PDF et pages rendues, les inventaires complets des contrôles et les différences navigateur effectivement testées.
- Tester les étiquettes de fonte altérées, les contrôles incomplets, les captures manquantes et les aperçus modifiés ; rendre les deux nouveaux panneaux CSS1 et tous leurs téléchargements accessibles en français et anglais.
- Préserver les autres sélections de packages et la version de la démo. Le registre reste explicite : 55 entrées partielles et 7 non prises en charge, sans annonce de conformité CSS1 complète ou de certification PDF.
- Résoudre les liens internes à une page depuis ses vrais titres localisés, y compris les fragments français accentués, en conservant les identifiants et alias publiés.
- Épingler la construction documentaire sur l’image Ubuntu 24.04 qualifiée, en conservant les contrôles natifs obligatoires des codecs d’image de Reader lorsque des distributions plus récentes omettent le filtre public JPEG 2000 de Ghostscript.


## [0.19.0] - 2026-11-09

- Sélectionner HTML vers PDF 0.4.0 et publier ses guides FR/EN sur les espacements et retraits de première ligne depuis la source publiée exacte.
- Ajouter un sixième exemple natif avec trois pages PDF, accents combinants Unicode, espacements signés et continuation de paragraphe. Conserver tous les exemples et routes, avec des ancres distinctes dans le guide CSS1.
- Exécuter les mesures Chromium/Firefox indépendantes et l’oracle PDF du module. Publier sources HTML/PHP, reçu de génération, validation PDF et mesures navigateur ; relier chaque aperçu au rendu natif validé.
- Tester preuves incomplètes ou modifiées, cartes bilingues, panneaux distincts et identité des trois pages. Conserver limites explicites de shaping/placement et registre à 52 entrées partielles / 10 absentes, sans annoncer CSS1 complet, PDF/A ou PDF/UA.
- Conserver les autres packages sélectionnés et la version existante de la démo navigateur.

## [0.18.0] - 2026-11-09

- Ajouter un cinquième exemple HTML vers PDF natif : la source historique W3C `test5526c.htm` inchangée, son PDF d’une page et son aperçu natif dans un second panneau du guide CSS1. Conserver les quatre exemples et routes existants.
- Exécuter son générateur dédié et son oracle PDF indépendant, publier les empreintes source/PDF et les reçus de génération/validation téléchargeables, et contrôler leurs identités dans les deux langues.
- Sélectionner HTML vers PDF 0.3.1 publié et mettre à jour sa documentation avec flottants bornés, instantanés statiques de boutons radio explicites et bilan CSS1 : 49 entrées partielles et 13 non prises en charge, sans annonce de conformité complète.
- Sélectionner la démo 0.4.3 publiée avec un véritable contrôle de démarrage WebAssembly/JSPI et un repli Asyncify lorsque JSPI ne peut pas s’exécuter. Conserver les onze exemples de galerie et reconstruire le runtime depuis les versions de maintenance sélectionnées.
- Expliquer le rapport local de démarrage en français et en anglais : étape/code stables, moteur choisi et indicateurs de disponibilité côté page, sans données PDF ni envoi automatique. Distinguer le délai de démarrage du traitement PDF et conserver la limite explicite concernant l’environnement Firefox 157 non confirmé.
- Sélectionner les versions de maintenance core 0.12.4, Images 0.2.3, OpenType 0.4.1, Codecs 0.1.1, PDF vers HTML 0.8.4 et HTML vers PDF 0.3.1, dont les locks de développement utilisent `symfony/filesystem` 7.4.23 corrigé. Conserver Reader 0.8.1, Fonts 0.2.1 et les API publiques existantes ; chaque environnement de validation conserve son propre lock publié.

## [0.17.1] - 2026-11-02

- Sélectionner HTML vers PDF 0.2.2 et publier sa documentation FR/EN révisée, qui décrit directement les comportements et limites du module.
- Conserver les limites explicites de couverture CSS1/CSS2, PDF/UA et PDF/A, tous les exemples et toutes les routes existantes.

## [0.17.0] - 2026-11-02

- Sélectionner la démo 0.4.1 avec ses dépendances d’exécution canoniques ; conserver les onze cas d’inspection/conversion et les validations natives/WebAssembly.
- Sélectionner le core 0.12.3, Reader 0.8.1, Images 0.2.2, Fonts 0.2.1 et PDF vers HTML 0.8.3 depuis leurs versions canoniques publiées ; conserver les dépendances d’exécution verrouillées séparément par chaque consommateur.
- Utiliser `pdftoolkit/pdf` comme nom canonique du core à partir de 0.12.2 dans les guides d’installation, la provenance API et la validation des sources sélectionnées. Préserver les identités des consommateurs historiques, refuser les installations ambiguës et conserver les routes API et de compatibilité.
- Sélectionner HTML vers PDF 0.2.1 et documenter FR/EN ses côtés de bordure CSS1 indépendants, la validation des déclarations et les imports de feuilles explicitement fournies. Garder les limites de couverture CSS1 visibles.
- Ajouter un quatrième exemple généré montrant les huit styles peints, des côtés asymétriques et les couleurs calculées, avec le vrai PDF, toutes ses pages rendues, les sources HTML inertes et PHP, et leurs empreintes.
- Exiger les quatre exemples dans le reçu de génération ; vérifier galerie bilingue, navigation, sources téléchargeables et aperçus uniques en conservant les routes existantes et les frontières indépendantes des packages.

## [0.16.0] - 2026-11-02

- Intégrer le huitième package publié, HTML vers PDF 0.1.0, avec son API, ses guides FR/EN et ses dépendances de validation distinctes. Préserver les versions et locks des autres packages.
- Publier les vrais PDF de facture, catalogue et document multipage, avec chaque page rendue, le générateur et les sources HTML inertes dont les empreintes sont vérifiées.
- Exécuter les validations indépendantes qpdf/pypdf/Poppler dans le build et conserver les preuves. Documenter limites explicites, ressources fournies par l’application et progression CSS1 puis CSS2.0/2.1 et modules ultérieurs, sans annoncer de conformité complète ni certification PDF/UA ou PDF/A.


## [0.15.0] - 2026-11-02

- Publier le guide et l’API d’inspection source de Reader 0.8.0 : arbre des balises original, propriétés PDF typées, pages et références d’objets, correspondances de rôles des espaces de noms et métadonnées des fichiers associés, avec budgets explicites et flux opaques.
- Sélectionner HTML 0.8.2 et la démo 0.4.0. Ajouter l’onglet bilingue Structure PDF, les téléchargements JSON liés aux octets source exacts et la conservation de l’inspection et du PDF après erreur, annulation ou expiration de la conversion HTML.
- Vérifier les octets, le schéma et l’identité du PDF source de chaque nouveau snapshot ; exiger une provenance Reader identique dans les manifestes de galerie, d’application et du moteur navigateur. Conserver la prise en charge des anciens manifestes de démo.
- Exécuter l’oracle d’inspection indépendant pypdf/qpdf dans le build complet du site. Garder les valeurs source inertes dans l’interface et distinguer inspection en lecture seule, dérivation HTML, édition PDF et validation de conformité.
- Sélectionner Reader 0.8.0 documenté dans le vendor HTML publié ; conserver le core 0.12.1 et son lock de développement Reader 0.7.0 publié, sans republier les packages inchangés.

## [0.14.0] - 2026-11-02

- Sélectionner HTML 0.8.1 pour conserver les liens vers les feuilles de style filtrées associées aux éléments de structure, avec les règles strictes de contenu Supplement et les permissions distinctes de script/réseau.
- Sélectionner HTML 0.8 et la démo 0.3 publiés avec leurs identités source exactes. Documenter FR/EN la capacité distincte pour les feuilles de style embarquées, l’interopérabilité explicite du catalogue LaTeX, les déclarations CSS de repli et les corrections de présentation des listes.
- Présenter la démo par un parcours court pour débuter. Garder le HTML original comme vue source par défaut et proposer une mise en forme visuelle optionnelle sans modifier les espaces MathML, copies ni téléchargements. Rendre résultats et PDF sources plus faciles à trouver.
- Ajouter l’exemple réel de structure MathML LuaLaTeX, sa source TeX et sa provenance reproductible aux dix exemples existants. Vérifier l’identité PHP natif/WebAssembly et la géométrie mathématique dans Chromium et Firefox.
- Relier directement le PDF de dérivation chez l’éditeur tout en conservant la source archivée et son empreinte. Inclure les oracles navigateur CSS associées et MathML réel dans le build complet du site et préserver les routes de compatibilité.

## [0.13.0] - 2026-10-29

- Préserver les anciennes adresses API HTML `InlineFaxBits` et `InlineFaxCodes` dans les deux langues en les redirigeant vers leurs implémentations partagées Reader, avec les fragments de membres existants.

- Sélectionner Images 0.2.1 depuis son checkout publié indépendant, avec son guide d’architecture français/anglais harmonisé. Conserver distinctes les dépendances verrouillées des exemples du core et des oracles de modules.

- Sélectionner core 0.12.1, Reader 0.7, Images 0.2, Fonts 0.2, OpenType 0.4,
  HTML 0.7 et Codecs indépendant 0.1 publiés, aux commits exacts de leurs tags
  annotés. Construire les sept inventaires API et guides depuis ces sources.
- Documenter le décodage natif prioritaire et l’utilisation automatique de la
  bibliothèque PHP optionnelle, avec commande d’installation, limites de
  ressources et profils pris en charge. Actualiser les guides FR/EN EC3,
  pages/actions, import natif, images, fontes/OpenType et migration du core
  avec les preuves correspondantes.
- Intégrer la démo 0.2.1 publiée et dix exemples reproductibles, dont JPEG,
  JPEG 2000 et JBIG2 dans des Workers PHP/WebAssembly locaux. Conserver les
  quatre identités des packages embarqués, PDF originaux, ressources et licences.
  Amener les cadres de résultat hors écran dans la zone visible avant les contrôles
  des widgets Chromium/Firefox, avec les mêmes limites de temps/mémoire et assertions
  sur les pixels.
- Compléter le build par les oracles indépendants Reader/Codecs/images/fontes,
  les outils JPEG 2000 et Poppler épinglés, les échantillons compactés/16 bits et
  les témoins couleur/alpha/ICC sous Chromium/Firefox. Distinguer preuves
  normatives, limites connues des oracles et comparaisons entre décodeurs.
- Valider navigation bilingue, provenance API/source, téléchargements, aperçus
  PDF, démo intégrée et anciennes adresses de compatibilité avant de publier
  la documentation avec sa version indépendante.

## [0.12.0] - 2026-10-28

- Intégrer la démo PDF vers HTML publiée indépendamment et sept exemples reproductibles, en conservant les versions des packages PHP. Sélectionner la démo par son propre tag annoté et son commit source exact.
- Ajouter les captures comparées du PDF source et du HTML dérivé directement aux guides anglais/français de présentation, graphiques et signatures, avec liens vers les exemples interactifs, PDF et code PHP. Consigner la provenance réelle des captures Chromium.
- Convertir les PDF locaux dans un Worker PHP/WASM borné, avec des ressources inventoriées et servies localement. Conserver les documents importés dans la mémoire du navigateur, isoler les aperçus et autoriser uniquement le script de bibliothèque adressé par contenu de l’exemple de réinitialisation vérifié, via son hash CSP exact.
- Vérifier les ressources et hashes du runtime, ses deux variantes navigateur, la navigation bilingue, les comparaisons des guides et les comportements Chromium/Firefox, en complément des contrôles complets API, PDF, liens et compatibilité des anciennes adresses.

## [0.11.0] - 2026-10-28

- Sélectionner PDF vers HTML 0.6.0 publié au commit exact de son tag annoté, en conservant les versions indépendantes du core, Reader, images/fontes et OpenType.
- Publier le guide complet des signatures anglais/français, le registre des clauses actualisé et l’exemple exécutable à certificat explicite. Expliquer le rendu des apparences, les corrections de contenu/formulaire/attributs et la distinction entre intégrité, confiance et permissions des changements ultérieurs.
- Exécuter les oracles indépendants d’apparences et de signatures dans la construction documentaire complète ; conserver les preuves PHP et navigateur dans la qualification du package HTML. Vérifier toutes les pages API, routes, liens source, aperçus PDF et adresses de compatibilité.

## [0.10.1] - 2026-10-28

- Sélectionner PDF vers HTML 0.5.1 publié au commit exact de son tag annoté et actualiser les installations, packages, tutoriels et liens source anglais/français.
- Publier le guide corrigé du placement MathML : les déclarations display dérivées de Layout préservent la mise en forme mathématique native ; Placement Block sur la racine utilise `math[display="block"]`, en conservant la priorité du CSS explicite et du display MathML de l’auteur.
- Relier les preuves par clause et la procédure Chromium/Firefox du module, sans assimiler les cas de placement vérifiés à une conformité générale du rendu ou de l’accessibilité. Conserver les autres versions sélectionnées et toutes les anciennes routes et téléchargements.

## [0.10.0] - 2026-10-15

- Sélectionner core 0.11.0, Reader 0.6.0, images/fontes 0.1.12, HTML 0.5.0 et OpenType indépendant 0.3.0 publiés, aux commits exacts des tags annotés.
- Actualiser les guides anglais/français de révisions protégées, authentification, EC3, polices et migration. Ajouter les guides Reader historique physique/politique structurelle et huit guides OpenType axes/métadonnées/métriques/contours à la navigation et aux contrôles de routes.
- Exécuter les oracles indépendants Reader historique et UR3 chiffré dans le build complet, avec les validations mises à jour des signatures, certificats, HTML et rendus. Conserver les mécanismes hors périmètre et limites des outils indépendants.
- Distinguer provenance documentaire et packages ; conserver chaque ancienne route et téléchargement binaire avec le build de compatibilité.

## [0.9.2] - 2026-10-15

- Sélectionner les versions publiées core 0.10.0, Reader 0.5.1, modules
  images/fontes 0.1.11 et PDF vers HTML 0.4.2 ; conserver OpenType 0.2.0
  indépendant et les commits de source exacts.
- Ajouter le guide bilingue des révisions protégées et le tutoriel 37 depuis
  le véritable exemple `protected-form-fill.php` : remplissage Tx/Ch/Btn borné,
  verrous FieldMDP historiques, remplacement isolé de Tx, annotations P3 listées
  et contrôles explicites d’autorité/sauvegarde UR3 par opération. Préserver les
  limites modèles, texte enrichi, chaînes externes, nouvelles ressources et PKI.
- Exécuter l’oracle indépendant des permissions incrémentales dans chaque build
  complet ; conserver preuves CMS/pixels et divergences de politique pyHanko
  dans les rapports privés sans en déduire conformité générale ni confiance.
- Sélectionner un seul Reader installé par version et commits source/dist
  exacts du lock et de l’installation, avec préférence core et repli HTML pour
  les anciens pins. Réutiliser cette source pour API, guides, tutoriel et oracles.
  Vérifier HTML séparément contre son lock inchangé core 0.9.1/Reader 0.5.0 ;
  consigner les deux provenances réelles sans réécrire les locks publiés.

## [0.9.1] - 2026-10-15

- Documenter le lecteur 0.5.0 et PDF vers HTML 0.4.1 depuis leurs commits publiés,
  en conservant les sélections indépendantes du core, des images/fontes et d'OpenType.
- Publier le guide d'authentification par clé publique du lecteur en anglais et
  français, avec navigation, routes obligatoires et liens de langue réciproques.
- Expliquer Adobe.PubSec s3/s4/s5, les clés indépendantes des filtres, l'accès EFOpen
  différé, les permissions destinataire authentifiées et le MAC DefaultCryptFilter.
  Corriger les limites obsolètes MAC source/clé publique tout en conservant les
  frontières de confiance des signatures, réparation, rendu et application des droits.
- Exécuter l'oracle indépendant CMS/clés/MAC du lecteur, quatre cas d'alias
  physiques/métadonnées, deux cas EFF implicites et les six sources de l'oracle
  HTML de clé publique pendant le build complet. Garder credentials générés et
  PDF hostiles privés à la validation.
- Préserver les instructions de dépendances d'intégrité source verrouillées dans
  les deux guides de build et installer explicitement les dépendances hashées
  des oracles du lecteur sélectionné.

## [0.9.0] - 2026-10-15

- Documenter les versions publiées du core 0.9.1, du lecteur 0.4.1, des modules
  images/fontes 0.1.10, d’OpenType indépendant 0.2.0 et de PDF vers HTML 0.4.0
  depuis leurs commits exacts ; actualiser les installations dans les deux langues.

- Expliquer la préparation ordonnée des valeurs de codes-barres, la compression
  globale avant répartition, l'association exacte aux PMD et les apparences
  natives sur tout le widget. Conserver la capacité d'encodage explicite, les
  budgets, la frontière de l'oracle à image de test et l'ambiguïté Adobe du widget unique.
- Documenter appartenance/réponses/popups des annotations effectives, cibles
  d'actions distantes et contrôles des mesures rectilignes ; séparer les 84 tests
  et 132 assertions des 197 règles intrinsèques et de la couverture normative incomplète.
- Expliquer `AP` natif obligatoire en PDF 2.0, les exceptions de point et de
  sous-type, les apparences normales Form/états et le cas licite d'un `AS` sans état correspondant.
  Ajouter les revues EC3 exactes approuvées #22/#124 aux quatre précédentes et
  exécuter l'oracle indépendant huit PDF/onze refus/28 pixels pendant la construction.
  Conserver l'interdiction d'AP de Projection lorsqu'une dimension du rectangle est nulle.
- Expliquer l'inspection des véritables glyphes Type 3 natifs sélectionnés, les
  modes 3/7, les différences Poppler indépendantes et les constats contextuels
  de dépréciation WTPDF. Distinguer recommandations, erreurs et preuves opaques/de contexte en attente.
- Ajouter le guide bilingue du MAC PDF source à la navigation du lecteur et aux
  routes obligatoires. Décrire couverture exacte du fichier courant, politique
  d'intégrité requise, composition immuable, limites de cadrage et frontière signature/PKI.
- Expliquer valeurs nulles optionnelles et chaînes physiques bornées de
  références indirectes, avec restrictions des flux d'objets et maintien du
  caractère direct des valeurs de sécurité non nulles.
- Documenter la conservation des identités terminales Encrypt/Root/Metadata et
  des credentials inchangés dans le lecteur 0.4.1 ; exécuter ses onze cas de
  métadonnées, dont quatre alias chiffrés indépendants et les limites des lecteurs de haut niveau.
- Mettre à jour le tutoriel 35 pour l'intégrité MAC source exigée et la migration
  `AuthenticationProvider` 0.4 : politique effective en argument et retour d'un
  `ReadDocument` authentifié, avec contrôle commun source/permissions avant adaptation.
  Exécuter l'oracle MAC/HTML5 indépendant et l'exemple authentifié complet.
- Exécuter les oracles indépendants des codes-barres, usages Type 3 et MAC source
  pendant la construction complète de la documentation, avec résultats privés au build.

## [0.8.0] - 2026-10-15

- Documenter le core 0.8.1, le lecteur 0.3.1, les modules images/fontes 0.1.9,
  OpenType indépendant 0.2.0 et PDF vers HTML 0.3.2 dans les deux langues.
- Ajouter un guide des audits de source avec les 197 règles de dictionnaires
  exécutables, quatre revues EC3 exactes, le placement corrigé des apparences et
  le classement de 65 errata Adobe. Préserver différences d'édition et mécanismes incomplets.
- Ajouter le tutoriel 36 avec le véritable exemple de caviardisation conservatrice,
  ses deux pages PDF, la destruction dans un nouveau fichier, les ressources
  partagées et les frontières des entrées refusées.
  Expliquer bornes transformées, dépendances transitives des masques, métadonnées
  de fontes, types/contextes et budgets des arêtes vérifiés par des lecteurs indépendants.
- Expliquer la provenance native du core 0.8.1, les signatures historiques
  vérifiées, la garde du delta complet et les opérations bornées de signature,
  DSS et horodatage. Garder UR, changements généraux de formulaire/annotation et
  confiance PKI hors de ces opérations prouvées. Documenter le domaine des fontes
  du caviardage et le refus des données CID inutilisées sur les polices simples,
  en préservant les identifiants CID légitimes.
- Exposer l'authentification lecteur/HTML et le positionnement/variations OpenType
  dans les menus ; expliquer permissions vérifiées et domaines de fontes/composition incomplets.
- Expliquer les métadonnées claires limitées au catalogue, EFF indirect,
  les clés V4 fixes et Identity réservé du lecteur 0.3.1 avec sept cas d'oracle supplémentaires.
- Documenter la comparaison XML native optionnelle WTPDF et son parseur borné.
- Exécuter les oracles des liens EC3, de caviardisation destructive et
  d'authentification HTML native pendant la construction complète, en séparant
  les sorties de validation privées des ressources de tutoriels publiées.

## [0.7.0] - 2026-10-15

- Documenter PDF-to-HTML 0.2.1 et le lecteur PDF 0.2.3 depuis leurs tags publiés
  et commits exacts ; conserver les versions du core, des images, des fontes
  et d'OpenType qui n'ont pas changé.
- Publier sept guides de dérivation HTML en anglais et en français, dont un
  registre clause par clause de Deriving HTML 1.2, la construction des politiques
  et l'export graphique avec un moteur de rendu fourni par l'application.
- Enrichir le tutoriel 35 avec des exemples exécutables d'export de figure et
  de remise à zéro des champs, les frontières source/runtime explicites et
  le véritable résultat HTML sémantique.
- Exécuter les contrôles indépendants du module sur les glyphes, images inline,
  CCITT, graphiques, HTML5 et le runtime Node pendant la construction du site.
  Préserver les octets originaux, la provenance des packages, chaque téléchargement
  public et les anciennes adresses.
- Aligner commandes d'installation, liens API et instructions de contribution
  dans les deux langues sur les versions sélectionnées.
- Expliquer le clipping, la transparence et les viewports en coordonnées page
  des Form/OBJR racines, vérifiés par des programmes PDF et pixels Poppler indépendants.

## [0.5.1] - 2026-10-14

- Documenter le core 0.7.1 et le lecteur PDF 0.1.9 depuis leurs sources publiées ;
  conserver les modules images/fontes 0.1.8 et OpenType indépendant 0.1.0.
- Lire les dix-huit PDF de référence originaux depuis le dossier
  `resources/reference-documents/` du core, avec leurs noms et octets vérifiés.
- Actualiser guides anglais/français, tutoriels, provenance API et liens vers
  le dépôt en préservant chaque URL publique de téléchargement et ancre de page.

## [0.5.0] - 2026-10-14

- Documenter le core 0.7.0 et les modules PDF 0.1.8 à partir de leurs tags publiés ;
  conserver OpenType 0.1.0 indépendant et la provenance propre à la documentation.
- Publier les guides anglais/français du bundle PDF 2.0 à onze sources, de ses
  objets, algorithmes, preuves de validation et limites explicites de conformité.
- Étendre les fiches API et la recherche à l’inventaire des dictionnaires de base,
  avec clés variables et extraits normatifs originaux en anglais. Distinguer
  les résumés du projet traduits et les états d’approbation des corrections.
- Ajouter des tutoriels exécutables avec aperçus PDF réels pour XMP/déclarations,
  enveloppes chiffrées, espaces de noms, signatures modernes et horodatages/DSS.
- Étendre le parcours bilingue à 34 tutoriels avec mesures géospatiales et
  destinations de structure ; expliquer les métriques explicites des polices PDF2.
- Relier la revue WTPDF par clause et vérifier identité de source, frontières
  d’exécution déclarées et chemins de preuve à chaque construction documentaire.
- Exécuter les oracles indépendants de métadonnées, AES-GCM/CMS/MAC, horodatages
  historiques et structure ; vérifier l’identité des octets des originaux liés.
- Actualiser installation, prérequis, architecture, revue de sécurité, frontières
  des packages, README et navigation tout en préservant les URL existantes.

## [0.4.0] - 2026-10-14

- Ajouter OpenType 0.1.0 indépendant à côté du core et des convertisseurs PDF :
  source publiée exacte, composants d'API, navigation et guides anglais/français complets.
- Expliquer les correspondances Unicode, métriques, ligatures, petites capitales,
  variantes et construction directe, avec la couverture et les mécanismes restants.
- Documenter le core 0.6.2 et relier l'original ISO 32000-2:2020 EC3 inchangé dans
  son dépôt public. Indiquer l'accès sponsorisé de la PDF Association et vérifier les octets.
- Garder les modules PDF optionnels en 0.1.7 ; préserver routes, aperçus,
  téléchargements et alias. OpenType n'ajoute aucune dépendance de production au core.

## [0.3.0] - 2026-10-14

- Documenter le core 0.6.1 et les modules optionnels 0.1.7 depuis leurs versions
  publiées ; conserver séparément les commits de packages et la provenance du site.
- Ajouter le guide PDF 2.0 et le tutoriel 27 intégralement en anglais/français,
  avec PDF réel, rendu de police incorporée, noms F/UF Unicode et octets CSV.
- Expliquer les associations AF, le contenu MCAF nommé corrigé, les faits figés
  lors de l’émission native, les ressources des Form PDF 2.0 et la validation
  bornée des dates sources. Distinguer le texte UTF-8 et les codes de police/CID.
- Ajouter des fiches API et recherches propres au pilote ISO 32000-2 ; un numéro
  de tableau n’associe plus une source ISO1 aux définitions ISO2 ou au MCAF natif.
- Conserver la provenance de la source EC3 privée par ses métadonnées et pages
  physiques, sans publier son PDF personnalisé ni créer un téléchargement invalide.
- Distinguer Completed approuvé par ISO d’Accepted approuvé par le TWG,
  les fonctionnalités introduites/dépréciées/interdites, le refus R5 et les
  permissions CMS PDF 2.0 ; garder catalogue complet, R6 et autres mécanismes en attente.
- Préserver les 26 leçons existantes, PDF de référence, téléchargements, langues
  et adresses historiques. Vérifier structure bilingue, régressions de provenance
  et exemple réel avec l’oracle PDF 2.0 indépendant.

## [0.2.0] - 2026-10-14

- Publier les guides, les 26 tutoriels, les recettes et les documentations des
  packages en anglais et en français, avec l’anglais par défaut sur le site.
- Ajouter un sélecteur vers la même page, les messages de recherche et de copie
  traduits, la provenance propre à chaque traduction et les variantes pour les
  moteurs de recherche.
- Conserver les filtres de recherche et faire correspondre les ancres des
  sections lors du changement de langue ; maintenir les adresses françaises
  existantes et partager les PDF, sources et références inchangés.
- Vérifier les deux inventaires API complets, les pages équivalentes, les liens
  de langue, les titres et les comportements de navigation, recherche et copie.
- Sélectionner le core 0.5.5 et les modules optionnels 0.1.6 publiés.

## [0.1.3] - 2026-10-14

- Ajouter un espacement intérieur adaptatif aux introductions des encadrés
  PDF, sortie de lecture et code source dans les tutoriels et exemples.
  Éloigner les titres et descriptions des bordures en préservant les
  dispositions des aperçus, barres d'outils et blocs de code.

## [0.1.2] - 2026-10-14

- Conserver la hauteur normale du champ de recherche des composants sur
  ordinateur et mobile. Supprimer une base Flexbox qui imposait par erreur
  une hauteur de 230 pixels dans un libellé en colonne ; conserver la largeur
  adaptative et la hauteur minimale de 44 pixels.
- Ajouter une empreinte de contenu aux URL des feuilles de style pour que
  les navigateurs chargent les styles actualisés après un déploiement au
  lieu de conserver une version précédente en cache.

## [0.1.1] - 2026-10-14

- Documenter l'installation Composer des quatre bibliothèques PHP depuis
  Packagist, y compris les modules optionnels et l'installation indépendante
  du core.
- Relier les packages Packagist publiés depuis les cartes de packages,
  les pages d'entrée des modules et les index API par package.
- Distinguer l'installation d'une application du checkout de développement
  verrouillé utilisé pour exécuter les tutoriels et produire leurs vrais PDF.
- Sélectionner les sources du core 0.5.4 et des modules 0.1.5 pour les
  versions documentées et les commandes d'installation.

## [0.1.0] - 2026-10-14

- Centraliser la documentation PDFToolkit à https://pdftoolkit.github.io/
  dans un dépôt dédié, avec guides communs, tutoriels, fiches API et vrais PDF.
- Ajouter des pages d'entrée dédiées et des guides publiés centralement
  pour le core, le lecteur et les convertisseurs d'images et de polices.
- Séparer la provenance de la documentation de la version publiée et du
  commit exact de chaque package. Valider les sources stables épinglées et
  les liens de source générés.
- Sélectionner les versions du core 0.5.3 et des modules optionnels 0.1.4
  pour cette première version de documentation, avec leurs tags publiés
  et leurs commits exacts.
- Conserver la navigation existante sous `/pdf/`, les requêtes, fragments
  et téléchargements binaires grâce à un déploiement de compatibilité.
