#!/usr/bin/env python3
"""Offline repository hygiene checks. Heuristic secret detection is not a security guarantee.
Only tracked and non-ignored working files are inspected; no network, deletion or uploads.
The frozen v18 archive is hash-verified, not silently rewritten to repair old snapshot links.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import urllib.parse
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
PRIVATE_DIRS = {'uploads', 'visual-tests', 'Unselected files', 'backups', 'google_drive', '.v18', '.git'}
BINARY_SUFFIXES = {'.zip', '.7z', '.tar', '.gz', '.png', '.jpg', '.jpeg', '.webp', '.gif',
                   '.mp4', '.mov', '.mp3', '.wav', '.pdf', '.docx', '.pptx'}
SECRET_RULES = [
    ('GitHub token', re.compile(r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b')),
    ('AWS access key', re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b')),
    ('private key', re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----')),
    ('credential URL', re.compile(r"https?://[^\s/@:'\"<>]+:[^\s/@'\"<>]+@")),
]
ROOT_DOCS = {'README.md', 'CONTRIBUTING.md', 'SECURITY.md', 'SKILL.md',
             'docs/COMPLIANCE.md', 'docs/MAINTENANCE.md', 'docs/QUALITY_REVIEW.md',
             'examples/tears_of_steel/README.md', 'examples_upstream/tears_of_steel/README.md', 'uploads/README.md'}


def secrets_in(text, label):
    errors = []
    for number, line in enumerate(text.splitlines(), 1):
        for kind, pattern in SECRET_RULES:
            if pattern.search(line):
                errors.append(f'{label}:{number}: possible {kind}; value redacted')
    return errors


def svg_errors(text, label):
    if re.search(r'<!DOCTYPE|<!ENTITY', text, re.I):
        return [f'{label}: SVG document/entity declarations are not allowed']
    try:
        tree = ET.fromstring(text)
    except ET.ParseError:
        return [f'{label}: invalid SVG XML']
    errors = []
    if tree.tag.split('}')[-1] != 'svg':
        errors.append(f'{label}: expected an SVG root')
    for node in tree.iter():
        tag = node.tag.split('}')[-1].lower()
        if tag in {'script', 'foreignobject', 'iframe', 'image', 'use'}:
            errors.append(f'{label}: active or externally linked SVG element is not allowed')
        for key, value in node.attrib.items():
            key = key.split('}')[-1].lower()
            if key.startswith('on') or key in {'href', 'src'}:
                errors.append(f'{label}: SVG event handlers and linked resources are not allowed')
            if re.search(r'url\(\s*[\'"]?(?!#)[^)]', value, re.I):
                errors.append(f'{label}: external SVG URL is not allowed')
        if node.text and tag == 'style' and re.search(r'@import|url\((?!\s*#)', node.text, re.I):
            errors.append(f'{label}: SVG CSS must not load external resources')
    return errors


def anchors(text):
    prose = re.sub(r'```.*?```', '', text, flags=re.S)
    result = set(re.findall(r'<a\b[^>]*(?:id|name)="([^"]+)"', prose))
    seen = {}
    for title in re.findall(r'^#{1,6}\s+(.+)$', prose, re.M):
        slug = re.sub(r'[^\w\- ]', '', re.sub(r'[`*]', '', title).lower()).replace(' ', '-')
        count = seen.get(slug, 0); seen[slug] = count + 1
        result.add(slug if not count else f'{slug}-{count}')
    return result


def markdown_errors(root, path):
    text = path.read_text(encoding='utf-8')
    prose = re.sub(r'```.*?```', '', text, flags=re.S)
    links = re.findall(r'\]\(([^)\s]+)\)', prose) + re.findall(r'(?:src|srcset|href)="([^"]+)"', prose)
    errors = []
    for link in links:
        url = urllib.parse.urlsplit(link)
        if url.scheme in {'http', 'https', 'mailto'}: continue
        if url.scheme or link.startswith('//'):
            errors.append(f'{path.relative_to(root)}: unsupported link scheme'); continue
        dest = (path.parent / urllib.parse.unquote(url.path)).resolve() if url.path else path
        if not dest.is_relative_to(root) or not dest.exists():
            errors.append(f'{path.relative_to(root)}: missing/out-of-root relative link: {link}'); continue
        if url.fragment and dest.is_file() and dest.suffix == '.md':
            if urllib.parse.unquote(url.fragment) not in anchors(dest.read_text(encoding='utf-8')):
                errors.append(f'{path.relative_to(root)}: missing anchor: {link}')
    return errors


def repository_errors(root):
    root = root.resolve()
    tracked = subprocess.check_output(['git', '-C', str(root), 'ls-files', '-z', '--cached',
                                       '--others', '--exclude-standard']).decode().split('\0')
    paths = sorted(set(p for p in tracked if p)); errors = []
    for name in paths:
        path = root / name; parts = set(path.relative_to(root).parts)
        if path.is_symlink() or not path.resolve().is_relative_to(root):
            errors.append(f'{name}: symlink/out-of-root path is not allowed'); continue
        if not path.is_file():
            errors.append(f'{name}: indexed file is missing'); continue
        private_name = path.name in {'.netrc', '.git-credentials', 'credentials.json'} or (path.name.startswith('.env') and path.name != '.env.example')
        if (parts & PRIVATE_DIRS and name != 'uploads/README.md') or private_name or path.suffix.lower() in BINARY_SUFFIXES | {'.pem', '.key'}:
            errors.append(f'{name}: private data or binary media must not be published'); continue
        if path.stat().st_size > 2 * 1024 * 1024:
            errors.append(f'{name}: exceeds the 2 MiB text/SVG publication limit'); continue
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeError:
            errors.append(f'{name}: non-UTF-8/binary data is not allowed'); continue
        errors.extend(secrets_in(text, name))
        if path.suffix == '.svg': errors.extend(svg_errors(text, name))
    for name in sorted(ROOT_DOCS):
        path = root / name
        if not path.is_file(): errors.append(f'{name}: required live document missing')
        else: errors.extend(markdown_errors(root, path))
    manifest = root / 'docs/historical-iran-v18/VERIFICATION.json'
    data = json.loads(manifest.read_text(encoding='utf-8'))
    entries = data['published_text_and_metadata_manifest']; seen = set()
    for item in entries:
        p = root / item['path']
        if item['path'] in seen: errors.append('Archive manifest has duplicate entries')
        seen.add(item['path'])
        if not p.resolve().is_relative_to(root) or p.is_symlink() or not p.is_file():
            errors.append('Archive manifest contains an unsafe/missing path'); continue
        content = p.read_bytes()
        if len(content) != item['bytes'] or hashlib.sha256(content).hexdigest() != item['sha256']:
            errors.append(f'{item["path"]}: frozen v18 bytes/hash no longer match')
    if len(entries) != data['published_text_and_metadata_file_count']:
        errors.append('Archive manifest file count mismatch')
    narration = data['narration']; content = (root / narration['repository_path']).read_bytes()
    if len(content) != narration['bytes'] or hashlib.sha256(content).hexdigest() != narration['sha256']:
        errors.append('Full source narration changed')
    workflow = (root / '.github/workflows/ci.yml').read_text(encoding='utf-8')
    actions = re.findall(r'uses:\s*([^\s#]+)', workflow)
    if not actions or any(not re.fullmatch(r'[\w.-]+/[\w./-]+@[0-9a-f]{40}', x) for x in actions):
        errors.append('CI actions must be pinned to full commit SHAs')
    for required in ['permissions:\n  contents: read', 'persist-credentials: false', 'timeout-minutes:']:
        if required not in workflow: errors.append('CI missing read-only/credential/timeout hardening')
    if 'pull_request_target' in workflow: errors.append('Do not run untrusted PR code with pull_request_target')
    return errors, {'files_checked':len(paths), 'frozen_archive_files_verified':len(entries),
                    'source_narration_preserved':not any('narration changed' in e for e in errors)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args(argv)
    try:
        errors, stats = repository_errors(args.root)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError):
        print('ERROR repository structure could not be inspected; no contents dumped'); return 2
    for error in errors: print('ERROR', error)
    print(json.dumps({'status':'failed' if errors else 'passed', **stats, 'error_count':len(errors)}))
    return 1 if errors else 0


if __name__ == '__main__':
    sys.exit(main())
