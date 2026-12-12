# Documentation changelog

[English](CHANGELOG.md) · [Français](CHANGELOG.fr.md)

## [0.21.0] - 2026-12-12

- Select PDF-to-HTML 0.10.0, Reader 0.8.2 and Codecs 0.1.2, and publish their English/French guides and API from the exact released sources. An image that cannot be read now keeps a size-preserving placeholder and a diagnostic stating the reason instead of stopping the conversion of its document. A JPEG that browsers display as the PDF defines it is reused without being decoded, including progressive files whose Adobe segment carries application bytes and files that only an embedded ICC profile or an Exif block set apart, which are copied without them.
- Select demo 0.4.5, rebuilt with these releases. Describe in English and French what happens to the images of an imported file and the limits of the demo: reused JPEG data is not decoded, decoded images are charged to a budget of 300,000 source instructions, and the 30-second limit still stops the whole conversion.
- Preserve the eleven gallery examples and every other package selection.

## [0.20.1] - 2026-12-09

- Select demo 0.4.4. When an import cannot start because the page lacks a browser capability, its message now names that capability; only a page without a secure context is asked to use HTTPS or localhost. Preserve the eleven gallery examples, the runtime packages and every other package selection.
- Explain in English and French why WebAssembly can be absent from a page in a browser that supports it: the Firefox preference `javascript.options.wasm`, or NoScript's `wasm` permission. Both give the same local report, and the demo does not work around either restriction.
- State that the report received from the Firefox 157 environment is reproduced in real engines started with WebAssembly switched off, while NoScript itself is not run; its cause there remains unconfirmed.

## [0.20.0] - 2026-12-04

- Select HTML-to-PDF 0.6.0 and publish its English/French font and text-formatting coverage from the exact released source.
- Add the three-page font witness and two-page text-formatting witness, extending the native gallery to eight examples and sixteen PDF pages without changing existing routes.
- Generate both examples with their module scripts; retain the complete independent PDF/browser reports, explicit font catalog and browser captures. Verify source, font, PDF and rendered-page hashes, full check inventories and asserted browser differences.
- Test altered font labels, incomplete checks, missing browser captures and modified previews; keep the two new CSS1 panels and all downloads available in English and French.
- Preserve the other package selections and demo release. The registry remains explicit: 55 partial entries and 7 unsupported entries, with no complete CSS1 or PDF certification claim.
- Resolve same-page links through the real localized headings, including accented French fragments, while preserving published IDs and aliases.
- Pin the documentation build to the qualified Ubuntu 24.04 runner image, preserving Reader's required native image-codec checks when newer distribution builds omit Ghostscript's public JPEG 2000 filter.


## [0.19.0] - 2026-11-09

- Select HTML-to-PDF 0.4.0 and render its English/French text-spacing and first-line indentation guides from the exact published source.
- Add a sixth native example with three PDF pages, Unicode combining marks, signed spacing and paragraph continuation. Keep all existing examples and routes, with separate anchors on the CSS1 guide.
- Run the module's independent Chromium/Firefox measurements and PDF oracle. Publish the HTML/PHP source, generation receipt, PDF validation and browser measurements; bind every preview to the validated native render.
- Test incomplete or modified evidence, bilingual gallery cards, distinct preview panels and all three page identities. Preserve explicit shaping/layout limits and the registry's 52 partial / 10 unsupported entries; no complete CSS1, PDF/A or PDF/UA claim.
- Preserve every other selected package and the existing browser demo release.

## [0.18.0] - 2026-11-09

- Add a fifth native HTML-to-PDF example: the unchanged historical W3C `test5526c.htm` source, its one-page PDF and native preview in a second CSS1 guide panel. Preserve the four existing examples and routes.
- Run its dedicated generator and independent PDF oracle, publish source/PDF fingerprints and downloadable generation/validation receipts, and check their identities in both languages.
- Select published HTML-to-PDF 0.3.1 and update its documentation with bounded floats, explicit static radio snapshots and the CSS1 coverage totals: 49 partial entries and 13 unsupported entries, with no full-conformance claim.
- Select published demo 0.4.3 with a real WebAssembly/JSPI startup probe and an Asyncify fallback when JSPI cannot execute. Preserve the eleven gallery examples and rebuild the runtime from the selected maintenance releases.
- Explain the local startup report in English and French: stable failure stage/code, selected runtime and page capability flags, without PDF data or automatic transmission. Distinguish startup deadlines from PDF processing and retain explicit limits on the unconfirmed Firefox 157 environment.
- Select maintenance releases core 0.12.4, Images 0.2.3, OpenType 0.4.1, Codecs 0.1.1, PDF-to-HTML 0.8.4 and HTML-to-PDF 0.3.1, whose development locks use corrected `symfony/filesystem` 7.4.23. Preserve Reader 0.8.1, Fonts 0.2.1 and existing public APIs; each validation environment retains its own published lock.

