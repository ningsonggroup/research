#!/usr/bin/env python3
import json
import re
import urllib.request
import urllib.parse
import urllib.error
import datetime
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORCID = '0000-0002-5644-8555'

def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            'Accept': 'application/json',
            'User-Agent': 'NingSongGroupWebsite/3'
        }
    )
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.load(r)

def norm(s):
    return re.sub(
        r'^https?://(?:dx\.)?doi\.org/',
        '',
        s.strip(),
        flags=re.I
    ).lower()

def sync(data, config, get=fetch):
    known = {
        norm(p.get('doi', ''))
        for p in data['publications']
    }
    blocked = {
        norm(x) for x in config['excluded_dois']
    }

    works = get(
        f'https://pub.orcid.org/v3.0/{ORCID}/works'
    )

    candidates = set()

    for group in works['group']:
        for w in group.get('work-summary', []):
            ids = (w.get('external-ids') or {}).get(
                'external-id', []
            )
            for e in ids:
                if (
                    e.get('external-id-type') == 'doi'
                    and e.get('external-id-relationship') == 'self'
                ):
                    candidates.add(
                        norm(e['external-id-value'])
                    )

    cursor = '*'

    while True:
        q = urllib.parse.urlencode({
            'filter': f'orcid:{ORCID},from-pub-date:2021-01-01',
            'rows': 100,
            'cursor': cursor
        })

        msg = get(
            'https://api.crossref.org/works?' + q
        )['message']

        items = msg['items']

        for m in items:
            if any(
                a.get('ORCID', '').rstrip('/').endswith('/' + ORCID)
                for a in m.get('author', [])
            ):
                candidates.add(norm(m['DOI']))

        if len(items) < 100:
            break

        nxt = msg['next-cursor']

        if nxt == cursor:
            raise RuntimeError('Crossref pagination stalled')

        cursor = nxt

    added = []

    for doi in sorted(candidates - known - blocked):
        if not doi.startswith('10.') or '/' not in doi:
            continue

                try:
            m = get(
                'https://api.crossref.org/works/'
                + urllib.parse.quote(doi, safe='')
            )['message']
        except urllib.error.HTTPError as e:
            if e.code == 404:
                print(f'Skipping DOI not found: {doi}')
                continue
            raise

        time.sleep(0.1)

        types = {
            'journal-article': 'Journal article',
            'book-chapter': 'Book chapter',
            'proceedings-article': 'Conference paper'
        }

        if m.get('type') not in types:
            continue

        date = next(
            (
                m[k]['date-parts'][0]
                for k in (
                    'published-print',
                    'published',
                    'published-online',
                    'issued'
                )
                if m.get(k, {}).get('date-parts')
            ),
            []
        )

        if not date or date[0] < 2021:
            continue

        title = (m.get('title') or [''])[0]

        authors = ', '.join(
            ' '.join(filter(None, [
                a.get('given'),
                a.get('family')
            ])) or a.get('name', '')
            for a in m.get('author', [])
        )

        if not title or not authors:
            continue

        p = {
            'year': date[0],
            'title': title,
            'authors': authors,
            'journal': (
                m.get('container-title')
                or ['Crossref record']
            )[0],
            'doi': doi,
            'topic': 'Research output',
            'type': types[m['type']],
            'note': (
                'Automatically imported from PI-linked '
                'ORCID/Crossref records; group attribution '
                'may require review.'
            ),
            'automatic': True
        }

        added.append(p)

        online = m.get(
            'published-online', {}
        ).get('date-parts', [date])[0]

        try:
            dt = datetime.date(
                online[0],
                online[1] if len(online) > 1 else 1,
                online[2] if len(online) > 2 else 1
            )
        except ValueError:
            dt = datetime.date(date[0], 1, 1)

        if (datetime.date.today() - dt).days in range(91):
            data['news'].insert(0, {
                'date': dt.strftime('%d %b %Y').upper(),
                'year': dt.year,
                'category': 'Publication',
                'title': title,
                'summary': (
                    'Newly indexed research output in '
                    + p['journal']
                    + '. Follow the DOI for the original publication.'
                ),
                'url': 'https://doi.org/' + doi,
                'source': 'publisher',
                'automatic': True
            })

    data['publications'].extend(added)

    data['publications'] = [
        p for p in data['publications']
        if not (
            p.get('automatic')
            and norm(p.get('doi', '')) in blocked
        )
    ]

    data['news'] = [
        n for n in data['news']
        if not (
            n.get('automatic')
            and norm(n['url']) in blocked
        )
    ]

    data['publications'].sort(
        key=lambda p: p['year'],
        reverse=True
    )

    def newsdate(n):
        try:
            return datetime.datetime.strptime(
                n['date'], '%d %b %Y'
            )
        except ValueError:
            return datetime.datetime(n['year'], 1, 1)

    data['news'].sort(
        key=newsdate,
        reverse=True
    )

    return len(added)

if __name__ == '__main__':
    path = ROOT / 'content.json'
    data = json.loads(path.read_text(encoding='utf-8'))

    config = json.loads(
        (ROOT / 'sync_config.json').read_text(
            encoding='utf-8'
        )
    )

    n = sync(data, config)

    path.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        ) + '\n',
        encoding='utf-8'
    )

    print(f'Added {n} publications')
