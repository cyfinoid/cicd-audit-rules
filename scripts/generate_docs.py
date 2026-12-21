#!/usr/bin/env python3
"""Generate the documentation site from the rule files.

The rule files are the single source of truth: this script walks
rules/{github,gitlab,jenkins}/*.yaml and emits one reference page per check
plus per-system indexes under docs/reference/. Run before `mkdocs build`
(the Pages workflow does this automatically).
"""
from __future__ import annotations

import glob
import os
import re

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SYSTEMS = [
    ('github', 'GitHub Actions', 'rules/github/*.yaml', 'cicd-audit-rules.<family>.<check>'),
    ('gitlab', 'GitLab CI', 'rules/gitlab/*.yaml', 'cicd-audit-rules.gitlab-ci.<check>'),
    ('jenkins', 'Jenkins', 'rules/jenkins/*.yaml', 'cicd-audit-rules.jenkins.<check>'),
]
SEV_ORDER = {'ERROR': 0, 'WARNING': 1, 'INFO': 2}


def load_rules(pattern):
    rules = []
    for path in sorted(glob.glob(os.path.join(ROOT, pattern))):
        doc = yaml.safe_load(open(path, encoding='utf-8'))
        for rule in (doc or {}).get('rules', []):
            rules.append({
                'path': os.path.relpath(path, ROOT),
                'test': os.path.relpath(path.replace('/rules/', '/tests/').replace('.yaml', '.test.yaml'), ROOT),
                'id': rule['id'],
                'stem': rule['id'].split('.')[-1],
                'severity': rule.get('severity', 'INFO'),
                'message': ' '.join(rule.get('message', '').split()),
                'meta': rule.get('metadata', {}) or {},
            })
    return rules


def rule_page(system_label, r):
    lines = [
        f'# {r["stem"]}',
        '',
        f'**Rule id:** `{r["id"]}` · **Severity:** {r["severity"].lower()}',
        '',
        r['message'],
        '',
    ]
    meta = r['meta']
    rows = []
    if meta.get('confidence'):
        rows.append(('Confidence', meta['confidence']))
    tech = meta.get('technology') or []
    if tech:
        rows.append(('Technology', ', '.join(tech)))
    if meta.get('category'):
        rows.append(('Category', meta['category']))
    if rows:
        lines += ['| Field | Value |', '| --- | --- |']
        lines += [f'| {k} | {v} |' for k, v in rows]
    refs = meta.get('references') or []
    if refs:
        lines += ['', '## References', '']
        lines += [f'- [{u}]({u})' for u in refs]
    repo = 'https://github.com/cyfinoid/cicd-audit-rules/blob/main'
    lines += [
        '',
        '## Source',
        '',
        f'- [Rule file]({repo}/{r["path"]})',
        f'- [Test fixtures]({repo}/{r["test"]})',
        '',
    ]
    return '\n'.join(lines)


def index_page(system_label, system_dir, rules):
    lines = [
        f'# {system_label} rules ({len(rules)})',
        '',
        'Severity: **ERROR** findings fail the audit by default; WARNING/INFO are review signals.',
        '',
        '| Check | Severity | What it detects |',
        '| --- | --- | --- |',
    ]
    for r in sorted(rules, key=lambda x: (SEV_ORDER.get(x['severity'], 3), x['stem'])):
        summary = r['message']
        cut = summary.find('. ')
        short = summary[:cut + 1] if cut != -1 and cut < 200 else summary[:197] + '...'
        lines.append(f'| [`{r["stem"]}`]({r["stem"]}.md) | {r["severity"].lower()} | {short} |')
    lines += ['', '_Generated from the rule files - do not edit by hand._']
    return '\n'.join(lines)


def main():
    for system, label, pattern, _ in SYSTEMS:
        rules = load_rules(pattern)
        outdir = os.path.join(ROOT, 'docs', 'reference', system)
        os.makedirs(outdir, exist_ok=True)
        with open(os.path.join(outdir, 'index.md'), 'w') as f:
            f.write(index_page(label, system, rules) + '\n')
        for r in rules:
            with open(os.path.join(outdir, r['stem'] + '.md'), 'w') as f:
                f.write(rule_page(label, r) + '\n')
        print(f'{system}: {len(rules)} check pages')
    print('docs generated under docs/reference/')


if __name__ == '__main__':
    main()
