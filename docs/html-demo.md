# Galerie HTML et conversion locale

Explorez de vrais PDF, leur HTML dérivé, la source PHP ou LaTeX de chaque exemple
et les diagnostics qui expliquent le résultat. La galerie conserve ensemble le
PDF source, les aperçus de ses pages, la source HTML exacte et les empreintes des
fichiers. Son code appartient à la [démo PDF-to-HTML 0.4](https://github.com/PDFToolkit/pdf-to-html-demo),
publiée séparément et utilisant le [convertisseur HTML 0.10](https://pdftoolkit.github.io/fr/modules/to-html/index.html) stable.

## Essayer d’abord un exemple

1. Ouvrez la [démo interactive](https://pdftoolkit.github.io/fr/modules/to-html/demo/) et choisissez un exemple. Aucune installation n’est nécessaire.
2. Utilisez **Voir le résultat** pour comparer le PDF et la page web produite. Des retours à la ligne différents sont normaux : le HTML s’adapte à la largeur disponible.
3. Téléchargez le PDF source pour l’essayer vous-même, ou choisissez votre fichier. Un PDF balisé contient les titres, listes, tableaux et l’ordre de lecture nécessaires au convertisseur ; une simple image numérisée ne fournit pas ces informations.

L’onglet **Code HTML** affiche la sortie originale par défaut. Choisissez **Vue lisible**
pour ajouter une indentation visuelle et une coloration sans modifier son contenu.
La copie et le téléchargement préservent la sortie originale, y compris les
espaces qui comptent dans les formules mathématiques. Les diagnostics expliquent
les informations qui n’ont pas pu être reprises. Une conversion réussie ne
constitue pas un certificat d’accessibilité.

## Inspecter la structure originale

L’onglet **Structure PDF** présente l’arbre des balises avant les transformations
HTML. Dépliez ses branches, choisissez un élément, puis consultez ses propriétés
PDF typées et ses références vers les objets capturés. Les pages, les
correspondances de rôles, les espaces de noms et les fichiers associés possèdent
leurs propres vues. Les noms et chaînes conservent leurs octets en hexadécimal,
et les références conservent numéro d’objet et génération.

L’inspection provient de [Reader 0.8](https://pdftoolkit.github.io/fr/modules/reader/inspection.html),
avec un modèle distinct du convertisseur. Un PDF lisible sans structure balisée
reste inspectable : le catalogue et les pages sont disponibles, et l’absence
d’arbre est indiquée. Après une erreur, une annulation ou une expiration de la
conversion HTML, le PDF original et l’inspection déjà terminée restent visibles.
**Effacer mon fichier** les retire de la session.

Les informations du PDF sont du texte inerte. Les pièces jointes ne sont ni
ouvertes ni exécutées ; l’inspection décrit les métadonnées des flux sans les
décoder ni récupérer leurs ressources externes. **Télécharger le JSON d’inspection**
conserve le snapshot capturé et le SHA-256 du PDF source. Les budgets et limites
d’affichage sont signalés ; un snapshot partiel ne signifie pas que le document
est vide. Cette vue ne modifie ni ne réexporte le PDF et ne constitue pas une
validation PDF/UA ou une vérification des signatures.

## Convertir un fichier sur cet appareil

Choisissez un PDF pour le convertir directement sur cet appareil, dans votre navigateur.
L’application charge son moteur de conversion depuis ce site.
Elle n’envoie à aucun serveur le PDF choisi, son nom, un mot de passe ou le résultat,
et n’enregistre pas ces valeurs dans le stockage du navigateur. Le chargement de
la page et des fichiers publics du moteur fait toujours des requêtes ordinaires
à l’hébergeur du site.

Chaque conversion dispose d’un nouveau Worker. L’annulation arrête ce Worker.
La taille d’entrée, le temps d’exécution et la mémoire PHP sont bornés ; une entrée
invalide ou non prise en charge produit une erreur ou des diagnostics. Le moteur
publié accepte actuellement au plus 8 Mio de PDF, autorise 30 secondes par traitement, chargement du moteur, inspection et
conversion compris, et fixe la limite mémoire PHP à 128 Mio. Les documents développés
pour l’aperçu sont aussi bornés à 16 millions de caractères. Fermer ou recharger la page
efface la session. Le convertisseur est conçu pour le PDF balisé : la ressemblance
visuelle avec une source quelconque non balisée n’est pas garantie.

Une image illisible n’arrête pas la conversion de son document. Elle garde un
substitut de mêmes dimensions et est nommée dans **Diagnostics**, avec la
raison ; le reste du document est converti. Un JPEG que les navigateurs
affichent comme le PDF le définit est conservé tel quel, quelles que soient ses
dimensions. C’est aussi le cas d’un JPEG que seul un profil ICC embarqué ou un
bloc Exif distinguait : il est recopié sans eux. Un JPEG conservé n’est pas
décodé : une altération de ses données n’est donc pas détectée.

Une image qui doit être décodée est imputée au budget cumulatif de la démo,
300 000 instructions de source, une par échantillon : au plus environ
100 000 pixels RGB pour tout un document. Au-delà de ce budget, l’image garde un
substitut. Le décodage s’exécute en PHP compilé en WebAssembly, plus lentement
dans Firefox que dans Chromium, et une image est aussi décodée avant que le
convertisseur signale qu’il ne peut pas la représenter, en CMYK par exemple. La
limite de 30 secondes peut donc être atteinte avant, et elle arrête toujours
toute la conversion. Le
[guide des images](https://pdftoolkit.github.io/fr/modules/to-html/image-codecs.html#images-non-convertibles)
décrit ces cas et leurs diagnostics pour les applications PHP, qui choisissent
leurs propres limites.

Le résultat affiché est isolé de la documentation. Les PDF importés n’obtiennent
pas la permission d’exécuter des scripts, de soumettre des formulaires ou de
naviguer dans la page parente. Les téléchargements sont créés localement sur demande.

La démo active explicitement les feuilles de style locales filtrées et combine
les Supplements HTML du catalogue dans leur ordre PDF pour l’interopérabilité
LaTeX. Les scripts PDF et ressources distantes restent bloqués. La bibliothèque
conserve par défaut la sélection stricte du premier Supplement HTML du catalogue ;
les applications choisissent explicitement ces
[politiques de styles](https://pdftoolkit.github.io/fr/modules/to-html/policies.html).

## Si la conversion locale ne démarre pas

La galerie reste disponible sans démarrer le moteur de conversion. Les imports
nécessitent HTTPS ou localhost, les Workers, WebAssembly, Web Crypto et
`DecompressionStream`. La démo 0.4.5 vérifie ces prérequis, puis instancie un petit
module WebAssembly dans le Worker de conversion. Elle teste aussi une suspension
et une reprise JSPI réelles avant de choisir ce moteur ; sinon, elle choisit
Asyncify embarqué. Asyncify exige toujours WebAssembly fonctionnel et ne
contourne pas les restrictions du navigateur.

Quand un prérequis manque à la page elle-même, le message le nomme. Seule une
page sans contexte sécurisé est invitée à utiliser HTTPS ou localhost. Une page
sans WebAssembly ou sans Workers est invitée à vérifier les réglages du
navigateur et les extensions qui les restreignent. L’absence de fonctions Web
Crypto ou de `DecompressionStream` demande un navigateur récent.

WebAssembly peut être absent d’une page dans un navigateur qui le prend en
charge. Deux causes sont connues. La préférence Firefox `javascript.options.wasm`
le retire lorsqu’elle vaut `false`. NoScript supprime l’objet `WebAssembly` des
pages et des Workers d’un site qui a sa permission `script` sans sa permission
`wasm`. Autorisez WebAssembly pour ce site, puis rechargez la page. La démo ne
contourne aucune de ces restrictions.

En cas d’échec de démarrage, ouvrez **Diagnostic du moteur de conversion**, puis
choisissez **Copier le diagnostic**. Si le presse-papiers est indisponible, le
rapport est sélectionné pour permettre une copie manuelle. Vous pouvez partager
ce texte pour demander de l’aide sans partager votre PDF. Rien n’est envoyé
automatiquement. Ce rapport est distinct des diagnostics de conversion et de
l’inspection PDF téléchargeable.

La version 1 du schéma contient uniquement `applicationVersion`, un `code`
stable, `stage`, `runtimeVariant` et les booléens `capabilities`, en plus de
`schemaVersion`. Les indicateurs (`secureContext`, `worker`, `webAssembly`,
`crypto`, `decompressionStream`) décrivent la disponibilité des API dans la page.
Ils ne prouvent pas que WebAssembly peut s’exécuter dans son Worker :
`wasm_unavailable` à l’étape `checking-runtime` signale cet échec d’exécution
séparé même si l’indicateur `webAssembly` de la page vaut `true`. Le rapport
exclut contenu, nom et empreinte PDF, messages bruts d’exception et traces
d’exécution.

Les dépassements du délai de démarrage sont distingués de ceux de l’inspection
ou de la conversion PDF. Le rapport décrit l’étape observée, pas le réglage ou
l’extension qui en est la cause. Les deux causes ci-dessus donnent le même
rapport : `runtime_capability` à l’étape `preparing-input`, avec l’indicateur
`webAssembly` seul à `false`. C’est le rapport reçu de l’environnement
Firefox 157 / Arch Linux / NoScript. Les tests de la démo le reproduisent dans
de vrais moteurs lancés avec WebAssembly désactivé : Firefox par cette
préférence, Chromium par V8 sans ses compilateurs JIT. Ils n’exécutent pas
NoScript lui-même : la cause dans cet environnement reste donc à confirmer en y
vérifiant la permission `wasm`.

## Lire les exemples visuels

Les onze exemples couvrent la structure, les tableaux et listes, MathML, les valeurs
initiales et la réinitialisation des formulaires, les apparences des widgets,
l’état des signatures, un graphique rendu et les images JPEG, JPEG 2000 et JBIG2
décodées. Comparez l’aperçu de la page source avec le HTML dérivé, puis examinez
la source de génération et les diagnostics. Le téléchargement
HTML contient la sortie réelle de la conversion. L’aperçu du PDF fournit une
référence visuelle ; il ne prouve pas une identité de mise en page au pixel près.

L’[exemple MathML LaTeX](https://pdftoolkit.github.io/fr/modules/to-html/demo/?sample=mathml-se)
utilise un véritable PDF produit par LuaLaTeX avec des éléments mathématiques
dans son arbre de structure, plutôt qu’un fichier MathML associé. Comparez les
fractions et exposants en ligne ou hors texte ainsi que la matrice, puis
téléchargez la source LaTeX et la provenance du build. L’autre exemple MathML
démontre un fichier associé. Ces fixtures montrent les parcours testés ; elles
ne certifient pas tous les PDF LaTeX.

Les capacités explicites de l’application sont décrites pour chaque exemple.
La rastérisation des graphiques et la vérification des signatures nécessitent une
implémentation ou un certificat sélectionné ; leur démonstration ne signifie pas
que les fichiers importés disposent automatiquement de ces capacités. Un résultat
d’intégrité de signature ne prouve ni la confiance dans le certificat, ni sa
validité au moment de signer, ni la permission des modifications ultérieures.
Consultez le [guide graphique](https://pdftoolkit.github.io/fr/modules/to-html/graphics.html)
et le [guide des signatures](https://pdftoolkit.github.io/fr/modules/to-html/signatures.html).

Seul l’exemple publié de réinitialisation active le moteur borné du projet dans
son aperçu isolé. Son script est choisi parmi les fichiers vérifiés de l’exemple.
Son empreinte exacte autorise son exécution. Il réalise l’action de
réinitialisation autorisée et n’exécute pas l’ECMAScript du PDF. Les autres résultats de la galerie et tous les fichiers importés utilisent
un aperçu dont les scripts sont désactivés.

## Examiner et reproduire le résultat

Chaque carte propose le PDF source, le texte HTML, la source PHP ou LaTeX et les JSON
d’inspection et de diagnostics. Le manifeste public de la galerie conserve les empreintes et les
identités des sources. Sans JavaScript, la page propose toujours les aperçus
rendus et ces téléchargements. L’application et son moteur sont sélectionnés
indépendamment de la documentation et des packages PHP.

Pour une application PHP, suivez le
[tutoriel de conversion exécutable](https://pdftoolkit.github.io/fr/tutorials/35-deriver-html.html).
Le [guide des politiques](https://pdftoolkit.github.io/fr/modules/to-html/policies.html)
et le [guide de couverture](https://pdftoolkit.github.io/fr/modules/to-html/coverage.html)
expliquent les choix d’interprétation et les mécanismes pris en charge.