## [0.17.1] - 2026-11-02

- Select HTML-to-PDF 0.2.2 and publish its revised English/French documentation with self-contained descriptions of the module’s behavior and limits.
- Preserve the explicit CSS1/CSS2, PDF/UA and PDF/A coverage limits, all examples and every existing route.

## [0.17.0] - 2026-11-02

- Select demo 0.4.1 with canonical runtime dependencies; preserve the eleven inspection/conversion cases and native/WebAssembly validation.
- Select core 0.12.3, Reader 0.8.1, Images 0.2.2, Fonts 0.2.1 and PDF-to-HTML 0.8.3 from their published canonical package releases; retain each consumer’s independently locked execution dependencies.
- Use `pdftoolkit/pdf` as the canonical core package from 0.12.2 in installation guides, API ownership and selected-source validation. Preserve historical consumer identities, reject ambiguous core installations and keep existing API and compatibility routes.
- Select HTML-to-PDF 0.2.1 and document its independent CSS1 border sides, declaration validation and explicit stylesheet imports in English and French. Keep the CSS1 coverage limits visible.
- Add a fourth generated example showing eight painted border styles, asymmetric edges and computed colours, with the actual PDF, all rendered pages, inert HTML and PHP sources, and source fingerprints.
- Require all four example receipts in the build; validate the bilingual gallery, navigation, source downloads and single preview panels while retaining existing routes and independent package boundaries.

## [0.16.0] - 2026-11-02

- Integrate the eighth published package, HTML-to-PDF 0.1.0, with its API, English/French guides and separate validation dependencies. Preserve other package releases and locks.
- Publish actual invoice, catalogue and multipage PDFs with every rendered page, their generator and inert HTML sources verified against generation-receipt fingerprints.
- Run independent qpdf/pypdf/Poppler validation in the build and retain evidence. Document explicit limits, application-supplied resources and CSS1-first progression through CSS2.0/2.1 and later modules, without full-conformance or PDF/UA/PDF/A certification claims.


## [0.15.0] - 2026-11-02

- Publish Reader 0.8.0’s source-inspection guide and API: original tag trees, typed PDF properties, pages and object references, namespace role mappings and associated-file metadata, with explicit budgets and opaque streams.
- Select HTML 0.8.2 and demo 0.4.0. Add the bilingual PDF structure tab, exact-source inspection JSON downloads and retained inspection/PDF results when HTML conversion fails, is cancelled or times out.
- Verify every new demo snapshot’s bytes, schema and original-PDF identity; require matching Reader provenance across gallery, application and browser-runtime manifests. Keep previous demo manifest formats supported.
- Run the independent pypdf/qpdf inspection oracle in the full site build. Keep source values inert in the interface and distinguish read-only inspection from HTML derivation, PDF editing and conformance validation.
- Source documented Reader 0.8.0 from HTML’s released vendor; preserve core 0.12.1 and its published Reader 0.7.0 development lock, without republishing unchanged packages.

## [0.14.0] - 2026-11-02

- Select HTML 0.8.1 to preserve filtered stylesheet links associated with structure elements, while keeping the strict Supplement content rules and independent script/network permissions.
- Select released HTML 0.8 and demo 0.3 with exact source identities. Document the separate embedded-stylesheet capability, explicit LaTeX catalogue interoperability, preserved CSS fallbacks and list layout corrections in English and French.
- Introduce the demo with a short beginner workflow. Keep original HTML as the default source view and offer optional visual formatting without changing MathML whitespace, copies or downloads. Make results and source PDF downloads easier to find.
- Add the real LuaLaTeX MathML structure example, its TeX source and reproducible provenance alongside the existing ten examples. Verify native PHP/WebAssembly identity and mathematical geometry in Chromium and Firefox.
- Link directly to the publisher's derivation PDF while retaining the archived source and fingerprint. Include associated stylesheet and real MathML browser oracles in the complete site build and preserve existing compatibility routes.

