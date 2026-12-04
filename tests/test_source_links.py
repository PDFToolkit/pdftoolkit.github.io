"""Resolve URL-encoded source filenames against actual package files and pins."""
from pathlib import Path
import sys
import tempfile
import unittest
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
from build_site import CORE_PACKAGE, MODULES, Site


class SourceLinksTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.core = self.root / 'core'
        self.core.mkdir()
        self.site = Site.__new__(Site)
        self.site.language = 'en'
        self.site.base = '/'
        self.site.markdown_routes = {}
        self.site.by_package_source = {}
        self.site.example_sources = {}
        self.site.reference_sources = {}
        self.site.metadata = {'source_path': 'resources/reference-documents/PDF32000_2008.pdf'}
        self.site.adobe_metadata = {'path': 'resources/reference-documents/adobe_supplement_iso32000.pdf'}
        self.site.routes = {}
        self.site.anchor_maps = {}
        self.site.package_roots = {CORE_PACKAGE: self.core}
        self.site.packages = {CORE_PACKAGE: {
            'repository': 'https://github.com/PDFToolkit/pdf', 'revision': 'a' * 40,
        }}

    def source_file(self, relative):
        path = self.core / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b'%PDF-2.0\n% source-link unit fixture\n')

    def upstream_url(self, relative):
        return 'https://github.com/PDFToolkit/pdf/blob/v0.7.1/' + quote(relative, safe='/')

    def pinned_url(self, relative):
        return 'https://github.com/PDFToolkit/pdf/blob/' + 'a' * 40 + '/' + quote(relative, safe='/')

    def test_supplied_iso_filename_with_encoded_parentheses_resolves_in_both_languages(self):
        relative = 'resources/reference-documents/ISO_32000-2_sponsored_EC3(1).pdf'
        self.source_file(relative)
        for language in ['en', 'fr']:
            with self.subTest(language=language):
                self.site.language = language
                self.assertEqual(self.pinned_url(relative) + '?raw=1#page=458', self.site.rewrite_link('docs/en/pdf-2-0-bundle.md', self.upstream_url(relative) + '?raw=1#page=458'))

    def test_spaces_unicode_and_url_delimiters_keep_the_original_filename(self):
        relative = 'resources/guide é (review) #1.pdf'
        self.source_file(relative)
        self.assertEqual(self.pinned_url(relative), self.site.rewrite_link('README.md', self.upstream_url(relative)))

    def test_relocated_reference_documents_preserve_public_downloads_in_both_languages(self):
        downloads = {
            'PDF32000_2008.pdf': 'downloads/iso-32000-1.pdf',
            'adobe_supplement_iso32000.pdf': 'downloads/adobe-supplement-iso32000.pdf',
        }
        for filename in ['pdf_17_errata.pdf', 'pdf_reference.pdf', 'pdf_reference1-7_addendum_redaction.pdf', 'pdf_reference_1-7.pdf']:
            path = 'resources/reference-documents/' + filename
            self.site.reference_sources[filename] = {'path': path}
            downloads[filename] = 'downloads/adobe-references/' + filename
        for language in ['en', 'fr']:
            self.site.language = language
            for filename, download in downloads.items():
                with self.subTest(language=language, filename=filename):
                    relative = 'resources/reference-documents/' + filename
                    self.assertEqual('/' + download + '?raw=1#page=4', self.site.rewrite_link('README.md', self.upstream_url(relative) + '?raw=1#page=4'))

    def test_unrelated_source_with_matching_reference_filename_is_not_a_download(self):
        relative = 'examples/fixtures/PDF32000_2008.pdf'
        self.source_file(relative)
        self.assertEqual(self.pinned_url(relative), self.site.rewrite_link('README.md', self.upstream_url(relative)))

    def test_correction_evidence_resolves_relocated_files_in_iso_and_adobe_panels(self):
        self.site.iso2_spec_by_name = {}
        self.site.adobe_spec_by_name = {}
        self.site.spec_by_name = {}
        self.site.tables = {'1': {'title': 'Unit source table', 'pdf_pages': [2], 'section': '1'}}
        self.site.adobe_tables = {}
        self.site.spec_entries = lambda table: []
        self.site.adobe_spec_entries = lambda table: []
        component = {'name': 'UnitSourceTable', 'source': 'src/UnitSourceTable.php', 'constants': [{'name': 'TABLE', 'value': "'1'"}]}
        for language in ['en', 'fr']:
            self.site.language = language
            for path, download in [
                (self.site.metadata['source_path'], '/downloads/iso-32000-1.pdf'),
                (self.site.adobe_metadata['path'], '/downloads/adobe-supplement-iso32000.pdf'),
                ('https://example.invalid/official-errata', 'https://example.invalid/official-errata'),
            ]:
                with self.subTest(language=language, path=path):
                    correction = {'table': '1', 'entry': 'Value', 'rationale': 'Unit correction evidence', 'evidence_url': path + '#page=4', 'evidence_locator': 'Page 4'}
                    self.site.corrections = [correction]
                    iso_panel = self.site.spec_panel(component)
                    self.site.adobe_corrections = [correction]
                    self.site.adobe_tables = self.site.tables
                    adobe_panel = self.site.adobe_spec_panel('1', None)
                    self.site.adobe_tables = {}
                    self.assertIn('href="' + download + '#page=4"', iso_panel)
                    self.assertIn('href="' + download + '#page=4"', adobe_panel)

    def test_percent_escapes_in_the_actual_filename_are_decoded_once(self):
        relative = 'resources/ISO%28original%29.pdf'
        self.source_file(relative)
        self.assertEqual(self.pinned_url(relative), self.site.rewrite_link('README.md', self.upstream_url(relative)))

    def test_relative_source_filename_is_decoded_before_filesystem_lookup(self):
        relative = 'resources/ISO(1).pdf'
        self.source_file(relative)
        self.assertEqual(self.pinned_url(relative) + '#page=2', self.site.rewrite_link('docs/guide.md', '../resources/ISO%281%29.pdf#page=2', owner=CORE_PACKAGE))

    def test_encoded_repository_escape_does_not_link_a_real_file_outside_the_package(self):
        (self.root / 'outside.pdf').write_bytes(b'outside the source package')
        for path in ['%2e%2e/outside.pdf', '..%5Coutside.pdf', '%2FC%3A/outside.pdf']:
            with self.subTest(path=path), self.assertRaisesRegex(ValueError, 'escapes its source package'):
                self.site.rewrite_link('README.md', 'https://github.com/PDFToolkit/pdf/blob/v0.7.1/' + path)

    def test_encoded_relative_escape_is_rejected_after_decoding(self):
        (self.root / 'outside.pdf').write_bytes(b'outside the source package')
        with self.assertRaisesRegex(ValueError, 'escapes its source package'):
            self.site.rewrite_link('docs/guide.md', '%2e%2e/%2e%2e/outside.pdf', owner=CORE_PACKAGE)

    def test_source_link_with_an_unknown_file_still_fails_the_build(self):
        with self.assertRaisesRegex(ValueError, 'Unresolved package source link'):
            self.site.rewrite_link('README.md', self.upstream_url('resources/missing(1).pdf'))

    def register_html_guides(self):
        owner = 'pdftoolkit/pdf-to-html'
        slug, _, guides = MODULES[owner]
        for source, route, _ in guides:
            self.site.markdown_routes[(owner, source)] = f'modules/{slug}/{route}.html'
        return owner, guides

    def test_new_and_historic_html_guides_resolve_to_the_central_site(self):
        _, guides = self.register_html_guides()
        self.assertEqual({'architecture', 'coverage', 'authentication', 'requirements', 'policies', 'graphics', 'image-codecs', 'signatures', 'security', 'reference'}, {route for _, route, _ in guides})
        for language in ('en', 'fr'):
            self.site.language = language
            for base in ('/', '/pdf/'):
                self.site.base = base
                for source, route, _ in guides:
                    with self.subTest(language=language, base=base, source=source):
                        localized = source.replace('docs/', 'docs/fr/', 1) if language == 'fr' else source
                        upstream = 'https://github.com/PDFToolkit/pdf-to-html/blob/v0.2.0/' + localized
                        expected = base + ('fr/' if language == 'fr' else '') + f'modules/to-html/{route}.html?view=compact'
                        self.assertEqual(expected, self.site.rewrite_link('docs/tutorials/35-derive-html.md', upstream + '?view=compact'))

    def test_html_guide_translation_switch_uses_the_target_language_and_heading(self):
        owner, _ = self.register_html_guides()
        route = 'modules/to-html/requirements.html'
        self.site.anchor_maps[route] = {'en': {'requirements': 'exigences'}, 'fr': {'exigences': 'requirements'}}
        for language, source, target, fragment, expected in [
            ('en', 'docs/requirements.md', 'docs/fr/requirements.md', 'exigences', '/fr/' + route + '#exigences'),
            ('fr', 'docs/fr/requirements.md', 'docs/requirements.md', 'requirements', '/' + route + '#requirements'),
        ]:
            with self.subTest(language=language):
                self.site.language = language
                upstream = 'https://github.com/PDFToolkit/pdf-to-html/blob/v0.2.0/' + target + '#' + fragment
                self.assertEqual(expected, self.site.rewrite_link(source, upstream, owner=owner))

    def test_published_codec_readme_directory_urls_resolve_to_reader_with_locale_query_and_fragment(self):
        for language in ('en', 'fr'):
            self.site.language = language
            for prefix in ('/', '/pdf/'):
                for suffix in ('/', '/index.html'):
                    href = 'https://pdftoolkit.github.io' + prefix + ('fr/' if language == 'fr' else '') + 'modules/reader/image-codecs' + suffix + '?mode=php#installation'
                    with self.subTest(language=language, prefix=prefix, suffix=suffix):
                        self.assertEqual('/' + ('fr/' if language == 'fr' else '') + 'modules/reader/image-codecs.html?mode=php#installation', self.site.rewrite_link('README.md', href, 'pdftoolkit/pdf-codecs'))
        self.site.language = 'en'
        self.assertEqual('/modules/reader/unknown/', self.site.rewrite_link('README.md', 'https://pdftoolkit.github.io/modules/reader/unknown/'))

    def test_unicode_published_heading_links_resolve_only_to_real_localized_headings(self):
        owner, _ = self.register_html_guides()
        route = 'modules/to-html/graphics.html'
        french = 'echantillons-dimage-natifs-et-cadrage-fax'
        english = 'native-image-samples-and-fax-framing'
        self.site.anchor_maps[route] = {'en': {english: french}, 'fr': {french: english}}
        for language, expected in (('fr', french), ('en', english)):
            self.site.language = language
            for fragment in ('échantillons-dimage-natifs-et-cadrage-fax', '%C3%A9chantillons-dimage-natifs-et-cadrage-fax', french, english):
                with self.subTest(language=language, fragment=fragment):
                    self.assertEqual('/' + ('fr/' if language == 'fr' else '') + route + '#' + expected, self.site.rewrite_link('docs/coverage.md', 'graphics.md#' + fragment, owner))
            self.assertEqual('unknown-%C3%A9', self.site.fragment_for(route, 'unknown-%C3%A9'))

    def test_fragment_only_links_use_the_same_real_heading_map_in_both_languages(self):
        owner, _ = self.register_html_guides()
        route = 'modules/to-html/graphics.html'
        french = 'echantillons-dimage-natifs-et-cadrage-fax'
        english = 'native-image-samples-and-fax-framing'
        self.site.anchor_maps[route] = {'en': {english: french}, 'fr': {french: english}}
        for language, source, expected in [('fr', 'docs/fr/graphics.md', french), ('en', 'docs/graphics.md', english)]:
            self.site.language = language
            for fragment in ('échantillons-dimage-natifs-et-cadrage-fax', '%C3%A9chantillons-dimage-natifs-et-cadrage-fax', french, english):
                for query in ('', '?mode=compact'):
                    with self.subTest(language=language, fragment=fragment, query=query):
                        self.assertEqual(query + '#' + expected, self.site.rewrite_link(source, query + '#' + fragment, owner))
            for href in ('#custom-é', '#custom-%C3%A9', '?mode=compact#custom-é', '#', '', '?mode=compact',
                         'https://example.test/#échantillons-dimage-natifs-et-cadrage-fax'):
                self.assertEqual(href, self.site.rewrite_link(source, href, owner))
        self.assertEqual('#échantillons-dimage-natifs-et-cadrage-fax',
                         self.site.rewrite_link('unregistered.md', '#échantillons-dimage-natifs-et-cadrage-fax', owner))

    def test_html_font_matching_local_link_resolves_with_published_french_heading_text(self):
        from check_site import Document
        from guide_headings import translated_anchors
        owner = 'pdftoolkit/html-to-pdf'
        route = 'modules/from-html/usage.html'
        module = self.root / 'from-html'
        (module / 'docs/fr').mkdir(parents=True)
        # The heading and local-link bytes reproduce the published 0.5/0.6 usage guide.
        original = 'appariement-des-polices-et-repli-par-caractère'
        french = 'appariement-des-polices-et-repli-par-caractere'
        english = 'font-matching-and-per-character-fallback'
        (module / 'docs/fr/usage.md').write_text('# Utilisation\n\n## Polices\n\n'
            + 'Selon l’[appariement des polices](#' + original + ').\n\n'
            + '### Appariement des polices et repli par caractère\n\nTexte.\n')
        (module / 'docs/usage.md').write_text('# Usage\n\n## Fonts\n\n'
            + 'See [font matching](#' + english + ').\n\n'
            + '### Font matching and per-character fallback\n\nText.\n')
        self.site.package_roots[owner] = module
        self.site.markdown_routes[(owner, 'docs/usage.md')] = route
        self.site.anchor_maps = translated_anchors([(owner, 'docs/usage.md', route, 'Usage', 'HTML')], {owner: module})
        for language, source, anchor in [('fr', 'docs/fr/usage.md', french), ('en', 'docs/usage.md', english)]:
            self.site.language = language
            rendered, _ = self.site.render_markdown(owner, source)
            document = Document(rendered)
            self.assertIn('#' + anchor, document.links)
            self.assertNotIn('#' + original, document.links)
            self.assertIn(anchor, document.ids)
            self.assertFalse(document.duplicates)
            self.assertEqual(french, self.site.fragment_for(route, english, 'fr'))
            self.assertEqual(english, self.site.fragment_for(route, original, 'en'))
            if language == 'en':
                self.assertIn(french, document.ids, 'the existing French alias remains available on the English route')

    def test_explicit_external_packagist_links_keep_their_exact_destination(self):
        for language in ('en', 'fr'):
            self.site.language = language
            for package in (CORE_PACKAGE, *MODULES):
                href = 'https://packagist.org/packages/' + package + '?view=versions#package'
                self.assertEqual(href, self.site.rewrite_link('docs/packages.md', href))

    def test_published_aliases_have_exact_language_destination_and_fallback(self):
        from check_site import Document
        from localization import PUBLISHED_ROUTE_ALIASES
        routes = {destination.removeprefix('fr/') for destination in PUBLISHED_ROUTE_ALIASES.values()}
        self.site.translations = {route: {'en': route, 'fr': 'fr/' + route} for route in routes}
        self.site.output, self.site.written = self.root / 'output', []
        self.site.script_revision = 'unit-script'
        self.site.build_aliases()
        self.assertEqual(PUBLISHED_ROUTE_ALIASES, self.site.aliases)
        for alias, destination in PUBLISHED_ROUTE_ALIASES.items():
            document = Document((self.site.output / alias).read_text())
            self.assertEqual(['fr' if alias.startswith('fr/') else 'en'], document.languages)
            self.assertEqual(['https://pdftoolkit.github.io/' + destination], document.canonicals)
            self.assertEqual(['/' + destination], document.redirect_targets)
            self.assertIn('/' + destination, document.links)
            self.assertIn('destination', document.ids)


    def test_retired_html_fax_helpers_resolve_to_the_shared_reader_api_with_fragments(self):
        from localization import PUBLISHED_ROUTE_ALIASES
        replacements = {
            'inlinefaxbits-e851e2b38507': ('ccittfaxbits-fd6914c4cf01', ['method-read', 'method-peek', 'method-align', 'method-hasEol', 'method-eol']),
            'inlinefaxcodes-4ea2ae5e4bf3': ('ccittfaxcodes-60f7339c16a6', ['construction', 'proprietes']),
        }
        for prefix in ('', 'fr/'):
            self.site.language = 'fr' if prefix else 'en'
            for previous, (current, anchors) in replacements.items():
                old_route = prefix + 'reference/components/' + previous + '.html'
                new_route = prefix + 'reference/components/' + current + '.html'
                self.assertEqual(new_route, PUBLISHED_ROUTE_ALIASES[old_route])
                for anchor in anchors:
                    self.assertEqual('/' + new_route + '?from=old#' + anchor,
                                     self.site.rewrite_link('README.md', 'https://pdftoolkit.github.io/' + old_route + '?from=old#' + anchor))


if __name__ == '__main__':
    unittest.main()
