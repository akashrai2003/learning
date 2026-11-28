#!/usr/bin/env python3
"""Read-only checks for the combined roadmap. No network or course execution."""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import collections
import csv
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
errors = []
manifest = json.loads((ROOT / 'ORIGINALS_MANIFEST.json').read_text())
expected = {entry['archived_path'] for entry in manifest['files']}
for entry in manifest['files']:
    path = ROOT / entry['archived_path']
    if not path.is_file():
        errors.append(f'Missing original: {path}')
    elif 'working_prefix' in entry:
        annotation = entry['working_prefix']
        text = path.read_text(errors='replace')
        marker = annotation['marker']
        if text.count(marker) != 1:
            errors.append(f'Expected one appended section marker in {path}')
        else:
            prefix = (text.split(marker, 1)[0].rstrip() + '\n').encode()
            if (len(prefix) != annotation['bytes'] or
                    hashlib.sha256(prefix).hexdigest() != annotation['sha256']):
                errors.append(f'Pre-annotation text changed: {path}')
    elif path.stat().st_size != entry['bytes'] or hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
        errors.append(f'Archived content changed: {path}')
original_dirs = {entry['archived_path'].split('/')[1] for entry in manifest['files']}
actual = {p.relative_to(ROOT).as_posix() for name in original_dirs for p in (ROOT / 'originals' / name).rglob('*') if p.is_file()}
if actual != expected:
    errors.append(f'Original inventory mismatch: missing={expected-actual}, extra={actual-expected}')
if manifest['file_count'] != len(expected):
    errors.append('Manifest count does not match its entries')

with (ROOT / 'schedule.csv').open(newline='') as f:
    rows = list(csv.DictReader(f))
if len(rows) != 273 or [int(r['day']) for r in rows] != list(range(1,274)):
    errors.append('Schedule must contain consecutive days 1–273')
weekly = collections.defaultdict(list)
minutes = collections.Counter()
for row in rows:
    w = int(row['week']); weekly[w].append(row)
    fields = ('technical_minutes','career_minutes','review_minutes')
    amounts = [int(row[k]) for k in fields]
    if sum(amounts) != int(row['total_minutes']):
        errors.append(f'Day {row["day"]}: time allocation mismatch')
    for k, amount in zip(fields, amounts): minutes[k] += amount
    if row['kind'] == 'study':
        for k in ('topic','local_resources','external_entry','task','completion_check','career_task','career_resource'):
            if not row[k]: errors.append(f'Day {row["day"]}: missing {k}')
    elif row['kind'] != 'rest' or int(row['total_minutes']) != 0:
        errors.append(f'Day {row["day"]}: invalid rest entry')
    for target in filter(None, row['local_resources'].split(';') + [row['career_resource']]):
        if not (ROOT / target).is_file(): errors.append(f'Day {row["day"]}: missing resource {target}')
    filename, anchor = row['week_file'].split('#')
    p = ROOT / filename
    if not p.is_file() or f'id="{anchor}"' not in p.read_text():
        errors.append(f'Day {row["day"]}: missing weekly anchor')
if sorted(weekly) != list(range(1,40)): errors.append('Week numbering mismatch')
for w, group in weekly.items():
    if len(group) != 7 or sum(r['kind']=='study' for r in group) != 6 or sum(int(r['total_minutes']) for r in group) != 1020:
        errors.append(f'Week {w}: expected six sessions + rest and 1,020 minutes')
    totals = [sum(int(r[k]) for r in group) for k in ('technical_minutes','career_minutes','review_minutes')]
    if totals != ([720,240,60] if w <= 16 else [840,120,60]):
        errors.append(f'Week {w}: unexpected category totals {totals}')
if sum(minutes.values()) != 39780: errors.append('Expected 663 total hours')

with (ROOT / 'trackers/daily-progress.csv').open(newline='') as f:
    progress = list(csv.DictReader(f))
# Extra user-added repair rows are allowed; scheduled rows must remain present.
progress_ids = {r['day'] for r in progress}
if not {r['day'] for r in rows}.issubset(progress_ids): errors.append('Progress tracker lacks scheduled days')

coverage = (ROOT / 'COVERAGE.md').read_text()
for prefix, count in [('P',62),('I',48),('E',24),('C',16)]:
    for i in range(1,count+1):
        code = f'{prefix}{i:02}'
        if len(re.findall(r'^\| '+code+r' \|', coverage, re.M)) != 1:
            errors.append(f'Coverage must contain exactly one row for {code}')

