#!/usr/bin/env python3

import json
import re
import os
import html
import time
import datetime
import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent

ORCID = "0000-0002-5644-8555"
SCHOLAR_ID = "si1k2VgAAAAJ"
START_YEAR = 2021

SCHOLAR_URL = (
    "https://scholar.google.com/citations?user="
    + SCHOLAR_ID
)

OPENALEX_KEY = os.getenv("OPENALEX_API_KEY", "")


def fetch(url):
    for attempt in range(3):
        try:
            req = urllib.request.Request(
                url,
                headers={
                    "Accept": "application/json",
                    "User-Agent": "NingSongResearchGroup/4.0"
                }
            )
            with urllib.request.urlopen(req, timeout=45) as r:
                return json.load(r)

        except urllib.error.HTTPError as e:
            if e.code == 404:
                print("Not found:", url)
                return None

            if e.code not in (429, 500, 502, 503, 504):
                raise

            if attempt == 2:
                raise

            time.sleep(5 * (attempt + 1))

        except (urllib.error.URLError, TimeoutError):
            if attempt == 2:
                raise
            time.sleep(5 * (attempt + 1))


def normalize_doi(value):
    value = str(value or "").strip().lower()
    return re.sub(
        r"^(https?://(?:dx\.)?doi\.org/|doi:\s*)",
        "",
        value
    )


def normalize_title(value):
    value = html.unescape(str(value or "")).casefold()
    return re.sub(r"[\W_]+", "", value)


def clean_title(value):
    value = re.sub(r"<[^>]+>", "", str(value or ""))
    return html.unescape(value).strip()


def collect_orcid():
    result = fetch(
        f"https://pub.orcid.org/v3.0/{ORCID}/works"
    )

    dois = set()

    for group in (result or {}).get("group", []):
        for work in group.get("work-summary", []):
            ids = work.get("external-ids") or {}

            for item in ids.get("external-id", []):
                if (
                    item.get("external-id-type") == "doi"
                    and item.get("external-id-relationship") == "self"
                ):
                    doi = normalize_doi(
                        item.get("external-id-value")
                    )
                    if doi:
                        dois.add(doi)

    print("ORCID DOI records:", len(dois))
    return dois


def collect_crossref():
    records = {}
    cursor = "*"

    while True:
        params = urllib.parse.urlencode({
            "filter": (
                f"orcid:{ORCID},"
                f"from-pub-date:{START_YEAR}-01-01"
            ),
            "rows": 100,
            "cursor": cursor
        })

        result = fetch(
            "https://api.crossref.org/works?" + params
        )

        if result is None:
            break

        msg = result["message"]
        items = msg.get("items", [])

        for item in items:
            doi = normalize_doi(item.get("DOI"))
            if doi:
                records[doi] = item

        if len(items) < 100:
            break

        next_cursor = msg.get("next-cursor")

        if not next_cursor or next_cursor == cursor:
            break

        cursor = next_cursor
        time.sleep(0.3)

    print("Crossref records:", len(records))
    return records


def collect_openalex():
    dois = set()
    cursor = "*"

    while True:
        params = {
            "filter": (
                f"authorships.author.orcid:{ORCID},"
                f"from_publication_date:{START_YEAR}-01-01"
            ),
            "per_page": 100,
            "cursor": cursor,
            "select": "doi,publication_year"
        }

        if OPENALEX_KEY:
            params["api_key"] = OPENALEX_KEY

        result = fetch(
            "https://api.openalex.org/works?"
            + urllib.parse.urlencode(params)
        )

        if result is None:
            break

        items = result.get("results", [])

        for item in items:
            doi = normalize_doi(item.get("doi"))
            if doi:
                dois.add(doi)

        next_cursor = result.get(
            "meta", {}
        ).get("next_cursor")

        if not items or not next_cursor:
            break

        if next_cursor == cursor:
            break

        cursor = next_cursor
        time.sleep(0.3)

    print("OpenAlex DOI records:", len(dois))
    return dois


def get_crossref_record(doi):
    result = fetch(
        "https://api.crossref.org/works/"
        + urllib.parse.quote(doi, safe="/")
    )

    if result is None:
        return None

    return result.get("message")


def publication_date(record):
    for field in (
        "published-print",
        "published",
        "published-online",
        "issued"
    ):
        parts = record.get(field, {}).get(
            "date-parts", []
        )

        if parts and parts[0]:
            return parts[0]

    return []


