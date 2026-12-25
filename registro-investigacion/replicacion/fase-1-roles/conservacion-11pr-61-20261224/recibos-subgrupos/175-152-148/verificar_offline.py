#!/usr/bin/env python3
"""Verificación local sin red ni Git: objetos del paquete, no fuentes históricas."""
import hashlib, json, pathlib, re
ROOT=pathlib.Path(__file__).resolve().parent
DENY_REF=re.compile(r"/s/|as attorney.in.fact for|\b\d{10}-\d{2}-\d{6}\b|sec\.gov/Archives|[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}|/workspace/|/home/agent|/tmp/party", re.I)
DENY_EXACT=re.compile(r"/workspace/|/home/agent|/tmp/party|[\w.%+-]+@[\w.-]+\.[A-Za-z]{2,}|authorization:\s*bearer|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY", re.I)
def blob(data):
    return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
def verify(manifest, read):
    rows=manifest["entries"]
    assert len(rows)==12 and len({(e["pr"],e["source_path"]) for e in rows})==12
    assert len({e["relative"] for e in rows})==12 and len({e["source_blob"] for e in rows})==11
    assert sum(e["byte_exact"] for e in rows)==6
    for e in rows:
        rel=e["relative"]
        assert not pathlib.PurePosixPath(rel).is_absolute() and ".." not in pathlib.PurePosixPath(rel).parts
        data=read(rel)
        assert len(data)==e["package_bytes"]
        assert hashlib.sha256(data).hexdigest()==e["package_sha256"]
        assert blob(data)==e["package_gitblob"]
        s=data.decode("utf-8")
        if e["byte_exact"]:
            assert e["classification"]=="BYTE_EXACTO_HISTORICO"
            assert blob(data)==e["source_blob"] and not DENY_EXACT.search(s)
        else:
            assert e["classification"]!="BYTE_EXACTO_HISTORICO"
            assert e["source_blob"] in s and e["head"] in s and e["source_path"] in s
            assert not DENY_REF.search(s)
    return {"paths":12,"original_blobs":11,"exact":6,"references_or_notes":6,"sources_reproduced":0}
if __name__=="__main__":
    manifest=json.loads((ROOT/"manifest.json").read_text(encoding="utf-8"))
    def read(rel):
        p=(ROOT/rel).resolve()
        assert p.is_relative_to(ROOT)
        return p.read_bytes()
    print(json.dumps(verify(manifest,read),sort_keys=True))
