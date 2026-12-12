# Building the documentation

The site is published at [pdftoolkit.github.io](https://pdftoolkit.github.io/)
from [PDFToolkit/pdftoolkit.github.io](https://github.com/PDFToolkit/pdftoolkit.github.io).
It presents the core, optional PDF modules, HTML derivation and the independent OpenType and Codecs models from published versions
selected in the manifest. The documentation text and tools commit is
identified separately from documented package versions and commits.

## Sources and generation

This repository retains guides, tutorials, shared assets, build tools and
the publication workflow. PHP sources, examples, tests, specification
resources and Adobe PDFs remain in their package repositories. The build
reads them from a full core checkout prepared under `_sources/pdf`, with
PDF modules installed by Composer from their published distributions. The OpenType and Codecs packages come from separate checkouts under `_sources/opentype` and `_sources/pdf-codecs`, at the published commits and tags selected by the same manifest. Their independent installations change neither the core nor its lock.

The documented Images module also comes from a separate `_sources/pdf-images`
checkout, passed as `--images-root`. Its guides and API declarations are read from
the exact published tag; its `PDF\Images\` namespace loads from that checkout
without falling back to an older version installed in the core. Its oracles use
its own `composer.lock` and autoloader. Core examples keep their published
runtime dependencies even when their Images version differs from the documented
release. `executionDependencies` in `site-manifest.json` and
`validation-sources.json` distinguishes `coreExamples`, `imagesValidation` and
`htmlValidation`, with the versions and commits actually locked for each run.

The `resources/sources.json` manifest uses `schemaVersion: 1`. Its `packages`
list describes every package with `name`, `repository`, `version`, `revision`
and `optional`. This file is authoritative for documented versions and
commits. Pages and the site manifest retain these identities separately
from this repository's commit.

The core checkout must retain original PDFs, `resources/`, `examples/`,
`composer.lock` and `vendor/`. A Composer archive does not supply all Adobe
references or all required fixtures. Install development dependencies from
this checkout, preserving its lock; the exporter verifies that installed
documented module versions and revisions match the manifest. The selected core uses
Packagist to resolve modules; an application using these libraries installs
them with the [package guide](../packages.md) commands without building
the site.

All eighteen original Adobe, ISO and companion reference PDFs live in the core’s
`resources/reference-documents/` directory. Source metadata records each path
separately from the original filename and fingerprint. The generator reads these
paths while retaining the existing public reference-download URLs. Test fixtures
and generated examples remain beside their owning tests and scripts.

`tools/export_api.php` loads the prepared core's autoloader and discovers
classes, interfaces, enums and traits in its `src/`, installed PDF modules and the Images, OpenType and Codecs checkouts. It loads the two independent OpenType and Codecs packages’ own autoloaders; Images and Reader use loaders restricted to their selected source trees, rejecting declarations already loaded from another tree.
It exports their signatures, properties, constants and package provenance.
It reads default-parameter expressions without instantiating the objects
they describe. Source links use manifest commits, including for the core.

`tools/build_site.py` reads texts and assets from `--content-root`, then
examples, normative resources and originals from `--source-root`. It
combines the API and metadata from the core's `resources/iso32000-1/` and
`resources/adobe-supplement-iso32000/` to create component pages, family
indexes and search. Definitions retain constraints, table, document and
reference page. Composed entries distinguish Adobe and ISO sources; see
the [coverage guide](../coverage.md).

Module-specific guides are published under `/modules/reader/`,
`/modules/images/`, `/modules/fonts/`, `/modules/opentype/`, `/modules/codecs/`, `/modules/to-html/` and `/modules/from-html/`. Their package qualifies pages
and links so Markdown files sharing the same name remain distinct.

Every script in the core's `examples/` must have a tutorial or recipe and
a PDF. The site presents explanations, renderings of every page, complete
code and the generated PDF. Adobe PDFs are also accessible from standard
reference pages. The site manifest's `specificationSources` retains their
names, SHA-256 hashes, page counts and download paths; the checker compares
published bytes with originals.

Module examples are declared in the generator's `EXTERNAL_EXAMPLES`.
Tutorial 12 reads `examples/pages.php` and
`tests/Fixtures/page-tree/classic.pdf` from the installed reader module.
It publishes input-PDF bytes, its three previews and reading console output.
Their provenance uses the reader commit pinned in the manifest; the core
retains its generation examples.

The PDF-to-HTML checkout is separately pinned under `_sources/pdf-to-html`.
Reader sources are selected independently from the installed core or HTML
consumer: lock and installed version plus source/dist commits must exactly match
the Reader pin. The core consumer is preferred only when it matches the pin.
The selected core uses `pdftoolkit/pdf`; each consumer keeps its published lock.
Historical locks may identify `roukmoute/pdf`, and execution provenance retains
that actual name and commit. A missing core, two installed core identities, or a
lock/installation name mismatch fails validation. Tutorial 35 runs its real CLI against the independently generated tagged
fixture. The build checks the retained reference and fixture bytes, then executes
the package's pypdf/HTML5 oracle. It copies every asset listed in the CLI JSON,
checking filenames, SHA-256 and output collisions. `derivedHtml` stays outside
the bilingual documentation-page inventory and is previewed in an empty sandbox.
Module guides/API are published under `/modules/to-html/`.

The authentication guide is reachable under both `/modules/reader/` and
`/modules/to-html/`; OpenType's native GPOS/variation guide is under
`/modules/opentype/positioning.html`. All have reciprocal French counterparts.
Tutorial 36 runs the core's actual `pdf17-secure-redaction.php` and publishes its
two result pages. The build separately validates source/result bytes and pixels
with qpdf, pypdf and Poppler; its private source copy is never published as the
redacted result. EC3 annotation identities and approval threads are checked
against the unchanged canonical PDF, separately from dictionary generation.

Tutorial 37 executes the selected core's `protected-form-fill.php`: native P2
certification, a historical FieldMDP lock and isolated Tx appearance replacement.
The full build also runs `validate_incremental_permissions.py` with the selected
PHP, qpdf and Poppler binaries. Native refusals, independent hostile updates,
UR3 CMS facts and rendered pixels stay under `_build/incremental-permissions-validation/`;
they are not published as tutorial fixtures. The report preserves pyHanko's
button/widget, P3 annotation, ReadOnly and strict-hybrid limitations, separately
from CMS mathematics and application granting-authority decisions.

The reader's source-MAC guide is published at `/modules/reader/source-mac.html`
and its French counterpart. The full build executes that selected reader's
independent source-MAC oracle with its actual locked core, then checks native
barcode partition/PMD/appearance placement and selected Type 3 glyph usage from
the selected core checkout. It also verifies required PDF 2.0 annotation appearances,
state dictionaries and the legal unmatched-state case through the released
eight-PDF oracle. Their reports and hostile/source fixtures stay in
private build directories, outside the published tutorial assets. Barcode test
patterns do not prove a symbology; the Type 3 report preserves the observed
Poppler mode-7 difference instead of treating it as a conformance result.

The public-key guide is published at `/modules/reader/public-key-authentication.html`
and `/fr/modules/reader/public-key-authentication.html`. The build executes
`validate_public_key_authentication.py` and `validate_public_key_aliases.py`
against the selected installed reader and its real consumer autoloader. Independent pyHanko/cryptography
checks cover CMS, filter keys, recipient rights, MAC, four metadata/physical-alias
cases and two implicitly selected EFF streams with distinct keys. Wrong
attachment credentials must preserve document opening and fail on attachment
access. Generated certificates and adversarial inputs remain private build data.

The current selection documents PDF-to-HTML 0.10.0 and reader 0.8.2. The
[requirements ledger](https://pdftoolkit.github.io/modules/to-html/requirements.html),
[policies](https://pdftoolkit.github.io/modules/to-html/policies.html) and
[graphics](https://pdftoolkit.github.io/modules/to-html/graphics.html) guides
distinguish native rules, HTML adaptations and explicit capabilities for
rasterization, authentication and additional codecs.

HTML 0.8.1 also publishes its [MathML placement rules and browser validation procedure](https://pdftoolkit.github.io/modules/to-html/coverage.html#mathml-placement-and-browser-integration).
Its release qualification and dedicated CI job validate generated output in
Chromium and Firefox and retain their reports and screenshots. HTML 0.8 also checks widgets, derived attributes and signature status popovers in both engines. The site build
renders those released guides and checks their links. The independent demo build
also captures its gallery in Chromium and checks its integrated pages in both engines.

Native R=2–7 authentication is an explicit reader selection. The HTML package's
independent authentication oracle decrypts actual qpdf fixtures and parses the
derived HTML, checking user/owner permissions, wrong credentials and converter
reuse. The public-key HTML oracle separately verifies six independent tagged
sources, recipient masks, standalone/signature-attached MAC, wrong certificates,
required integrity and reuse with unencrypted input. Its transient fixtures
remain in the validation workspace.

`tools/build_docs.py` reproduces glyph tables and inline/fax fixtures, then runs
the HTML5/pypdf oracles, Poppler pixel comparisons for graphics/contexts/fax and widget appearances,
content-parent anchor checks and the Node runtime. It also executes examples
02/03/04/05 for figure export, targeted `/DV` reset, MAC-required authenticated
derivation and source signature integrity against an explicitly selected certificate.
The signature oracle uses independent PDF/CMS parsers and validates complete signed
revision boundaries; it does not establish PKI trust or later-change permissions. The independent MAC/HTML5 oracle checks native and provider paths,
source identity, effective policies and permissions. Reset does not enable PDF
ECMAScript. These four outputs and their assets stay under
`_build/pdfs/html-validation/`; they add neither pages nor assets to the site.

The ISO 32000-2:2020 EC3 catalogue is read from `resources/iso32000-2-2020/`.
Its API panels use explicit edition mappings rather than bare table numbers.
`repositorySpecificationSources` records the original filename, hash, size, pages and links to the PDF and its metadata at the documented core commit. The original is public in that repository following confirmed redistribution authorization; its 19 MB are not duplicated in site output. The build verifies original bytes before publishing that link. Lesson 27 uses a real generated PDF and the selected font module.

`bundleSpecificationSources` separately records all eleven companion originals
from `resources/iso32000-2-bundle/sources.json`. Their names, byte identities,
physical pages and PDF Association provenance are checked before publishing
pinned repository links. The source PDFs remain outside site assets and Composer
archives. API panels distinguish translated project-authored summaries from
original normative English excerpts. Complete base-table inventory and complete
conformance are separate manifest fields.

The build checks the ISO2 catalogue compiler, PHP generator and TS 32005 matrix,
then runs the metadata, AES-GCM/CMS/MAC, timestamp/DSS and tagged-content oracles.
The timestamp example receives the explicitly selected `--openssl` executable.
All examples have paired English/French explanations and actual rendered PDFs.

## Local build

The workflow uses 64-bit PHP 8.3 or later, Composer, Python 3.13, Node 24.22.1, OpenSSL, Poppler
(`pdftoppm`) and qpdf 12.4.2. Python dependencies are locked with their
hashes. The published site is static.

The complete oracle build also needs Ghostscript, `prlimit` (util-linux), ImageMagick/libpng, libjbig2dec, FreeType and the development libraries/build tools used by the pinned Poppler colour oracle. The Linux package list is maintained in `.github/workflows/pages.yml`. Poppler 26.10.0 is built separately for image colour checks because older CalGray implementations differ from the independent reference; tolerances are not widened. `--codecs-root` selects the exact independent Codecs checkout, and `--image-pdftoppm` selects this renderer. The PowerShell commands below describe repository/dependency preparation; native oracle requirements must also be available in that environment.

From this repository's root, prepare the core checkout at the manifest
commit, then run the same complete build as CI:

```sh
core_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf')['repository'])")
core_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf')['revision'])")
core_alias=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf')['version'].rsplit('.', 1)[0]+'.x-dev')")
opentype_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/opentype')['repository'])")
opentype_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/opentype')['revision'])")

git clone "$core_repository" _sources/pdf
git -C _sources/pdf checkout --detach "$core_revision"
COMPOSER_ROOT_VERSION="$core_alias" composer install --working-dir=_sources/pdf --no-interaction --prefer-dist
git clone "$opentype_repository" _sources/opentype
git -C _sources/opentype checkout --detach "$opentype_revision"
composer install --working-dir=_sources/opentype --no-interaction --prefer-dist
images_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-images')['repository'])")
images_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-images')['revision'])")
git clone "$images_repository" _sources/pdf-images
git -C _sources/pdf-images checkout --detach "$images_revision"
composer install --working-dir=_sources/pdf-images --no-interaction --prefer-dist
codecs_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-codecs')['repository'])")
codecs_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-codecs')['revision'])")
git clone "$codecs_repository" _sources/pdf-codecs
git -C _sources/pdf-codecs checkout --detach "$codecs_revision"
composer install --working-dir=_sources/pdf-codecs --no-interaction --prefer-dist
html_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-to-html')['repository'])")
html_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/pdf-to-html')['revision'])")
git clone "$html_repository" _sources/pdf-to-html
git -C _sources/pdf-to-html checkout --detach "$html_revision"
composer install --working-dir=_sources/pdf-to-html --no-interaction --prefer-dist
from_html_repository=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/html-to-pdf')['repository'])")
from_html_revision=$(python -c "import json; print(next(p for p in json.load(open('resources/sources.json'))['packages'] if p['name']=='pdftoolkit/html-to-pdf')['revision'])")
git clone "$from_html_repository" _sources/html-to-pdf
git -C _sources/html-to-pdf checkout --detach "$from_html_revision"
composer install --working-dir=_sources/html-to-pdf --no-interaction --prefer-dist
demo_repository=$(python -c "import json; print(json.load(open('resources/demo-source.json'))['repository'])")
demo_revision=$(python -c "import json; print(json.load(open('resources/demo-source.json'))['revision'])")
git clone "$demo_repository" _sources/pdf-to-html-demo
git -C _sources/pdf-to-html-demo checkout --detach "$demo_revision"
composer install --working-dir=_sources/pdf-to-html-demo --no-dev --no-interaction --prefer-dist
npm ci --ignore-scripts --prefix _sources/pdf-to-html-demo
npm audit --prefix _sources/pdf-to-html-demo
npx --prefix _sources/pdf-to-html-demo playwright install --with-deps chromium firefox
python -m pip install --require-hashes -r tools/site-requirements.txt
python -m pip install --require-hashes -r _sources/pdf/tools/public-key-validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/html-to-pdf/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html/tools/source-integrity-validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html-demo/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-images/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf/vendor/pdftoolkit/pdf-fonts/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/opentype/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-codecs/tools/jpeg-validation-requirements.txt
reader_consumer=$(python tools/check_sources.py --source-root _sources/pdf --pdf-to-html-root _sources/pdf-to-html --reader-consumer)
python -m pip install --require-hashes -r "$reader_consumer/vendor/pdftoolkit/pdf-reader/tools/source-mac-validation-requirements.txt"
python -m pip check
python _sources/pdf-images/tools/build_poppler.py --output _build/poppler
python tools/build_docs.py --source-root _sources/pdf --opentype-root _sources/opentype --codecs-root _sources/pdf-codecs --images-root _sources/pdf-images --pdf-to-html-root _sources/pdf-to-html --html-to-pdf-root _sources/html-to-pdf --demo-root _sources/pdf-to-html-demo --docs-revision "$(git rev-parse HEAD)" --image-pdftoppm _build/poppler/build/utils/pdftoppm --remote
```

On PowerShell:

```powershell
$sourceManifest = Get-Content resources/sources.json -Raw | ConvertFrom-Json
$coreSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/pdf'
$opentypeSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/opentype'
git clone $coreSource.repository _sources/pdf
git -C _sources/pdf checkout --detach $coreSource.revision
$env:COMPOSER_ROOT_VERSION = ($coreSource.version -replace '\.\d+$', '.x-dev')
composer install --working-dir=_sources/pdf --no-interaction --prefer-dist
git clone $opentypeSource.repository _sources/opentype
git -C _sources/opentype checkout --detach $opentypeSource.revision
composer install --working-dir=_sources/opentype --no-interaction --prefer-dist
$imagesSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/pdf-images'
git clone $imagesSource.repository _sources/pdf-images
git -C _sources/pdf-images checkout --detach $imagesSource.revision
composer install --working-dir=_sources/pdf-images --no-interaction --prefer-dist
$codecsSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/pdf-codecs'
git clone $codecsSource.repository _sources/pdf-codecs
git -C _sources/pdf-codecs checkout --detach $codecsSource.revision
composer install --working-dir=_sources/pdf-codecs --no-interaction --prefer-dist
$htmlSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/pdf-to-html'
git clone $htmlSource.repository _sources/pdf-to-html
git -C _sources/pdf-to-html checkout --detach $htmlSource.revision
composer install --working-dir=_sources/pdf-to-html --no-interaction --prefer-dist
$fromHtmlSource = $sourceManifest.packages | Where-Object name -eq 'pdftoolkit/html-to-pdf'
git clone $fromHtmlSource.repository _sources/html-to-pdf
git -C _sources/html-to-pdf checkout --detach $fromHtmlSource.revision
composer install --working-dir=_sources/html-to-pdf --no-interaction --prefer-dist
$demoSource = Get-Content resources/demo-source.json -Raw | ConvertFrom-Json
git clone $demoSource.repository _sources/pdf-to-html-demo
git -C _sources/pdf-to-html-demo checkout --detach $demoSource.revision
composer install --working-dir=_sources/pdf-to-html-demo --no-dev --no-interaction --prefer-dist
npm ci --ignore-scripts --prefix _sources/pdf-to-html-demo
npm audit --prefix _sources/pdf-to-html-demo
npx --prefix _sources/pdf-to-html-demo playwright install --with-deps chromium firefox
python -m pip install --require-hashes -r tools/site-requirements.txt
python -m pip install --require-hashes -r _sources/pdf/tools/public-key-validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/html-to-pdf/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html/tools/source-integrity-validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-to-html-demo/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-images/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf/vendor/pdftoolkit/pdf-fonts/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/opentype/tools/validation-requirements.txt
python -m pip install --require-hashes -r _sources/pdf-codecs/tools/jpeg-validation-requirements.txt
$readerConsumer = python tools/check_sources.py --source-root _sources/pdf --pdf-to-html-root _sources/pdf-to-html --reader-consumer
python -m pip install --require-hashes -r "$readerConsumer/vendor/pdftoolkit/pdf-reader/tools/source-mac-validation-requirements.txt"
python -m pip check
python _sources/pdf-images/tools/build_poppler.py --output _build/poppler
$docsRevision = git rev-parse HEAD
python tools/build_docs.py --source-root _sources/pdf --opentype-root _sources/opentype --codecs-root _sources/pdf-codecs --images-root _sources/pdf-images --pdf-to-html-root _sources/pdf-to-html --html-to-pdf-root _sources/html-to-pdf --demo-root _sources/pdf-to-html-demo --docs-revision $docsRevision --image-pdftoppm _build/poppler/build/utils/pdftoppm --remote
```

The preflight compares every FR/EN heading level in the inventory that will be
rendered, before expensive oracles. A missing translation or different structure
blocks the build; `guide-headings-validation.json` records the checked routes.
Rendering reuses the same contract for translated anchors.

`tools/build_docs.py` verifies published commits and tags, retained sources
and normative generations. It exports the API, executes all examples,
checks their PDFs with qpdf and independent readers, renders every page,
builds the site and checks its links. `--docs-revision` expects the complete
40-character SHA of the documentation commit; it does not replace package
revisions in the manifest. Tool paths can be specified with `--php`,
`--qpdf`, `--openssl` and `--pdftoppm`.

To rebuild only the rendering from already-validated inputs:

```sh
reader_consumer=$(python tools/check_sources.py --source-root _sources/pdf --pdf-to-html-root _sources/pdf-to-html --reader-consumer)
php tools/export_api.php _build/api.json _sources/pdf resources/sources.json _sources/opentype _sources/pdf-to-html "$reader_consumer" _sources/pdf-codecs _sources/pdf-images _sources/html-to-pdf
python tools/build_site.py --content-root . --source-root _sources/pdf --opentype-root _sources/opentype --codecs-root _sources/pdf-codecs --images-root _sources/pdf-images --pdf-to-html-root _sources/pdf-to-html --html-to-pdf-root _sources/html-to-pdf --demo-root _sources/pdf-to-html-demo --demo-build _build/html-demo --sources resources/sources.json --docs-revision "$(git rev-parse HEAD)" --api _build/api.json --pdf-dir _build/pdfs --pdf-preview-dir _build/pdf-pages --output _site --base-path /
python tools/check_site.py _site
```

Use an empty output directory when pages are removed or renamed. The
generator does not delete files in an existing directory; the checker
reports obsolete pages. `_sources/`, `_build/` and `_site/` are working
directories ignored by Git.

## Preview and verification

The central site uses `--base-path /` for publication and local preview:

```sh
python -m http.server 8000 --directory _site
```

Open [localhost:8000](http://localhost:8000/) to check navigation, search,
the mobile menu, previews and downloads. Poppler renders images of every
PDF page. A native PDF viewer is also offered in a collapsible section;
its operation depends on the browser. Open and download buttons remain
available for every example.

`tools/check_site.py` verifies the page inventory, linked files, anchors,
unique identifiers, main headings, search, package coverage and PDF/source
pairs. The `exampleSources` manifest distinguishes generated PDFs from
reading inputs, with hashes of PDFs, sources and console output. The
checker validates provenance links, console-output escaping and all three
input pages. All package sources link to their published commits; the
documentation commit retains its own provenance.

PHP mechanism tests and checks remain in the core and module repositories.
Core CI validates examples on PHP 8.3, 8.4 and 8.5. From the core checkout,
Python checks use its locked dependency files and
`tools/validate_mechanisms.py`, `tools/validate_adobe_supplement.py` and
`tools/validate_adobe_encryption.py` scripts. Encryption checks require
qpdf 12.1 or later.

## Publication

This repository's Pages workflow prepares sources at manifest revisions,
installs locked dependencies, exports the API, produces and validates PDFs,
renders their pages with Poppler, builds the site with `--base-path /` and
runs the checker before deployment. Pages and identity write permissions
are reserved for the deployment job.

The central repository owns root publication. The former `/pdf/` project
site retains redirects from its HTML routes to central routes, passing
query parameters and fragments through. Its old binary downloads remain
accessible. Package repositories retain their sources, tests, releases
and CI; their changes affect the published reference only after an explicit
central-manifest update.

Generated HTML and PDFs are produced during the build. To add a generation
example, write the script in its package repository, then its tutorial or
recipe in this repository and declare its route in `tools/build_site.py`.
Verification fails if a core script has no corresponding page. For a module
example, declare its package, source/input paths and expected page count in
`EXTERNAL_EXAMPLES`, then retain its console output and previews during
the build.

## Documentation languages

English is published at the root; French pages are under `/fr/`. Shared English
Markdown lives in `docs/en/`; the original `docs/` guides are French. Packages
keep English guides alongside their code and French counterparts in `docs/fr/`
or `README.fr.md`, `SECURITY.fr.md` and `CHANGELOG.fr.md`.

Add or update both translations together, keeping the same heading hierarchy.
`tools/localization.py` owns explicit interface translations and locale routes.
The builder pairs heading IDs for the language selector, preserves old French
section links, and records the actual translated source path and hash. PDF
examples and original references are shared unchanged by both languages.

Run `node tests/site_locales.cjs` and the full site checker. They verify the
language switch, search filters, section anchors, clipboard messages, each
locale's API inventory, reciprocal alternates and compatibility routes.

## HTML derivation inputs

The optional `--node` argument selects the Node executable and defaults to
`node`. The harness also receives the selected `--php` for its fixture
subprocesses instead of relying on a different PHP on PATH. Rendering oracles
use the selected `--pdftoppm`. The default profile and site frames execute no
runtime; explicitly enabled cases are checked in the private validation
workspace. Every module guide retains its EN/FR counterpart.

The released PDF-to-HTML checkout under `_sources/pdf-to-html` is selected independently. Its installed core and reader must exactly match its own published lock (versions and both source/dist commits), independently of the documented core/Reader pins. HTML 0.10.0 runs its oracles and tutorial 35 with its published lock, which selects Reader 0.8.2. The documented Reader 0.8.2 comes from that HTML vendor; its guides, API, tutorial 12 and oracles all use that selection. Core 0.12.4 retains its own published lock with Reader 0.8.1, Fonts 0.2.1 and Images 0.2.2 for its development examples. HTML 0.10.0 executes with its independently locked canonical core 0.12.2; that runtime identity remains distinct from the documented core 0.12.4. Reader examples/oracles load that consumer’s actual core. `_build/validation-sources.json` records both validation environments and their exact package commits. The API exporter registers only the selected HTML and reader namespaces against their chosen trees. Module guides appear under `/modules/to-html/` in both languages. Tutorial 35 copies the input PDF, renders every page and runs the module CLI to produce actual HTML plus JSON diagnostics. `derivedHtml` inventories output HTML separately from documentation routes, with package/SHA provenance and sandboxed frames; the site checker rejects active content in these previews. The supplied 74-page original remains in the package and is linked at its selected release commit.

The Reader inspection guide is published at `/modules/reader/inspection.html`
and `/fr/modules/reader/inspection.html`. The build runs the independent
`validate_inspection.py` oracle against the selected Reader, using pypdf and
qpdf. It compares original properties and references, MCID/MCR/OBJR trees, role
mappings, associated files and budgets; streams remain opaque. The
`reader-inspection-validation.json` report extends the Reader evidence without turning
inspection into PDF/UA certification.

## Browser demo and visual gallery

The native [demo page](https://pdftoolkit.github.io/modules/to-html/demo/index.html)
and its French counterpart integrate a separately released application.
Documentation 0.21 selects demo 0.4.5 with HTML 0.10.0, Reader 0.8.2 and eleven gallery cases,
including an original LuaLaTeX PDF with MathML structure elements.
`resources/demo-source.json` selects its stable version, annotated tag and peeled
commit. This is a distinct application source pin; `resources/sources.json`
continues to describe only PHP packages. Executable examples, fixture generation,
UI fragments, JavaScript, runtime assembly and licences remain in the demo repository.

`tools/html_demo.py` uses explicit source, artifact, gallery and build objects.
The build verifies the selected demo checkout and published tag, invokes
`tools/build_demo.py` with the selected PHP, Node, Poppler and released HTML
checkout, and rejects draft provenance. Every file is checked against a bounded
path/size/SHA-256 inventory. The copied application is recorded under `htmlDemo`
in the site manifest, separately from package identities and tutorial `derivedHtml`.
HTML, PHP and LaTeX example sources have `.html.txt`, `.php.txt` and `.tex.txt` extensions; no raw
application output becomes an executable documentation page.

Every demo 0.4 case supplies `files.inspection`, a bounded JSON artifact whose
hashes and original-PDF identity are verified before publication. Gallery and
application manifests also record `readerPackage`, checked against the runtime’s
locked Reader. The PDF structure tab and JavaScript-free JSON download expose
this inspection independently of HTML derivation. The original PDF and a
completed snapshot survive conversion errors, cancellation or timeout; original
values remain inert text and associated files are never opened.

Assets live under `/assets/html-demo/` and are shared by both locales. Only the
demo pages load the application's module script and broaden their CSP for local
WebAssembly, isolated Workers and blob resources. Imported output is displayed
in an empty sandbox; the single explicit reset gallery profile may enable only
the verified library runtime in a sandbox without same-origin permissions. Its
inline script permission is an exact SHA-256 CSP hash recomputed from the selected
reset asset; it never enables arbitrary inline scripts. Compressed runtime files
are also checked against bounded decoded byte counts and hashes.
Other documentation pages keep their existing content security policy.

The overview, graphics and signature guides show static comparisons of source
PDF previews with actual Chromium captures of derived HTML. Each card links to
the selected interactive example and its PDF/source downloads, without loading the
demo runtime or changing these guides’ CSP. The gallery records the browser version
and image dimensions; the full site check validates those facts, exact PNG bytes,
bilingual routes, source provenance, case inventories and all comparison links. CI also installs the demo's locked Playwright dependency and
runs its Chromium/Firefox oracle against the actual generated site. Reports and
screenshots are retained in the `browser-demo-evidence` artifact. To reproduce:

```sh
(cd _sources/pdf-to-html-demo && npx playwright install --with-deps chromium firefox)
python -m http.server 8080 --bind 127.0.0.1 --directory _site
# In another terminal, once the server is ready:
node _sources/pdf-to-html-demo/tests/browser.cjs --base-url http://127.0.0.1:8080 --output _build/demo-browsers --site
```

The old project site's existing manifest contract covers the native demo page
redirects and copies the inventoried `.txt`, JSON, JS, CSS, WASM, ZIP, PDF and PNG
assets byte-for-byte. The demo application has its own release; the central site
may select it only after that release is published and qualified. The site's
annotated release follows exact-commit build, deployment and compatibility checks.

The full build also runs the released demo’s `tools/validate_demo.py` with
`--require-release`: independent PDF, HTML5 and PNG checks retain their report in
`_build/html-demo-validation.json`. Install its hashed validation requirements
in the same oracle environment before building.

## Native HTML-to-PDF generation

The eighth package, `pdftoolkit/html-to-pdf` 0.6, comes from the published `_sources/html-to-pdf` checkout passed as `--html-to-pdf-root`. HEAD, tag and clean state are checked; its lock and installed dependencies must match, including Masterminds HTML5, Sabberworm and Symfony CssSelector. Examples use its real autoloader in a separate process. The API loads only `PDF\HtmlToPdf\` and parser namespaces, preserving the PDF namespaces already selected. `executionDependencies.htmlToPdfValidation` identifies this environment separately from core examples and the inverse derivation.

The build first checks registry consistency with `tools/check_css_coverage.py --report <output.json>`, then runs `php -d memory_limit=512M examples/generate.php <output>`, then the package's independent `tools/validate_pdf.py` oracle with qpdf, pypdf and Poppler. It publishes the invoice, catalogue, multipage document and CSS1 borders example under `/modules/from-html/` in English and French, with actual PDFs and every rendered page. Generation-receipt fingerprints must match the HTML sources and PDFs. HTML sources are inert `.html.txt` downloads, also displayed as escaped text. The `html-to-pdf-validation/validation.json` report and rendered images are retained as build evidence.

The coverage and `css-levels` guides come from the same release. Validation proceeds through CSS1, CSS2.0/2.1, then later modules; the site does not present the initial profile as full CSS1 conformance or its tags as PDF/UA or PDF/A certification.

The 0.3 selection preserves the four examples and their complete standard receipt. It adds a fifth PDF, the historical W3C `test5526c.htm` sample, in a second `#w3c-css1` panel on `/modules/from-html/css1.html` and its French counterpart. The build runs `examples/generate-w3c.php`, then `tools/validate_w3c_css1.py` against this PDF and its separate receipt. This independent oracle checks the unchanged source bytes, receipt, page, text, boxes and Poppler rendering; the published preview comes from that native rendering.

The generator stays in the module and the source retains its `resources/css1/w3c/test5526c.htm` path. The site publishes `/examples/from-html-w3c-css1.pdf`, its `.html.txt` source, `.manifest.json` receipt and `.validation.json` report. The checker rejects a source, generator or PDF with a different identity, a failed report or radio snapshots that were not explicitly declared. The eight cards, panels without duplicate identifiers, language links and downloadable evidence are tested together.

This release’s CSS1 registry has 52 partial entries and 10 unsupported entries; none is fully qualified. The package guides describe explicit widths, float contexts restricted to one page and rejected placement combinations. This sample does not complete CSS1 or constitute PDF/UA or PDF/A certification.

The 0.4 selection adds a sixth native PDF in the `#text-spacing` panel of the
same CSS1 guide. It runs `examples/generate-text-spacing.php`, measures the exact
HTML and explicit Noto Sans face in Chromium and Firefox with
`tools/validate_text_spacing.cjs`, then passes that browser receipt to
`tools/validate_text_spacing.py`. The browser process reuses the demo's locked
Playwright installation through an explicit `NODE_PATH`; it fetches no resources.
The independent PDF oracle checks Unicode, glyph positions, link bounds and
continuation across pages, and retains all three native 96 dpi renders.

`TextSpacingEvidence` binds the source, font and PDF hashes to complete passing
PDF/browser receipts. It rejects missing browser engines, false or absent checks,
incorrect page inventories and modified previews. The site publishes the PDF,
inert `.html.txt` and `.php.txt` sources, `.manifest.json`, `.validation.json`
and `.browsers.json` under `/examples/from-html-text-spacing`, with three distinct
page previews. Build evidence remains under `html-to-pdf-validation/text-spacing/`.
These scoped witnesses do not establish complete CSS1 or browser print equivalence.

The 0.6 selection adds `#fonts` (three pages, introduced by 0.5) and
`#text-formatting-pdf` (two pages) to the same CSS1 guide. Both run their own
`examples/generate-*.php`, `tools/validate_*.cjs` and `tools/validate_*.py` in the
selected module checkout. Font evidence requires 4,060 PDF checks and
1,826 Chromium / 1,817 Firefox checks, with each documented difference asserted.
Text-formatting evidence requires 451 PDF checks and 32 checks per browser.
The selected fonts and HTML are hashed against the generator receipt and both
independent reports. The font catalog is downloadable as
`from-html-fonts.bindings.json`; its five explicit font programs are recorded
separately from CSS family labels. The six intended font fallback notes remain
visible in its generation receipt.

Both witnesses publish `.manifest.json`, `.validation.json` and `.browsers.json`
next to their PDF, inert HTML and PHP downloads. All five native page previews
are checked against the exact renderer hashes. The 2 font browser captures and
16 text-formatting captures are retained in the corresponding `.browser/`
directories, listed with their hashes in `browserAssets` and linked from both
language variants. Missing or modified captures, catalogs, checks or previews
fail site validation. Continuous browser geometry and the native page model
remain separate; these witnesses do not assert identical browser pagination or
complete CSS1 conformance.