def convert_record(record, doi):
    types = {
        "journal-article": "Journal article",
        "book-chapter": "Book chapter",
        "proceedings-article": "Conference paper"
    }

    kind = record.get("type")

    if kind not in types:
        return None

    date = publication_date(record)

    if not date or date[0] < START_YEAR:
        return None

    title = clean_title(
        (record.get("title") or [""])[0]
    )

    authors = ", ".join(
        " ".join(filter(None, [
            a.get("given"),
            a.get("family")
        ])) or a.get("name", "")
        for a in record.get("author", [])
    )

    journal = clean_title(
        (record.get("container-title") or [""])[0]
    )

    if not title or not authors or not journal:
        return None

    return {
        "year": date[0],
        "title": title,
        "authors": authors,
        "journal": journal,
        "doi": doi,
        "topic": "Research output",
        "type": types[kind],
        "note": (
            "Automatically indexed from PI-linked "
            "publication databases; group attribution "
            "may require review."
        ),
        "automatic": True
    }


def add_news(data, paper, record):
    date = record.get(
        "published-online", {}
    ).get("date-parts", [])

    if not date:
        date = [publication_date(record)]

    parts = date[0]

    if len(parts) < 3:
        return

    try:
        published = datetime.date(
            parts[0], parts[1], parts[2]
        )
    except (ValueError, TypeError):
        return

    age = (datetime.date.today() - published).days

    if not 0 <= age <= 90:
        return

    url = "https://doi.org/" + paper["doi"]

    existing = {
        normalize_doi(n.get("url"))
        for n in data["news"]
    }

    if paper["doi"] in existing:
        return

    data["news"].insert(0, {
        "date": published.strftime("%d %b %Y").upper(),
        "year": published.year,
        "category": "Publication",
        "title": paper["title"],
        "summary": (
            "Newly indexed research output in "
            + paper["journal"]
            + ". Follow the DOI for the original publication."
        ),
        "url": url,
        "source": "publisher",
        "automatic": True
    })


def news_date(item):
    try:
        return datetime.datetime.strptime(
            item.get("date", ""),
            "%d %b %Y"
        )
    except (ValueError, TypeError):
        return datetime.datetime(
            int(item.get("year") or START_YEAR), 1, 1
        )


def sync():
    path = ROOT / "content.json"

    data = json.loads(
        path.read_text(encoding="utf-8")
    )

    config_path = ROOT / "sync_config.json"

    config = {}

    if config_path.exists():
        config = json.loads(
            config_path.read_text(encoding="utf-8")
        )

    blocked = {
        normalize_doi(x)
        for x in config.get("excluded_dois", [])
    }

    data.setdefault("publications", [])
    data.setdefault("news", [])

    known = {
        normalize_doi(p.get("doi"))
        for p in data["publications"]
    }

    titles = {
        normalize_title(p.get("title"))
        for p in data["publications"]
    }

    candidates = set()
    crossref_records = {}
    successful_sources = 0

    try:
        candidates.update(collect_orcid())
        successful_sources += 1
    except Exception as e:
        print("ORCID unavailable:", e)

    try:
        crossref_records = collect_crossref()
        candidates.update(crossref_records)
        successful_sources += 1
    except Exception as e:
        print("Crossref search unavailable:", e)

    try:
        candidates.update(collect_openalex())
        successful_sources += 1
    except Exception as e:
        print("OpenAlex unavailable:", e)

    if successful_sources == 0:
        raise RuntimeError(
            "All publication sources unavailable."
        )

    added = 0
    skipped = 0

    for doi in sorted(candidates - known - blocked):
        if not doi.startswith("10.") or "/" not in doi:
            continue

        try:
            record = crossref_records.get(doi)

            if record is None:
                record = get_crossref_record(doi)
                time.sleep(0.3)

            if record is None:
                skipped += 1
                continue

            paper = convert_record(record, doi)

            if paper is None:
                skipped += 1
                continue

            title_key = normalize_title(paper["title"])

            if title_key in titles:
                continue

            data["publications"].append(paper)

            known.add(doi)
            titles.add(title_key)
            added += 1

            print("Added:", paper["title"])

            add_news(data, paper, record)

        except Exception as e:
            print("Skipped DOI:", doi, str(e))
            skipped += 1

    data["publications"] = [
        p for p in data["publications"]
        if not (
            p.get("automatic")
            and normalize_doi(p.get("doi")) in blocked
        )
    ]

    data["news"] = [
        n for n in data["news"]
        if not (
            n.get("automatic")
            and normalize_doi(n.get("url")) in blocked
        )
    ]

    data["publications"].sort(
        key=lambda p: int(p.get("year") or 0),
        reverse=True
    )

    data["news"].sort(
        key=news_date,
        reverse=True
    )

    temporary = path.with_suffix(".json.tmp")

    temporary.write_text(
        json.dumps(
            data,
            ensure_ascii=False,
            indent=2
        ) + "\n",
        encoding="utf-8"
    )

    temporary.replace(path)

    print("================================")
    print("Google Scholar:", SCHOLAR_URL)
    print("Successful sources:", successful_sources)
    print("Candidate DOIs:", len(candidates))
    print("Added publications:", added)
    print("Skipped records:", skipped)
    print("Total publications:", len(data["publications"]))
    print("================================")


if __name__ == "__main__":
    sync()