## [0.13.0] - 2026-10-29

- Preserve the former HTML `InlineFaxBits` and `InlineFaxCodes` API addresses in both languages by redirecting them to their shared Reader implementations, including existing member fragments.

- Select Images 0.2.1 from its independent published checkout, including its aligned French/English architecture guide. Preserve the separate locked dependencies used by core examples and module oracles.

- Select published core 0.12.1, Reader 0.7, Images 0.2, Fonts 0.2, OpenType 0.4,
  HTML 0.7 and independent Codecs 0.1 from their exact annotated tag commits.
  Build all seven API inventories and package guides from these released sources.
- Document native-first image decoding and automatic use of the optional PHP
  library, with explicit installation guidance, resource limits and profile
  boundaries. Update English/French EC3, page/action, native-import, image,
  font/OpenType and core migration guidance with the corresponding evidence.
- Integrate released demo 0.2.1 and ten reproducible examples, including JPEG,
  JPEG 2000 and JBIG2 conversions in local PHP/WebAssembly Workers. Retain all
  four runtime package identities, original PDFs, derived assets and licences.
  Bring offscreen result frames into view before checking widget interactions in
  Chromium and Firefox; retain the same time, memory and pixel assertions.
- Expand the full build with independent Reader/Codecs/image/font oracles,
  pinned JPEG 2000 and Poppler tools, packed/16-bit samples and Chromium/Firefox
  colour/alpha/ICC witnesses. Keep normative evidence and known oracle limits
  distinct from independent-decoder comparisons.
- Validate bilingual navigation, API/source provenance, downloads, PDF previews,
  embedded demo behavior and the unchanged legacy compatibility routes before
  publishing the independently versioned documentation.

## [0.12.0] - 2026-10-28

- Integrate the independently released PDF-to-HTML browser demo and seven reproducible examples, while keeping the PHP package releases unchanged. Select the demo with its own annotated tag and exact source commit.
- Add paired source-PDF and derived-HTML screenshots directly to the English/French overview, graphics and signature guides, with links to the interactive examples, source PDFs and PHP code. Record the real Chromium screenshot provenance.
- Run local PDF conversion in a bounded PHP/WASM Worker using inventoried, locally served assets. Keep selected documents in browser memory, isolate previews and permit only the verified reset example's content-addressed library script through its exact CSP hash.
- Verify all demo assets and runtime hashes, both browser engine variants, bilingual navigation, guide comparisons and Chromium/Firefox behavior alongside the complete API, PDF, link and legacy compatibility checks.

## [0.11.0] - 2026-10-28

- Select published PDF-to-HTML 0.6.0 at its exact annotated tag commit, preserving the independently selected core, Reader, image/font and OpenType versions.
- Publish the complete English/French signature guide, updated clause ledger and executable explicit-certificate example. Explain appearance rendering, content/form/attribute corrections and the distinction between signature integrity, trust and subsequent-change permissions.
- Run independent appearance and signature oracles during the full documentation build; retain PHP and browser evidence in the HTML package qualification. Validate all API pages, routes, source links, PDF previews and compatibility addresses.

## [0.10.1] - 2026-10-28

- Select published PDF-to-HTML 0.5.1 at its exact annotated tag commit and update the English/French installation, package, tutorial and source links.
- Publish the corrected MathML placement guidance: generated Layout display declarations preserve native mathematical layout; root block Placement uses `math[display="block"]`, with explicit author CSS and MathML display kept authoritative.
- Link the module's clause evidence and Chromium/Firefox validation procedure, retaining the distinction between exercised layout cases and general rendering or accessibility conformance. Keep the other package pins and all legacy routes/downloads unchanged.

## [0.10.0] - 2026-10-15

- Select published core 0.11.0, Reader 0.6.0, images/fonts 0.1.12, HTML 0.5.0 and independent OpenType 0.3.0 from exact annotated tag commits.
- Update English/French protected-revision, authentication, EC3, font and migration documentation. Add Reader physical-history/structural-policy guides and eight OpenType axes/metadata/metrics/outline guides to navigation and required-route checks.
- Run independent Reader history and encrypted-UR3 oracles in the full build, alongside the updated signature, certificate, HTML and rendering validations. Preserve explicit unsupported mechanisms and independent-tool limits.
- Keep documentation/package provenance separate and preserve every legacy route and binary download through the compatibility build.

