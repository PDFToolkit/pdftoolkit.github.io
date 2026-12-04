"""Bind native font and text examples to complete independent PDF/browser evidence."""

from collections import Counter
from dataclasses import dataclass
import hashlib
from pathlib import PurePosixPath
import re
import shutil
from typing import ClassVar


@dataclass(frozen=True)
class TextEvidence:
    PROFILES: ClassVar[dict] = {'text-spacing': (3, 125, 43), 'text-formatting': (2, 451, 32)}

    receipt: dict
    report: dict
    browsers: dict
    profile: str = 'text-spacing'

    @staticmethod
    def passed_checks(report, expected_count):
        checks = report.get('checks')
        return (isinstance(checks, list) and len(checks) == expected_count
                and type(report.get('comparisons')) is int and report['comparisons'] == len(checks)
                and all(isinstance(check, dict) and check.get('passed') is True for check in checks))

    def validate(self, source_hash, pdf_hash, font_hash):
        pages, pdf_checks, browser_checks = self.PROFILES[self.profile]
        label = self.profile.capitalize()
        receipt = self.receipt
        if (receipt.get('engine') != 'native-php' or type(receipt.get('pages')) is not int
                or receipt['pages'] != pages or receipt.get('diagnostics') != []
                or receipt.get('sourceSha256') != source_hash or receipt.get('pdfSha256') != pdf_hash
                or not isinstance(font_hash, str) or not re.fullmatch(r'[0-9a-f]{64}', font_hash)
                or receipt.get('fonts') != [{'family': 'Noto Sans (explicit fallback)', 'sha256': font_hash}]):
            raise ValueError(f'{label} receipt does not bind the source, font and expected PDF pages')
        if (self.report.get('status') != 'pass' or self.report.get('receipt') != receipt
                or not self.passed_checks(self.report, pdf_checks)):
            raise ValueError(f'{label} independent validation is incomplete or failed')
        browsers = self.browsers
        if (browsers.get('status') != 'pass' or browsers.get('sourceSha256') != source_hash
                or browsers.get('fontSha256') != font_hash or not isinstance(browsers.get('browsers'), dict)
                or set(browsers['browsers']) != {'chromium', 'firefox'}):
            raise ValueError(f'{label} browser evidence does not bind both engines to the source and font')
        for observation in browsers['browsers'].values():
            if (not isinstance(observation, dict) or observation.get('passed') is not True
                    or not isinstance(observation.get('version'), str) or not observation['version']
                    or not self.passed_checks(observation, browser_checks)):
                raise ValueError(f'{label} browser checks are incomplete or failed')
            binding = observation.get('fontBinding')
            if (not isinstance(binding, dict) or type(binding.get('faces')) is not int
                    or binding != {'family': 'ExplicitWitness', 'status': 'loaded', 'faces': 1}):
                raise ValueError(f'{label} browser font must be the single loaded explicit witness')
        renders = self.report.get('renders')
        if (not isinstance(renders, list) or len(renders) != pages
                or any(not isinstance(render, dict) or render.get('file') != f'native-{number}.png'
                       or not isinstance(render.get('sha256'), str)
                       or not re.fullmatch(r'[0-9a-f]{64}', render['sha256'])
                       for number, render in enumerate(renders, 1))):
            raise ValueError(f'{label} validation must retain every native preview in page order')

    def validate_previews(self, directory, prefix):
        label = self.profile.capitalize()
        for number, render in enumerate(self.report['renders'], 1):
            image = directory / f'{prefix}{number}.png'
            if not image.is_file() or hashlib.sha256(image.read_bytes()).hexdigest() != render['sha256']:
                raise ValueError(f'{label} preview differs from the independently validated native rendering')


