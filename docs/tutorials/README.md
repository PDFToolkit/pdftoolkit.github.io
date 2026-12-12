# Tutoriels : construire et lire un PDF objet par objet

Ces tutoriels expliquent comment un fichier PDF relie ses valeurs, dictionnaires, ressources et instructions de dessin. Chaque leçon accompagne un script complet, commenté et exécutable. Les exemples utilisent les versions publiées du core et des modules sélectionnées dans le [manifeste de sources](../../resources/sources.json). La construction vérifie leurs commits exacts et les dépendances installées contre le lock inchangé de chaque consumer. Reader 0.8.2 utilise le consumer HTML 0.10.0 sélectionné, dont le lock publié sert aussi au tutoriel 35 ; les exemples du core conservent leur propre lock publié. Le manifeste de validation consigne les deux environnements.

Les leçons 09, 10 et 27 utilisent les modules optionnels `pdftoolkit/pdf-fonts` et
`pdftoolkit/pdf-images`, installés comme dépendances de développement dans le
checkout du core. Leurs objets PDF restent dans le core. Le [guide des packages](../packages.md)
explique comment installer seulement les mécanismes nécessaires à une application
et présente le lecteur externe `pdftoolkit/pdf-reader`, utilisé par la leçon 12.

Le parcours s'inspire de l'organisation des [tutoriels FPDF](https://www.fpdf.org/en/tutorial/index.php) et de sa [collection de scripts](https://www.fpdf.org/en/script/index.php). Ici, les objets du format restent visibles : une police est une ressource, une page appartient à un arbre et une ligne de texte est une séquence d'opérateurs.

## Installer les bibliothèques dans une application

Le core et les modules sont disponibles sur Packagist. Depuis votre projet :

```sh
composer require "pdftoolkit/pdf:^0.12.4"
```

Les leçons 09, 10 et 12 utilisent respectivement `pdftoolkit/pdf-fonts`,
`pdftoolkit/pdf-images` et `pdftoolkit/pdf-reader`. Le
[guide des packages](../packages.md#installer-ce-dont-lapplication-a-besoin)
donne leurs commandes d'installation. L'application charge son propre
`vendor/autoload.php` et assemble les objets présentés dans les leçons.

## Préparer le dépôt

Il faut PHP 8.3 ou supérieur et les extensions `ctype`, `iconv` et `zlib`. Les commandes des leçons s'exécutent depuis la racine d'un checkout du core `PDFToolkit/pdf`. Les fichiers Markdown et la construction du site appartiennent à `PDFToolkit/pdftoolkit.github.io` ; voir les [instructions de construction](../site/README.md) pour préparer les sources aux versions documentées. Depuis le checkout du core :

```sh
export COMPOSER_ROOT_VERSION=0.12.x-dev
composer install
php examples/hello-world.php
```

Sous PowerShell, définir `$env:COMPOSER_ROOT_VERSION = '0.12.x-dev'` avant
`composer install`. Le checkout utilise son `composer.lock` pour installer
les outils de développement et les modules PDF aux versions publiées verrouillées.
Ce consumer core conserve Reader 0.8.1 en développement. Le site commun
sélectionne Reader 0.8.2 dans le vendor HTML 0.10.0 pour ses guides, exemples
et oracles, sans modifier les locks publiés.

Les leçons 20 et 26 demandent aussi l'extension `openssl`, utilisée par son backend de
signature. Le certificat et la clé de démonstration sont des fixtures publiques
de test ; le guide explique comment fournir une identité et une politique de
confiance propres à l'application.

Le script écrit `examples/hello-world.pdf` et affiche son chemin. Ouvrir ce fichier dans un lecteur PDF permet de comparer le résultat au code. Les scripts de génération sous `examples/` acceptent un chemin de sortie comme premier argument :

```sh
php examples/hello-world.php mon-premier-document.pdf
```

Le dossier parent du chemin choisi doit déjà exister. Les scripts chargent `vendor/autoload.php` ; ils peuvent être exécutés depuis un autre dossier en donnant leur chemin complet. Les PDF générés dans `examples/` sont ignorés par Git.

La leçon 12 utilise un script installé avec le module lecteur. Son argument
désigne le PDF à lire ; le résultat est une sortie console. Son tutoriel
présente le PDF d'entrée, ses trois pages et les objets lus.

## Parcours

| Étape | Résultat et notions | Code complet |
| --- | --- | --- |
| [01. Premier document](01-first-document.md) | Une phrase, une police, une page, un catalogue et un titre documentaire. | [hello-world.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/hello-world.php) |
| [02. Pages et texte](02-pages-and-text.md) | Plusieurs pages, ressources partagées, héritage, positions et interligne. | [pages-and-text.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pages-and-text.php) |
| [03. Dessin et transformations](03-graphics.md) | Couleurs, chemins, courbes, état graphique et matrices. | [graphics.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/graphics.php) |
| [04. Signets et destinations](04-navigation.md) | Un plan hiérarchique et des destinations vers les pages. | [navigation.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/navigation.php) |
| [05. Liens cliquables](05-links.md) | Annotations avec destination interne et action URI. | [links.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/links.php) |
| [06. Images](06-images.md) | Le même motif en image XObject et en image incorporée au contenu. | [images.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/images.php) |
| [07. Dégradé et fonction](07-gradient.md) | Une fonction de type 2 alimente un shading axial. | [gradient.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/gradient.php) |
| [08. Objets compressés](08-object-stream.md) | Filtres, flux d'objets et flux de références croisées. | [object-stream.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/object-stream.php) |
| [09. Police TrueType et Unicode](09-embedded-font.md) | Programme incorporé, CID, largeurs et correspondance ToUnicode. | [embedded-font.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/embedded-font.php) |
| [10. Images JPEG et PNG](10-image-files.md) | Inspection JPEG, décodage PNG, échantillons et transparence. | [image-files.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/image-files.php) |
| [11. Révisions incrémentales](11-incremental-update.md) | Conservation des octets, remplacements et chaînage des xref. | [incremental-update.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/incremental-update.php) |
| [12. Lire un PDF externe](12-reading-pages.md) | Arbre vérifié, valeurs héritées et flux de contenu inspectés puis décodés. | [pages.php du module lecteur](https://github.com/PDFToolkit/pdf-reader/blob/v0.8.2/examples/pages.php) |
| [13. Extensions Adobe et numérotation Bates](13-adobe-extensions.md) | Déclaration des extensions, propriétés d'artefact et pied de page Bates. | [adobe-extensions.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/adobe-extensions.php) |
| [14. Champs AcroForm](14-acroform-fields.md) | Arbre, valeurs, widgets et apparences. | [acroform-fields.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/acroform-fields.php) |
| [15. Structure logique](15-tagged-structure.md) | Contenu marqué, ParentTree, IDTree et annotations. | [tagged-structure.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/tagged-structure.php) |
| [16. Linéarisation](16-linearization.md) | Dépendances, ordre physique et indices binaires. | [linearized.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/linearized.php) |
| [17. Couleurs et motifs](17-colours-patterns.md) | Espaces, cellules répétées et sept dégradés. | [colours-patterns.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/colours-patterns.php) |
| [18. CMaps](18-cmaps.md) | UseCMap, CID et correspondances Unicode. | [cmap-font.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/cmap-font.php) |
| [19. Filtres et prédicteurs](19-filters-predictors.md) | Compression LZW, prédiction TIFF et PNG. | [filters-predictors.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/filters-predictors.php) |
| [20. Signatures](20-signed-document.md) | ByteRange, réservation et CMS détaché. | [signed-document.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/signed-document.php) |
| [21. Images, transparence et calques](21-native-graphics.md) | Échantillons, masques, groupes et visibilité. | [native-graphics.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/native-graphics.php) |
| [22. Fontes natives](22-native-fonts.md) | Type3, fontes simples et métriques verticales. | [native-fonts.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/native-fonts.php) |
| [23. Navigation native](23-native-navigation.md) | Labels, articles, cadrages et présentation. | [native-navigation.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/native-navigation.php) |
| [24. Fichiers incorporés](24-embedded-files.md) | EF, RF, métadonnées et collections. | [embedded-files.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/embedded-files.php) |
| [25. Générations des objets](25-object-lifecycle.md) | Suppression, liste libre et réutilisation. | [object-lifecycle.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/object-lifecycle.php) |
| [26. Politique de signature](26-signature-field-policy.md) | Champ, seeds, verrou et résultat effectivement signé. | [signature-field-policy.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/signature-field-policy.php) |
| [27. PDF 2.0 et fichiers associés](27-pdf20-associated-files.md) | Métadonnées Unicode, relations AF et ressources MCAF nommées corrigées. | [pdf20-associated-files.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-associated-files.php) |
| [28. Métadonnées, déclarations et parties documentaires](28-pdf20-metadata-declarations.md) | Portée XMP, AF, compensation du point noir et relations DPart. | [pdf20-metadata-declarations.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-metadata-declarations.php) |
| [29. Une enveloppe de contenu chiffré](29-pdf20-encrypted-payload.md) | Document extérieur lisible, collection masquée et PDF intérieur chiffré séparément. | [pdf20-encrypted-payload.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-encrypted-payload.php) |
| [30. Espaces de noms et vérification WTPDF](30-pdf20-tagged-namespaces.md) | Rôles qualifiés, types PDF 1.7 et 2.0, ParentTree réciproque et limites d’un audit mécanique. | [pdf20-tagged-namespaces.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-tagged-namespaces.php) |
| [31. Signatures modernes et intégrité](31-pdf20-modern-signature.md) | Courbes nommées, SHA-3, plages d’octets exactes et PDF MAC. | [pdf20-modern-signature.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-modern-signature.php) |
| [32. Horodatages de document et DSS](32-pdf20-timestamp-dss.md) | RFC3161, politique de validation explicite, VRI et signatures historiques conservées. | [pdf20-timestamp-dss.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-timestamp-dss.php) |
| [33. Objets géospatiaux et mesures](33-pdf20-geospatial.md) | Systèmes de coordonnées, points de contrôle appariés, viewports, matrices et nuages de points. | [pdf20-geospatial.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-geospatial.php) |
| [34. Destinations de structure](34-pdf20-structure-destinations.md) | Cibles sémantiques, parcours du contenu, entrées SD nommées et replis de page explicites. | [pdf20-structure-destinations.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf20-structure-destinations.php) |
| [35. Dériver du HTML depuis un PDF balisé](35-derive-html.md) | Règles testées, rendu graphique objet, reset ciblé et HTML réel. | [01-derive-tagged-pdf.php](https://github.com/PDFToolkit/pdf-to-html/blob/v0.10.0/examples/01-derive-tagged-pdf.php) |
| [36. Appliquer une caviardisation](36-applied-redaction.md) | Suppression réelle, ressources partagées et nouveau fichier sans historique. | [pdf17-secure-redaction.php](https://github.com/PDFToolkit/pdf/blob/v0.12.4/examples/pdf17-secure-redaction.php) |
| [37. Remplir un formulaire certifié](37-protected-form-fill.md) | Core 0.12.4 : remplissage natif P2, verrou FieldMDP historique et apparence Tx isolée. | [protected-form-fill.php](37-protected-form-fill.md#code-source) |

Les leçons 03 à 07 peuvent se lire dans l'ordre des sujets qui vous intéressent, après le premier document. Les leçons 08 et 11 concernent l'organisation du fichier ; les leçons 09 et 10 ajoutent des programmes de police et des fichiers image réels au graphe. La leçon 12 consulte les structures d'un PDF existant avec les objets du lecteur.

Les leçons 14 et 15 construisent les relations des formulaires et du contenu
balisé. Les leçons 16 et 20 montrent deux écritures spécialisées : organiser les
octets pour la linéarisation et réserver les plages d'une signature. Les leçons
17 à 19, 21 et 22 approfondissent les couleurs, maillages, CMaps, filtres, images,
transparence et fontes natives. Chaque objet PDF et ses ressources restent
assemblés explicitement dans le script.

## Quelques repères avant de lire le code

| Objet ou terme | Rôle |
| --- | --- |
| `NameType('F1')` | Le nom PDF `/F1`. Dans une ressource de police, c'est une clé locale choisie par l'auteur. |
| `NumericType(72)` | Un nombre PDF. Dans l'espace utilisateur par défaut, 72 unités correspondent à un pouce. |
| `LiteralString` | Des octets destinés à une chaîne PDF. Pour `Tj`, la police et son encodage déterminent les glyphes. |
| `TextString` | Une chaîne documentaire, avec encodage Unicode explicite lorsque nécessaire, utilisée par exemple pour un titre ou un signet. |
| `Entry` | Une clé `NameType` et une valeur PDF dans un dictionnaire. Les entrées spécialisées expriment des contraintes supplémentaires. |
| `IndirectReference` | Une référence vers une instance d'objet. Le writer détermine son identifiant dans le fichier. |
| `ContentStreams` | La suite des opérateurs qui décrivent le dessin ou le texte d'une page. |
| `StreamObject` | Un flux d'octets avec son dictionnaire et ses éventuels filtres. Sa longueur est calculée à l'écriture. |
| `ResourceDictionary` | Les ressources nommées que les opérateurs peuvent utiliser : polices, images, shadings, etc. |
| `PageTreeNode` / `DocumentCatalog` | L'arbre des pages et le point d'entrée du document. |

Une page neuve utilise normalement une origine en bas à gauche et un axe vertical orienté vers le haut. Une matrice ou une rotation de page peut changer la relation entre ces coordonnées et le résultat affiché. Les exemples montrent leurs coordonnées explicitement.

`with()` construit une nouvelle valeur : il faut conserver son retour. Les arbres de pages et de signets s'assemblent avec `addKid()` et `addItem()`, qui rattachent un enfant à un seul parent. Cette différence de responsabilité est détaillée dans [l'architecture](../architecture.md).

## Recettes et contributions

La [collection de recettes](../recipes/README.md) commence par un [tableau](../recipes/table.md) combinant texte, rectangles et traits. Elle montre comment construire une présentation concrète avec les objets déjà étudiés. Les positions sont calculées dans le script ; le cœur de la bibliothèque reste le modèle PDF.

Pour proposer un exemple de génération, ajouter un script autonome dans `examples/` du core, puis son guide et une entrée dans cet index dans le dépôt de documentation. Publier la version du package et mettre à jour le manifeste de sources avant de documenter ses nouveaux exemples. Un exemple de lecture conserve son script et ses fixtures dans le dépôt du module ; la construction du site déclare leur provenance. Le guide doit expliquer le résultat attendu, les objets employés, les paramètres à modifier et les limites. Un exemple communautaire peut créditer son auteur et citer ses sources. Les exemples présentés ici appartiennent au projet ; cette liste pourra accueillir les contributions au fil des pull requests.

La CI exécute tous les scripts `examples/*.php`, puis contrôle chaque PDF avec qpdf. En local, avec qpdf installé :

```sh
qpdf --check examples/hello-world.pdf
qpdf --qdf --object-streams=disable examples/hello-world.pdf document-lisible.pdf
```

La seconde commande réécrit le PDF dans une forme utile pour examiner ses objets. Un contrôle syntaxique doit être complété par l'ouverture du document : un PDF valide peut encore avoir un texte hors de la page ou une mauvaise mise en page.

## Aller vers la norme

Les guides citent les sections de [PDF 1.7 / ISO 32000-1:2008](https://github.com/PDFToolkit/pdf/blob/v0.12.4/resources/reference-documents/PDF32000_2008.pdf)
et du [supplément Adobe](https://github.com/PDFToolkit/pdf/blob/v0.12.4/resources/reference-documents/adobe_supplement_iso32000.pdf). La
[couverture](../coverage.md) distingue les définitions, constructions et règles
effectivement vérifiées. Les signatures font partie du parcours ; les objets de
[chiffrement](../components.md) disposent de leur propre
documentation. La création de sous-ensembles de programmes de fonte, la
composition de scripts complexes, le retour automatique à la ligne et l'import
avec remappage d'un PDF externe restent à construire. Les aperçus démontrent le
rendu des exemples ; ils ne certifient pas la conformité complète d'un document,
son accessibilité ou la confiance d'un certificat.

[Commencer par le premier document](01-first-document.md) · [Retour au README](../../README.md)


La leçon 35 utilise un checkout publié distinct de PDF vers HTML et son lecteur verrouillé ; voir les [instructions de construction](../site/README.md).