## [0.9.2] - 2026-10-15

- Select published core 0.10.0, Reader 0.5.1, image/font modules 0.1.11 and
  PDF-to-HTML 0.4.2; retain independent OpenType 0.2.0 and exact source commits.
- Add the bilingual protected-revisions guide and tutorial 37 from the actual
  `protected-form-fill.php` example: bounded Tx/Ch/Btn filling, historical
  FieldMDP locks, isolated Tx appearance replacement, listed P3 markup and
  explicit per-operation UR3 authority/saving checks. Preserve the unsupported
  templates, rich text, external chains, new resources and PKI boundaries.
- Run the independent incremental-permissions oracle during every full build;
  retain its CMS/pixel evidence and pyHanko policy differences in private build
  reports rather than interpreting them as general conformance or trust.
- Select one installed Reader by exact version and lock/installed source/dist
  commits, preferring the core consumer and retaining the HTML fallback for
  older pins. Use the same source for its API, guides, tutorial and oracles.
  Validate HTML separately against its unchanged core 0.9.1/Reader 0.5.0 lock;
  record both real runtime provenances without rewriting published locks.

## [0.9.1] - 2026-10-15

- Document reader 0.5.0 and PDF-to-HTML 0.4.1 from their published commits,
  preserving the independently selected core, image/font and OpenType releases.
- Publish the reader's public-key authentication guide in English and French,
  with navigation, required-route checks and reciprocal language links.
- Explain Adobe.PubSec s3/s4/s5, independent filter keys, deferred EFOpen access,
  authenticated recipient permissions and the DefaultCryptFilter MAC boundary.
  Correct obsolete source-MAC/public-key limitations while retaining explicit
  signature trust, repair, rendering and permission-enforcement boundaries.
- Run the independent reader CMS/key/MAC oracle, four physical-alias/metadata
  cases, two implicit EFF cases and the six-source HTML public-key oracle during
  the full build. Keep generated credentials and hostile PDFs private to validation.
- Preserve the locked source-integrity dependency instructions in both build
  guides and explicitly install the selected reader's hashed oracle requirements.

## [0.9.0] - 2026-10-15

- Document published core 0.9.1, reader 0.4.1, image/font modules 0.1.10,
  independent OpenType 0.2.0 and PDF-to-HTML 0.4.0 from their exact commits.
  Update installation commands, version boundaries and both language selections.

- Explain ordered barcode value preparation, global compression before
  partitioning, exact PMD association and full-widget native appearances.
  Retain the explicit encoder capability, processing budgets, test-image oracle
  boundary and Adobe's single-widget representation ambiguity.
- Document effective annotation ownership/replies/popups, remote-action targets
  and rectilinear measure checks; keep 84 tests/132 assertions separate from
  the 197 intrinsic dictionary rules and incomplete normative coverage.
- Explain PDF 2.0's required native `AP`, the point-only and subtype exceptions,
  Form/state normal appearances and the legal unmatched `AS` consumer behavior.
  Add exact approved EC3 reviews #22/#124 to the four earlier reviews and run
  the independent eight-PDF/eleven-refusal/28-pixel appearance oracle in the build.
  Retain Projection's prohibition on AP when either rectangle dimension is zero.
- Explain actual selected native Type 3 glyph inspection, rendering modes 3/7,
  independent Poppler differences and contextual WTPDF deprecation findings.
  Distinguish recommendations, failures and pending opaque/file-context evidence.
- Add the reader's bilingual source PDF MAC guide to module navigation and
  required-route checks. Document exact current-file coverage, required integrity
  policy, immutable policy composition, framing limits and the signature/PKI boundary.
- Explain optional null dictionary values and bounded physical indirect-reference
  chains, retaining object-stream restrictions and non-null security directness.
- Document reader 0.4.1 terminal Encrypt/Root/Metadata identity preservation and
  unchanged credential entries; run its eleven-case metadata oracle, including
  four independent encrypted-alias cases and explicit high-level reader limits.