# Validate the appended local OSS source walks and their jumps back to theory.
oss_root = (ROOT.parent / 'OSS').resolve()
source_link_count = 0
theory_link_count = 0
line_link = re.compile(r'\[[^\]]+:L(\d+)-L(\d+)\]\(([^)#]+)#L(\d+)-L(\d+)\)')
source_line_cache = {}
walk_specs = [
    ('PyTorch modules', [ROOT / 'originals/pytorch-systems-and-deployment-curriculum/modules'], 62, '<!-- OSS_SOURCE_WALK:v1 -->'),
    ('Inference modules', [ROOT / 'originals/inference-engineering-curriculum/modules'], 48, '<!-- OSS_SOURCE_WALK:v1 -->'),
    ('Edge weeks', [ROOT / 'originals/edge-inference-roadmap/weeks'], 24, '<!-- OSS_SOURCE_WALK:v1 -->'),
    ('Project briefs', [ROOT / 'originals/pytorch-systems-and-deployment-curriculum/projects', ROOT / 'originals/inference-engineering-curriculum/projects'], 12, '<!-- OSS_SOURCE_WALK:v1 -->'),
    ('Combined weeks', [ROOT / 'weeks'], 39, '<!-- OSS_WEEK_SOURCE_WALK:v1 -->'),
]
for label, folders, expected_count, marker in walk_specs:
    docs = [p for folder in folders for p in folder.glob('*.md') if marker in p.read_text(errors='replace')]
    if len(docs) != expected_count:
        errors.append(f'{label}: expected {expected_count} source-walk documents, found {len(docs)}')
    for p in docs:
        section = p.read_text(errors='replace').split(marker, 1)[1]
        if not line_link.search(section):
            errors.append(f'{label}: no direct OSS file/line link in {p.relative_to(ROOT)}')

for p in ROOT.rglob('*.md'):
    text = p.read_text(errors='replace')
    markers = ('<!-- OSS_SOURCE_WALK:v1 -->', '<!-- OSS_WEEK_SOURCE_WALK:v1 -->')
    for marker in markers:
        if marker not in text:
            continue
        section = text.split(marker, 1)[1]
        for match in line_link.finditer(section):
            start, end = int(match.group(1)), int(match.group(2))
            target = match.group(3)
            dest = (p.parent / target).resolve()
            source_link_count += 1
            if not dest.is_file() or not dest.is_relative_to(oss_root):
                errors.append(f'Broken local OSS source link in {p.relative_to(ROOT)}: {target}')
                continue
            if dest not in source_line_cache:
                source_line_cache[dest] = len(dest.read_text(errors='replace').splitlines())
            if (start != int(match.group(4)) or end != int(match.group(5)) or
                    start < 1 or end < start or end > source_line_cache[dest]):
                errors.append(f'Invalid OSS source line range in {p.relative_to(ROOT)}: {target}')
    if '<!-- OSS_WEEK_SOURCE_WALK:v1 -->' in text:
        section = text.split('<!-- OSS_WEEK_SOURCE_WALK:v1 -->', 1)[1]
        targets = re.findall(r'\]\(<(\.\./originals/[^)#]+\.md)#local-source-walk>\)', section)
        if p.parent == ROOT / 'weeks' and not targets:
            errors.append(f'Weekly plan has no theory/source-walk links: {p.relative_to(ROOT)}')
        for target in targets:
            theory_link_count += 1
            dest = (p.parent / target).resolve()
            if not dest.is_file() or '<!-- OSS_SOURCE_WALK:v1 -->' not in dest.read_text(errors='replace'):
                errors.append(f'Broken weekly theory/source-walk link in {p.relative_to(ROOT)}: {target}')

# Validate new Markdown references. Archived-source links are covered above.
link_count = 0
new_markdown = [p for p in ROOT.rglob('*.md') if 'originals' not in p.relative_to(ROOT).parts]
new_markdown.append(ROOT / 'originals/README.md')
for p in new_markdown:
    for target in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)',p.read_text()):
        if urlsplit(target).scheme or target.startswith('//'): continue
        target = unquote(target)
        filename, _, anchor = target.partition('#')
        dest = (p.parent / filename).resolve() if filename else p
        link_count += 1
        if not dest.exists(): errors.append(f'Broken local link in {p.relative_to(ROOT)}: {target}')
        elif anchor and dest.suffix == '.md' and 'originals' not in dest.relative_to(ROOT).parts:
            txt = dest.read_text()
            if f'id="{anchor}"' not in txt:
                # New docs link only explicit day anchors; heading support is useful for later edits.
                headings = re.findall(r'^#{1,6}\s+(.+)$', txt, re.M)
                slugs = [re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in headings]
                if anchor not in slugs: errors.append(f'Broken anchor in {p.relative_to(ROOT)}: {target}')

if errors:
    print('\n'.join(errors))
    raise SystemExit(1)
print(f'PASS: {len(expected)} archived files and paths are present; untouched snapshots and annotated text prefixes match the manifest.')
print(f'PASS: 39 weeks; 234 study sessions + 39 rest days; 663 hours.')
print(f'PASS: time split = {minutes["technical_minutes"]/60:g} technical + {minutes["career_minutes"]/60:g} career + {minutes["review_minutes"]/60:g} review hours.')
print('PASS: all 150 original teaching units accounted for; active tracker contains all scheduled days.')
print(f'PASS: {link_count} local Markdown link occurrences and all CSV resource/anchor paths resolve.')
print(f'PASS: {source_link_count} local OSS file/line links and {theory_link_count} weekly theory/source-walk links resolve.')
print('Not checked: external URL availability, original-document links, software execution, hardware compatibility or learning outcomes.')
