#!/usr/bin/env python3
"""Verifica metadatos de Crossref; no descarga ni lee el PDF del artículo."""

from hashlib import sha256
import json
from urllib.request import Request, urlopen

DOI = "10.1109/kimas.2003.1245051"
URL = "https://api.crossref.org/works/10.1109%2FKIMAS.2003.1245051"
EXPECTED = {
    "doi": DOI,
    "title": "Integrating knowledge centered MAS through organizational links",
    "type": "proceedings-article",
    "year": 2003,
    "pages": "237-242",
    "authors": ["Gimenez-Lugo", "Sichman", "Hubner"],
}


def main() -> None:
    request = Request(
        URL,
        headers={"User-Agent": "PartyRole-Spec/1.0 (bibliographic verification)"},
    )
    with urlopen(request, timeout=20) as response:
        status = response.status
        raw = response.read()
    message = json.loads(raw)["message"]
    actual = {
        "doi": message["DOI"].lower(),
        "title": message["title"][0],
        "type": message.get("type"),
        "year": message.get("published-print", {}).get("date-parts", [[None]])[0][0],
        "pages": message.get("page"),
        "authors": [item.get("family") for item in message.get("author", [])],
    }
    assert status == 200, status
    assert actual == EXPECTED, (actual, EXPECTED)
    print(
        json.dumps(
            {
                "http": status,
                "url": URL,
                "response_bytes": len(raw),
                "response_sha256": sha256(raw).hexdigest(),
                "record": actual,
                "relation": message.get("relation"),
                "abstract_in_crossref": bool(message.get("abstract")),
                "license_urls": [item.get("URL") for item in message.get("license", [])],
                "content_version_links": [
                    {
                        "content_version": item.get("content-version"),
                        "intended_application": item.get("intended-application"),
                    }
                    for item in message.get("link", [])
                ],
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
