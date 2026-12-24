import json
import re
import urllib.request
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORCID = "0000-0002-5644-8555"
START_YEAR = 2021


def normalize(value):
    return re.sub(
        r"[^a-z0-9]", "", str(value).lower()
    )


def doi_key(value):
    return str(value or "").lower().replace(
        "https://doi.org/", ""
    ).strip()


def fetch(url):
    req = urllib.request.Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "NingSongResearchGroup/5"
        }
    )
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def main():
    data = json.loads(
        (ROOT / "content.json").read_text(
            encoding="utf-8"
        )
    )

    config = json.loads(
        (ROOT / "sync_config.json").read_text(
            encoding="utf-8"
        )
    )

    known = {
        doi_key(p.get("doi"))
        for p in data["publications"]
    }

    titles = {
        normalize(p.get("title"))
        for p in data["publications"]
    }

    excluded = {
        doi_key(d)
        for d in config.get("excluded_dois", [])
    }

    cursor = "*"
    candidates = {}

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
        )["message"]

        items = result.get("items", [])

        for item in items:
            doi = doi_key(item.get("DOI"))
            title = (item.get("title") or [""])[0]

            if not doi or not title:
                continue

            if doi in known or doi in excluded:
                continue

            if normalize(title) in titles:
                continue

            authors = item.get("author", [])

            author_names = ", ".join(
                (
                    str(a.get("given", "")) + " "
                    + str(a.get("family", ""))
                ).strip()
                for a in authors
            )

            candidates[doi] = {
                "title": title,
                "authors": author_names,
                "doi": doi,
                "journal": (
                    item.get("container-title") or [""]
                )[0],
                "status": "Pending review"
            }

        next_cursor = result.get("next-cursor")

        if len(items) < 100:
            break

        if not next_cursor or next_cursor == cursor:
            break

        cursor = next_cursor

    print("Existing publications:",
          len(data["publications"]))

    print("Candidates requiring review:",
          len(candidates))

    for paper in candidates.values():
        print(json.dumps(
            paper, ensure_ascii=False
        ))

    print("No unverified papers published.")
    print("Existing website content preserved.")


if __name__ == "__main__":
    main()
