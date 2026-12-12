# HTML gallery and local conversion

Explore real PDFs, their derived HTML, the PHP or LaTeX source behind each example,
and the diagnostics that explain the result. The gallery keeps the input PDF,
rendered page previews, exact HTML source and byte hashes together. Its code lives
in the separately released [PDF-to-HTML demo 0.4](https://github.com/PDFToolkit/pdf-to-html-demo),
using the stable [HTML converter 0.10](https://pdftoolkit.github.io/modules/to-html/index.html).

## Try an example first

1. Open the [interactive demo](https://pdftoolkit.github.io/modules/to-html/demo/) and choose an example. No installation is needed.
2. Use **See the result** to compare the PDF with the web page produced from it. Different line wrapping is normal: HTML adapts to the available width.
3. Download the source PDF to try it yourself, or choose your own file. A tagged PDF contains the headings, lists, tables and reading order the converter needs; a scanned image alone does not provide them.

The **HTML code** tab shows the original output by default. Choose **Readable view**
to add visual indentation and syntax colours without changing its content.
Copying or downloading it preserves the original output, including
spaces that matter to mathematical formulas. Diagnostics explain information
that could not be carried over. A successful conversion is not an accessibility
certificate.

## Inspect original structure

The **PDF structure** tab shows the tag tree before HTML transformations. Expand
its branches, select an element, and inspect its typed PDF properties and links
to captured objects. Pages, role mappings, namespaces and associated files have
separate views. Names and strings retain their hexadecimal bytes; references
retain the object number and generation.

Inspection comes from [Reader 0.8](https://pdftoolkit.github.io/modules/reader/inspection.html),
using a model separate from the converter. A readable untagged PDF remains
inspectable: its catalog and pages are available, and the absent tree is
explicit. After an HTML conversion error, cancellation or timeout, the original
PDF and any completed inspection remain available. **Clear my file** removes
them from the session.

PDF information is inert text. Attachments are never opened or executed;
inspection describes stream metadata without decoding streams or acquiring
external resources. **Download inspection JSON** preserves the captured snapshot
and the source PDF SHA-256. Processing and display limits are reported; a partial
snapshot does not mean that the document is empty. This view neither edits nor
re-exports the PDF and is not PDF/UA validation or signature verification.

## Convert a file on this device

Choose a PDF to convert it directly on this device, inside your browser. The application
loads the conversion engine from this site. It does not
send the chosen PDF, its filename, a password or the result to a server, and does
not save those values in browser storage. Loading the page and its public runtime
assets still makes ordinary requests to the site's host.

Each conversion has a fresh Worker. Cancel stops that Worker. Input size,
execution time and PHP memory are bounded; unsupported or invalid input produces
an error or diagnostics instead of a claim of complete conversion. The published
runtime currently accepts at most 8 MiB of PDF input, allows 30 seconds per job, including runtime loading, inspection and
conversion, and sets a 128 MiB PHP memory limit. Expanded preview documents are
also bounded to 16 million characters. Closing or reloading the page
clears the session. The converter is designed for tagged PDF: visual similarity
to an arbitrary untagged source is not guaranteed.

An image that cannot be read does not stop the conversion of its document. It
keeps a placeholder of its size and is named under **Diagnostics** with the
reason; the rest of the document is converted. A JPEG that browsers display as
the PDF defines it is reused as it is, whatever its dimensions. This includes a
JPEG that only an embedded ICC profile or an Exif block set apart: it is copied
without them. Reused JPEG data is not decoded, so damage inside it is not
detected.

An image that must be decoded is charged to the demo's cumulative budget of
300,000 source instructions, one per sample: at most about 100,000 RGB pixels in
a whole document. An image beyond that budget keeps a placeholder. Decoding runs
in PHP compiled to WebAssembly, more slowly in Firefox than in Chromium, and an
image is also decoded before the converter reports that it cannot represent it,
CMYK for example. The 30-second limit can therefore be reached first, and it
still stops the whole conversion. The
[image guide](https://pdftoolkit.github.io/modules/to-html/image-codecs.html#images-that-cannot-be-converted)
describes these cases and their diagnostics for PHP applications, which choose
their own limits.

The displayed result is isolated from the documentation page. Imported PDFs do
not gain permission to execute scripts, submit forms or navigate the parent
page. Downloads are created locally when requested.

The demo explicitly enables filtered local stylesheets and combines catalogue
HTML Supplements in their PDF order for LaTeX interoperability. It still blocks
PDF scripts and remote resources. The library keeps its strict default selection
of the first catalogue HTML Supplement; applications choose these
[stylesheet policies](https://pdftoolkit.github.io/modules/to-html/policies.html)
explicitly.

## If local conversion cannot start

The gallery remains available without starting the conversion engine. Imports
require HTTPS or localhost, Workers, WebAssembly, Web Crypto and
`DecompressionStream`. Demo 0.4.5 checks these prerequisites, then instantiates a
small WebAssembly module inside the conversion Worker. It also tests an actual
JSPI suspension and resumption before selecting that runtime; otherwise it
selects bundled Asyncify. Asyncify still requires working WebAssembly and does
not bypass browser restrictions.

When the page itself lacks a prerequisite, the message names it. Only a page
without a secure context is asked to use HTTPS or localhost. A page without
WebAssembly or Workers is asked to check the browser settings and extensions
that restrict them. Missing Web Crypto functions or `DecompressionStream` call
for a current browser.

WebAssembly can be absent from a page in a browser that supports it. Two causes
are known. The Firefox preference `javascript.options.wasm` removes it when set
to `false`. NoScript deletes the `WebAssembly` object from the pages and Workers
of a site that has its `script` permission without its `wasm` permission. Allow
WebAssembly for this site, then reload the page. The demo does not work around
either restriction.

If startup fails, open **Conversion engine diagnostic** and choose **Copy
diagnostic**. If clipboard access is unavailable, the report is selected so you
can copy it manually. You can share that text when asking for help without
sharing your PDF. Nothing is sent automatically. This report is separate from
the conversion diagnostics and the downloadable PDF inspection.

Schema version 1 contains only `applicationVersion`, a stable `code`, `stage`,
`runtimeVariant` and the `capabilities` booleans, alongside `schemaVersion`.
The capability flags (`secureContext`, `worker`, `webAssembly`, `crypto`,
`decompressionStream`) describe API availability in the page. They do not prove
that WebAssembly can execute in its Worker: `wasm_unavailable` at
`checking-runtime` records that separate execution failure even when the page's
`webAssembly` flag is `true`. The report excludes PDF content, filename and hash,
raw exception messages and stack traces.

Startup deadlines are distinguished from deadlines reached while inspecting or
converting a PDF. The report identifies the observed stage, not which setting
or extension caused it. Both causes above give the same report:
`runtime_capability` at `preparing-input`, with the `webAssembly` flag alone
`false`. That is the report received from the Firefox 157 / Arch Linux /
NoScript environment. The demo's tests reproduce it in real engines started
with WebAssembly switched off: Firefox through that preference, Chromium through
V8 without its JIT compilers. They do not run NoScript itself, so the cause in
that environment stays unconfirmed until its `wasm` permission is checked there.

## Read the visual examples

The eleven examples cover structure, tables and lists, MathML, form defaults and
reset, widget appearances, signature status, a rendered graphic and decoded JPEG,
JPEG 2000 and JBIG2 images. Compare the source page preview with the derived HTML,
then inspect the generating source and diagnostics.
The HTML download contains the actual conversion output. A rendered PDF preview
is a visual reference, not evidence that an HTML layout is pixel-identical.

The [LaTeX MathML example](https://pdftoolkit.github.io/modules/to-html/demo/?sample=mathml-se)
uses a real LuaLaTeX-generated PDF with mathematical elements in its structure
tree, rather than an associated MathML file. Compare inline and displayed
fractions, superscripts and a matrix, then download its LaTeX source and build
provenance. The separate MathML example demonstrates an associated file. These
fixtures demonstrate the tested paths; they do not certify arbitrary LaTeX PDFs.

The gallery's explicit application capabilities are documented per example.
Graphics rasterization and signature verification require an implementation or
selected certificate; their demonstrated results do not imply that arbitrary
uploaded files receive those capabilities. A signature integrity result does not
establish certificate trust, validity at signing time or permission for later
changes. See the [graphics guide](https://pdftoolkit.github.io/modules/to-html/graphics.html)
and [signature guide](https://pdftoolkit.github.io/modules/to-html/signatures.html).

Only the published reset example enables the project's bounded reset runtime
inside its isolated preview. Its script is selected from the verified example
assets and authorized by its exact content hash. This implements the allowed
reset action; it does not execute PDF ECMAScript. Other gallery outputs and all imported files use a preview with
scripts disabled.

## Inspect and reproduce the output

Each card exposes the source PDF, HTML text, PHP or LaTeX source, inspection JSON and diagnostic JSON. The
public gallery manifest records hashes and source identities. Without JavaScript,
the page still offers rendered previews and those downloads. The application and
runtime are pinned independently from the documentation and PHP packages.

For a PHP application, follow the
[executable conversion tutorial](https://pdftoolkit.github.io/tutorials/35-derive-html.html).
The [policies guide](https://pdftoolkit.github.io/modules/to-html/policies.html)
and [coverage guide](https://pdftoolkit.github.io/modules/to-html/coverage.html)
explain the interpretation choices and supported mechanisms.