@dataclass(frozen=True)
class FontsEvidence:
    """The complete font witness, including declared labels and asserted browser differences."""

    PDF_CHECKS: ClassVar[int] = 4060
    BROWSER_CHECKS: ClassVar[dict] = {'chromium': 1826, 'firefox': 1817}
    DEVIATIONS: ClassVar[set] = {'relative-size-ratio', 'chromium-small-caps-scale',
        'chromium-slanted-faces-merged', 'style-family-skip', 'labelled-small-caps-face',
        'opentype-small-caps-feature', 'normal-line-height'}

    receipt: dict
    report: dict
    browsers: dict

    def validate(self, source_hash, pdf_hash, bindings_hash, bindings, font_files):
        receipt, report, browsers = self.receipt, self.report, self.browsers
        codes = sorted(['font.weight-fallback'] * 3 + ['font.default-family'] * 2 + ['font.style-fallback'])
        diagnostics = receipt.get('diagnostics')
        if (receipt.get('engine') != 'native-php' or type(receipt.get('pages')) is not int or receipt['pages'] != 3
                or receipt.get('sourceSha256') != source_hash or receipt.get('pdfSha256') != pdf_hash
                or receipt.get('bindingsSha256') != bindings_hash or receipt.get('bindings') != bindings
                or not isinstance(bindings_hash, str) or not re.fullmatch(r'[0-9a-f]{64}', bindings_hash)
                or not isinstance(font_files, dict) or len(font_files) != 5 or receipt.get('fontFiles') != font_files
                or any(not isinstance(value, str) or not re.fullmatch(r'[0-9a-f]{64}', value) for value in font_files.values())
                or not isinstance(diagnostics, list) or any(not isinstance(item, dict) for item in diagnostics)
                or sorted(item.get('code', '') for item in diagnostics) != codes):
            raise ValueError('Fonts receipt does not bind source, font labels, font files and three-page PDF')
        if (report.get('status') != 'pass' or report.get('receipt') != receipt
                or not TextEvidence.passed_checks(report, self.PDF_CHECKS)):
            raise ValueError('Fonts independent validation is incomplete or failed')
        browser_fonts = {PurePosixPath(file).stem: {'file': file, 'sha256': digest} for file, digest in font_files.items()}
        if (browsers.get('status') != 'pass' or browsers.get('sourceSha256') != source_hash
                or browsers.get('bindingsSha256') != bindings_hash or browsers.get('fontFiles') != browser_fonts
                or not isinstance(browsers.get('browsers'), dict) or set(browsers['browsers']) != set(self.BROWSER_CHECKS)
                or set(report.get('knownDeviations', {})) != self.DEVIATIONS
                or set(browsers.get('knownDeviations', {})) != self.DEVIATIONS
                or any(not isinstance(value, str) or not value for item in (report, browsers) for value in item['knownDeviations'].values())):
            raise ValueError('Fonts browser evidence does not bind both engines, files and known differences')
        expected = self.declared_faces(bindings)
        for engine, observation in browsers['browsers'].items():
            if (not isinstance(observation, dict) or observation.get('passed') is not True
                    or not isinstance(observation.get('version'), str) or not observation['version']
                    or not TextEvidence.passed_checks(observation, self.BROWSER_CHECKS[engine])):
                raise ValueError('Fonts browser checks are incomplete or failed')
            binding = observation.get('fontBinding')
            if (not isinstance(binding, dict) or type(binding.get('faces')) is not int
                    or binding.get('faces') != len(expected) or binding.get('declared') != expected):
                raise ValueError('Fonts browser faces differ from the explicit loaded catalog')
            deviations = {check['knownDeviation'] for check in observation['checks'] if 'knownDeviation' in check}
            wanted = {name for name in self.DEVIATIONS if engine == 'chromium' or not name.startswith('chromium-')}
            if deviations != wanted:
                raise ValueError('Fonts browser differences must be asserted by passing checks')
        if report.get('browsers') != {engine: observation['version'] for engine, observation in browsers['browsers'].items()}:
            raise ValueError('Fonts PDF comparisons name other browser versions')
        counts = dict(Counter(check['knownDeviation'] for check in report['checks'] if 'knownDeviation' in check))
        if set(counts) != self.DEVIATIONS or report.get('knownDeviationChecks') != counts:
            raise ValueError('Fonts PDF differences must be asserted by passing checks')
        renders = report.get('renders')
        if (not isinstance(renders, list) or len(renders) != 3
                or any(not isinstance(render, dict) or render.get('file') != f'native-{number}.png'
                       or not isinstance(render.get('sha256'), str) or not re.fullmatch(r'[0-9a-f]{64}', render['sha256'])
                       for number, render in enumerate(renders, 1))):
            raise ValueError('Fonts validation must retain every native preview in page order')

    @staticmethod
    def declared_faces(bindings):
        groups = [('witness default', bindings['default'])]
        groups += list(bindings.get('families', {}).items())
        groups += [('witness generic ' + name, group) for name, group in bindings.get('generic', {}).items()]
        return [{'family': name, 'weight': str(face['weight']), 'style': face['style'], 'status': 'loaded'}
                for name, group in groups for face in group['faces'] if not face.get('smallCaps')]

    def validate_previews(self, directory, prefix):
        for number, render in enumerate(self.report['renders'], 1):
            image = directory / f'{prefix}{number}.png'
            if not image.is_file() or hashlib.sha256(image.read_bytes()).hexdigest() != render['sha256']:
                raise ValueError('Fonts preview differs from the independently validated native rendering')


@dataclass(frozen=True)
class BrowserAssets:
    """Retain the actual captures referred to by a browser report, with their original hashes."""

    report: dict
    expected_count: int

    def files(self):
        files = {}
        for observation in self.report['browsers'].values():
            captures = [observation.get('screenshot'), *observation.get('decorations', {}).values()]
            for capture in captures:
                if (not isinstance(capture, dict) or not isinstance(capture.get('file'), str)
                        or not re.fullmatch(r'[a-z0-9-]+\.png', capture['file'])
                        or not isinstance(capture.get('sha256'), str) or not re.fullmatch(r'[0-9a-f]{64}', capture['sha256'])
                        or capture['file'] in files):
                    raise ValueError('Browser captures require unique safe names and complete hashes')
                files[capture['file']] = capture['sha256']
        if len(files) != self.expected_count:
            raise ValueError('Browser capture inventory is incomplete')
        return files

    def publish(self, source, output, relative):
        target = output / relative
        target.mkdir(parents=True, exist_ok=True)
        files = self.files()
        for name, digest in files.items():
            path = source / name
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != digest:
                raise ValueError('Browser capture differs from the validated report: ' + name)
            shutil.copyfile(path, target / name)
        return [{'path': 'examples/' + relative + '/' + name, 'sha256': digest} for name, digest in files.items()]

    def validate(self, root, relative, records):
        expected = [{'path': 'examples/' + relative + '/' + name, 'sha256': digest} for name, digest in self.files().items()]
        if records != expected:
            raise ValueError('Browser capture inventory differs from the validated report')
        for record in expected:
            path = root / record['path']
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != record['sha256']:
                raise ValueError('Browser capture differs from the validated report: ' + record['path'])