- Update tutorial 35 for required source MAC integrity and the 0.4
  `AuthenticationProvider` migration: effective policy argument and returned
  authenticated `ReadDocument`, with shared source/permission checks before adaptation.
  Execute the independent MAC/HTML5 oracle and the complete authenticated example.
- Run independent barcode, Type 3 usage and source-MAC oracles during the full
  documentation build, keeping their verification artifacts private to the build.

## [0.8.0] - 2026-10-15

- Document core 0.8.1, reader 0.3.1, image/font modules 0.1.9, independent
  OpenType 0.2.0 and PDF-to-HTML 0.3.2 in both languages.
- Add a source-audit guide with the 197 executable dictionary rules, four exact
  EC3 reviews, corrected appearance placement and 65-record Adobe errata review.
  Preserve edition differences and explicit incomplete mechanisms.
- Add tutorial 36 with the actual conservative redaction example, both PDF pages,
  fresh-file destruction, shared-resource handling and rejected input boundaries.
  Explain transformed bounds, transitive mask dependencies, descriptor metadata,
  context/type validation and graph-edge work budgets verified by independent readers.
- Explain core 0.8.1 native emission provenance, verified historical signatures,
  complete-delta guards and bounded signing/DSS/timestamp operations. Keep UR,
  general form/annotation changes and PKI trust outside those proved operations.
  Document the redaction font-domain correction and rejection of unused CID
  payloads on simple fonts, with preserved legitimate CID identifiers.
- Expose reader/HTML authentication and OpenType positioning/variation guides in
  module menus; explain verified permissions and incomplete shaping/font domains.
- Explain reader 0.3.1 catalog-only clear metadata, indirect EFF selection,
  fixed V4 keys and reserved Identity filters with seven additional oracle cases.
- Document optional native WTPDF XML rich-text comparison and its bounded parser.
- Run EC3 source-binding, destructive-redaction and native HTML authentication
  oracles in the full documentation build, keeping private validation outputs
  separate from published tutorial artifacts.

## [0.7.0] - 2026-10-15

- Document PDF-to-HTML 0.2.1 and PDF reader 0.2.3 from their published tags and
  exact commits; retain the unchanged core, image, font and OpenType releases.
- Publish seven paired English/French HTML-derivation guides, including a
  clause-by-clause Deriving HTML 1.2 ledger, policy construction and graphics
  export with an application-supplied rendering engine.
- Expand tutorial 35 with executable figure-export and safe form-reset examples,
  explicit source/runtime boundaries and the actual semantic HTML output.
- Run the module's independent glyph, inline-image, CCITT, graphics, HTML5 and
  Node runtime checks during the documentation build. Preserve original
  reference bytes, package provenance, every public download and legacy route.
- Align installation commands, API links and contributor instructions in both
  languages with the selected releases.
- Explain standalone Form/OBJR clipping, transparency and page-space viewports,
  verified with independent PDF programs and Poppler pixels.

## [0.5.1] - 2026-10-14

- Document core 0.7.1 and PDF reader 0.1.9 from their published sources;
  retain image/font modules 0.1.8 and independent OpenType 0.1.0.
- Follow the core's `resources/reference-documents/` directory for all eighteen
  original reference PDFs, preserving supplied filenames and verified bytes.
- Update English/French guides, tutorials, API provenance and repository links
  while retaining every existing public PDF download URL and physical-page anchor.

## [0.5.0] - 2026-10-14

- Document core 0.7.0 and optional PDF modules 0.1.8 from their published tags;
  preserve independent OpenType 0.1.0 and separate documentation provenance.
- Publish paired English/French guides for the eleven-source PDF 2.0 bundle,
  its objects, algorithms, validation evidence and explicit conformance limits.
- Expand edition-specific API panels and search to the full base dictionary
  inventory, including variable keys and original normative English excerpts.
  Keep translated project-authored summaries and source approval states distinct.
- Add executable tutorials with actual PDF previews for XMP/declarations,
  encrypted payloads, qualified namespaces, modern signatures and timestamps/DSS.
- Extend the bilingual path to 34 tutorials with geospatial measurements and
  structure destinations; explain PDF2 standard-font metrics explicitly.
- Link the clause-by-clause WTPDF requirement review and check its source identity,
  declared execution boundaries and evidence paths during every documentation build.
- Run independent metadata, AES-GCM/CMS/MAC, historical-timestamp and tagging
  oracles in the site build; validate every linked original's byte identity.
