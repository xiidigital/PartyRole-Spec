#!/usr/bin/env python3
"""Verifica metadatos Crossref y páginas editoriales del registro S-0273."""
import hashlib
import html
import json
import re
import urllib.request

URLS = {
    "crossref": "https://api.crossref.org/works/10.22492/issn.2436-0503.2024.21",
    "article": "https://papers.iafor.org/submission83796/",
    "license": "https://papers.iafor.org/iafor-publications-and-license-agreement/",
}

def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "PartyRole-Spec/1.0 (research verification)"})
    with urllib.request.urlopen(request, timeout=30) as response:
        body = response.read()
        return response.status, body

def page_text(body):
    text = re.sub(rb"<[^>]+>", b" ", body)
    text = html.unescape(text.decode("utf-8", "replace"))
    return re.sub(r"\s+", " ", text).lower()

results = {}
for name, url in URLS.items():
    status, body = fetch(url)
    digest = hashlib.sha256(body).hexdigest()
    results[name] = {"url": url, "http": status, "bytes": len(body), "sha256": digest, "body": body}
    print(f"{name}: HTTP {status}; {len(body)} bytes; SHA-256 {digest}")
    assert status == 200

crossref = json.loads(results["crossref"]["body"])["message"]
assert crossref["DOI"].lower() == "10.22492/issn.2436-0503.2024.21"
assert crossref["title"][0] == "Breaking Boundaries: How Design Transforms Social Roles and Gender Stereotypes"
assert crossref["page"] == "213-221"
assert crossref["type"] == "proceedings-article"
assert crossref["relation"] == {}

article = page_text(results["article"]["body"])
assert "breaking boundaries: how design transforms social roles and gender stereotypes" in article
assert "10.22492/issn.2436-0503.2024.21" in article
assert "213-221" in article or "213–221" in article
assert "kamc2024" in article

license = page_text(results["license"]["body"])
assert "redistribute" in license
assert "non-commercial purposes" in license
assert "maintain the integrity" in license
assert "copyright notices" in license
print("Verificación de DOI, ficha editorial y condiciones generales IAFOR: OK")
