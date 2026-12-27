#!/usr/bin/env python3
"""Contraste lógico sintético y comprobación optativa de blobs en checkout local; sin red."""
import argparse, hashlib, json, pathlib, datetime
D = pathlib.Path(__file__).resolve().parent
def read_json(name):
    return json.loads((D/name).read_text(encoding="utf-8"))
def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()
def date(s):
    return datetime.date.fromisoformat(s)
def covers(row, day):
    start, end = date(row["inicio"]), date(row["fin"])
    assert start < end, "intervalo sintético inválido"
    return start <= day < end
def fixture():
    d=read_json("casos.json")
    roles=d["roles"]
    assert len({r["alias"] for r in roles}) == len(roles)
    aliases={r["alias"] for r in roles}
    day=date(d["fecha"])
    rows=[]
    projection=digest(roles)
    for c in d["casos"]:
        links=c["asociaciones"]
        if links is None:
            coverage, states=None, None
        else:
            assert all(len(l["extremos"]) == 2 and set(l["extremos"]) <= aliases for l in links), "extremos fixture"
            observed=[l for l in links if covers(l,day)]
            coverage,states=len(observed),[l["estado_local"] for l in observed]
        result={"roles_cubren":sum(covers(r,day) for r in roles),
                "asociaciones_cubren":coverage,
                "estados_asociaciones_cubren":states}
        assert result == c["esperado"], c["id"]
        rows.append({"caso":c["id"],"proyeccion_roles_sha256":projection,**result})
    assert len({r["proyeccion_roles_sha256"] for r in rows})==1
    assert rows[0]["asociaciones_cubren"] != rows[1]["asociaciones_cubren"]
    assert rows[0]["asociaciones_cubren"] == rows[2]["asociaciones_cubren"]
    assert rows[0]["estados_asociaciones_cubren"] != rows[2]["estados_asociaciones_cubren"]
    assert rows[3]["asociaciones_cubren"] is None
    return rows
def source_check(root):
    ev=read_json("evidencia.json")
    results=[]
    for item in ev["fuentes"]:
        if root is None:
            results.append({"id":item["id"],"estado":"NO_REEJECUTADO_SIN_CHECKOUT", "git_blob_declarado":item["git_blob"]})
            continue
        file=root/item["path"]
        content=file.read_bytes()
        actual=hashlib.sha1(b"blob "+str(len(content)).encode()+b"\0"+content).hexdigest()
        assert actual==item["git_blob"], (item["id"],actual)
        lines=content.decode("utf-8").splitlines()
        for a in item["anclas"]:
            assert 1<=a["inicio"]<=a["fin"]<=len(lines), (item["id"],a)
            snippet="\n".join(lines[a["inicio"]-1:a["fin"]])
            assert all(t in snippet for t in a["tokens"]), (item["id"], a)
        results.append({"id":item["id"],"estado":"BLOB_Y_ANCLAS_VERIFICADOS","git_blob":actual})
    return results
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo-root", type=pathlib.Path, help="checkout local con exactamente los blobs fijados")
    args=parser.parse_args()
    print(json.dumps({"nivel":"sintético; no validación SID, Oracle ni OFBiz; sin red",
                      "resultados":fixture(),
                      "fuentes":source_check(args.repo_root)}, ensure_ascii=False, indent=2))
if __name__=="__main__":
    main()