- Update installation, runtime requirements, architecture, security review,
  package boundaries, READMEs and navigation while preserving existing URLs.

## [0.4.0] - 2026-10-14

- Add independent OpenType 0.1.0 alongside the PDF core and optional converters:
  exact released source checkout, API components, navigation and complete English/French guides.
- Explain Unicode mapping, metrics, ligatures, small capitals, alternate selection
  and direct object construction, with explicit coverage and remaining mechanisms.
- Document core 0.6.2 and link the unchanged ISO 32000-2:2020 EC3 original in its
  public repository. Record PDF Association sponsored access and verify source bytes.
- Keep optional PDF modules at 0.1.7; preserve existing routes, previews, downloads
  and compatibility aliases. OpenType adds no production dependency to the core.

## [0.3.0] - 2026-10-14

- Document core 0.6.1 and optional modules 0.1.7 from their published versions;
  preserve separate package commits and documentation provenance.
- Add complete English/French PDF 2.0 guidance and tutorial 27, including the
  actual PDF, embedded-font rendering, Unicode F/UF names and CSV bytes.
- Explain AF owner associations, corrected named MCAF content, frozen native
  emission facts, PDF 2.0 Form resources and bounded source-date validation.
  Keep dictionary UTF-8 text distinct from font/CID content encoding.
- Add edition-specific ISO 32000-2 pilot API panels and search records; table
  numbers no longer attach an ISO1 source to ISO2 definitions or native MCAF.
- Record the private supplied EC3 source through metadata and physical pages,
  without publishing its personalised PDF or generating a broken download URL.
- Distinguish ISO-approved Completed from TWG-approved Accepted corrections,
  introduced/deprecated/prohibited features, R5 rejection and PDF 2.0 CMS
  permissions; keep the complete catalogue, R6 and remaining mechanisms pending.
- Preserve all 26 existing lessons, reference PDFs, shared downloads, locale
  routes and legacy aliases. Validate bilingual structure, provenance regression
  cases and the actual example through the independent PDF 2.0 oracle.

## [0.2.0] - 2026-10-14

- Publish complete English and French guides, all 26 tutorials, recipes and
  package documentation, with English as the default site language.
- Add matching-page language navigation, translated search and clipboard
  messages, localized source provenance and reciprocal search-engine alternates.
- Preserve search filters and map translated section anchors when switching
  languages; keep existing French addresses available through compatibility
  redirects and share unchanged PDF, source and reference downloads.
- Validate both complete API inventories, equivalent pages, locale links,
  heading mappings and the user-facing language/search/copy behavior.
- Select core 0.5.5 and optional modules 0.1.6 from their published tags.

## [0.1.3] - 2026-10-14

- Add responsive inner spacing to the PDF, reader output and source-code panel
  introductions across the tutorials and examples. Keep titles and descriptive
  text away from the borders while preserving preview, toolbar and code layouts.

## [0.1.2] - 2026-10-14

- Keep the component search input at its normal control height on desktop and
  mobile. Remove a flex basis that incorrectly applied 230 pixels to its height
  inside a column label; retain the responsive width and minimum 44-pixel height.
- Fingerprint stylesheet URLs from their content so browsers load updated styles
  after a documentation deployment instead of retaining a cached previous version.

## [0.1.1] - 2026-10-14

- Document Composer installation of all four PHP libraries from Packagist,
  including optional modules and the core's independent installation.
- Link the published Packagist packages from package cards, module entry points
  and API package indexes.
- Distinguish application installation from the locked development checkout
  used to execute tutorials and build their actual PDF results.
- Select core 0.5.4 and module 0.1.5 source releases for the documented package
  versions and installation commands.

## [0.1.0] - 2026-10-14

- Centralize PDFToolkit documentation at https://pdftoolkit.github.io/ in a
  dedicated repository, with shared guides, tutorials, API pages and real PDFs.
- Add dedicated entry points and centrally rendered guides for the core, reader,
  image converters and font converters.
- Separate documentation provenance from each package's published version and
  exact source commit. Validate stable source pins and generated source links.
- Select core 0.5.3 and optional module 0.1.4 releases for this first documentation
  version, with their published tags and exact package commits.
- Preserve existing `/pdf/` navigation, queries, fragments and binary downloads
  through a compatibility deployment.
