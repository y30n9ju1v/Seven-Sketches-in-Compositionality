#!/usr/bin/env python3
"""Check the Korean edition against its source-PDF numbering inventory.

Run from any directory with Python 3. Pass --pdf PATH to scan a rendered PDF
with Poppler's pdftotext as well. No third-party Python packages are required.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import subprocess

BOOK = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pdf', type=Path)
    args = parser.parse_args()
    inventory = json.loads((BOOK / 'review/numbering.json').read_text())
    files = sorted(BOOK.glob('*.adoc'))
    all_text = '\n'.join(f.read_text() for f in files)
    errors = []
    for ch, expected in inventory['exercises'].items():
        text = next(BOOK.glob(f'0{ch}-*.adoc')).read_text()
        actual = re.findall(r'^\[\[exercise-(\d+-\d+)\]\]$', text, re.M)
        if actual != [n.replace('.', '-') for n in expected]:
            errors.append(f'Chapter {ch}: exercise numbering/order differs from source')
    solutions = (BOOK / '08-solutions.adoc').read_text()
    actual = re.findall(r'^==== 연습문제 (\d+\.\d+) 풀이$', solutions, re.M)
    expected = [n for ns in inventory['solutions'].values() for n in ns]
    if actual != expected:
        errors.append('Solution numbering/order differs from source')
    anchors = re.findall(r'^\[\[([^],]+)', all_text, re.M)
    anchors += re.findall(r'^\[#([^\]]+)\]', all_text, re.M)
    duplicates = [a for a, n in Counter(anchors).items() if n > 1]
    if duplicates:
        errors.append(f'Duplicate anchors: {duplicates}')
    for target in re.findall(r'<<([^>,]+)', all_text):
        if target not in anchors:
            errors.append(f'Unresolved reference: {target}')
    images = re.findall(r'image::([^\[]+)', all_text)
    for name in set(images):
        if not (BOOK / 'figures' / name).is_file():
            errors.append(f'Missing image: {name}')
    refs = (BOOK / '09-bibliography.adoc').read_text()
    if len(re.findall(r'^\* \[', refs, re.M)) != 93:
        errors.append('Expected 93 bibliography entries')
    for f in files:
        if re.search(r'^={2,6} .*\\(?:mathbb|mathbf|Sigma|Pi)', f.read_text(), re.M):
            errors.append(f'Raw TeX in heading: {f.name}')
    if re.search(r'``(?:exc|ex|def)\.[^`]+``', solutions):
        errors.append('Unresolved source reference key in solutions')
    if args.pdf:
        text = subprocess.check_output(['pdftotext', str(args.pdf), '-'], text=True)
        leaks = re.findall(r'\\(?:begin|end|mathbb|mathbf|colon|forall|exists)\b|latexmath:\[|image::|exc\.[A-Za-z_]+', text)
        if leaks:
            errors.append(f'Raw markup in rendered PDF: {Counter(leaks)}')
        pdf_solutions = re.findall(r'연습문제\s+(\d+\.\d+)\s+풀이', text)
        if Counter(pdf_solutions) != Counter(expected):
            errors.append('Rendered solution headings differ from source inventory')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'PASS: {sum(map(len, inventory["exercises"].values()))} exercises, '
          f'{len(actual)} solutions, {len(images)} image references, '
          '93 bibliography entries; all internal references resolve.')


if __name__ == '__main__':
    main()
