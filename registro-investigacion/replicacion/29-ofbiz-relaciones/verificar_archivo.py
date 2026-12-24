#!/usr/bin/env python3
"""Verifica desde un Git temporal las copias textuales de OFBiz fijadas en SRC-0010."""
from __future__ import annotations

import hashlib
import json
import subprocess
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
MANIFEST = ROOT / "ref/pub/SRC-0010_ofbiz-71067f24_manifest.json"
CHECKSUMS = ROOT / "ref/pub/SRC-0010_ofbiz-71067f24_SHA256SUMS"
REPO_URL = "https://github.com/apache/ofbiz-framework.git"


def git(*args: str, data: bytes | None = None) -> bytes:
    result = subprocess.run(
        ["git", *args], input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True
    )
    return result.stdout


def git_at(repository: Path, *args: str, data: bytes | None = None) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repository), *args],
        input=data,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    )
    return result.stdout


def sha256(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def main() -> None:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    commit = manifest["commit"]
    if manifest["source_id"] != "SRC-0010" or commit != "71067f24d15fb567b00af4dedba5b6a626d2051b":
        raise SystemExit("La ficha no coincide con SRC-0010 / release24.09.09 fijado.")
    verification = manifest["verification"]
    if sha256((ROOT / verification["script_path"]).read_bytes()) != verification["script_sha256"]:
        raise SystemExit("La huella del verificador no coincide con el manifiesto.")

    # Cada invocación crea un Git temporal vacío y obtiene la etiqueta del origen oficial.
    with tempfile.TemporaryDirectory(prefix="ofbiz-src-0010-") as temp:
        upstream = Path(temp) / "upstream.git"
        subprocess.run(["git", "init", "--bare", "-q", str(upstream)], check=True)
        git_at(upstream, "remote", "add", "origin", REPO_URL)
        subprocess.run(
            [
                "git", "-C", str(upstream), "fetch", "--filter=blob:none", "--depth=1",
                "origin", "refs/tags/release24.09.09:refs/tags/release24.09.09",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        resolved = git_at(upstream, "rev-parse", "refs/tags/release24.09.09^{commit}").decode().strip()
        if resolved != commit:
            raise SystemExit(f"La etiqueta resuelve a {resolved}, no a {commit}.")

        verified = 0
        contents_by_path: dict[str, bytes] = {}
        for item in manifest["files"]:
            original = item["upstream_path"]
            blob = git_at(upstream, "rev-parse", f"{commit}:{original}").decode().strip()
            source_bytes = git_at(upstream, "show", f"{commit}:{original}")
            archived_path = ROOT / item["archive_path"]
            archived_bytes = archived_path.read_bytes()
            if blob != item["upstream_blob"]:
                raise SystemExit(f"Blob Git distinto para {original}: {blob}")
            if sha256(source_bytes) != item["sha256"] or len(source_bytes) != item["size_bytes"]:
                raise SystemExit(f"Huella o tamaño distinto para {original}.")
            if b"\0" in source_bytes or archived_bytes != source_bytes:
                raise SystemExit(f"Archivo no textual o copia no exacta: {item['archive_path']}.")
            if original not in ("LICENSE", "NOTICE") and b"Apache License, Version 2.0" not in source_bytes[:4096]:
                raise SystemExit(f"Encabezado Apache-2.0 no confirmado en {original}.")
            contents_by_path[original] = source_bytes
            verified += 1

        license_bytes = contents_by_path["LICENSE"]
        notice_bytes = contents_by_path["NOTICE"]
        if b"Apache License" not in license_bytes[:300] or b"Version 2.0" not in license_bytes[:300]:
            raise SystemExit("LICENSE no identifica Apache License 2.0.")
        if b"Apache OFBiz" not in notice_bytes or b"Apache Software Foundation" not in notice_bytes:
            raise SystemExit("NOTICE no contiene la atribución ASF esperada.")

        for check in manifest["source_locators"]:
            lines = contents_by_path[check["upstream_path"]].decode("utf-8").splitlines()
            for anchor in check["ranges"]:
                excerpt = "\n".join(lines[anchor["start"] - 1 : anchor["end"]])
                for needle in anchor["must_contain"]:
                    if needle not in excerpt:
                        raise SystemExit(
                            f"Localizador no coincide: {check['upstream_path']}"
                            f" {anchor['start']}-{anchor['end']} falta {needle!r}."
                        )

    checksum_lines = CHECKSUMS.read_text(encoding="utf-8").splitlines()
    if not checksum_lines:
        raise SystemExit("SHA256SUMS está vacío.")
    for line in checksum_lines:
        expected, relative = line.split("  ", 1)
        if sha256((ROOT / relative).read_bytes()) != expected:
            raise SystemExit(f"SHA-256 local distinto: {relative}.")

    print(f"OK: {verified} objetos fuente byte a byte; tag={manifest['release_tag']}; commit={commit}")
    print("OK: blobs Git, SHA-256, tamaño, licencia/NOTICE, copias existentes y rangos de símbolo/línea.")


if __name__ == "__main__":
    main()
