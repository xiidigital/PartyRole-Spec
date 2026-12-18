#!/usr/bin/env python3
"""Verificación estática reproducible de la ruta Claim → PractitionerRole en FHIR R5."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
PUB = ROOT / "ref" / "pub"
FILES = {
    "claim": PUB / "SRC-0119_fhir-r5-core-5.0.0_Claim-elements.json",
    "practitioner_role": PUB / "SRC-0119_fhir-r5-core-5.0.0_PractitionerRole-elements.json",
    "claim_use": PUB / "SRC-0119_fhir-r5-core-5.0.0_ValueSet-claim-use.json",
    "package": PUB / "SRC-0119_fhir-r5-core-5.0.0_package.json",
}
EXPECTED = {
    "claim": "5abfbfd2224a0914d1dbd3e44b18411067c0fd231ec520140c03a6e98572f117",
    "practitioner_role": "979db7bfc7ccfe1d2ccc26317e5a62e3187c702e0b6a235969fe569df8ac49ea",
    "claim_use": "a2f953d19e853aefa777d1b5a60f4c269edba072eaf65874ebd789a2f049a964",
    "package": "5ee555ae53b7688664d13e7862b48686d0939a70a70668502d25ddc82215c923",
}
ARCHIVE_SHA256 = "09f22107bef64313545a50d2c127d20f81173c499a395672fae089bc23e72fab"
MANIFEST = Path(__file__).resolve().parent / "manifiesto.json"
ROLE_PROFILE = "http://hl7.org/fhir/StructureDefinition/PractitionerRole"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def elements(resource: dict) -> dict[str, dict]:
    return {e.get("path"): e for e in resource.get("elementos", [])}


def target_profiles(element: dict) -> list[str]:
    return [profile for typ in element.get("type", []) for profile in typ.get("targetProfile", [])]


def check_link(claim: dict, practitioner_role: dict) -> bool:
    ce, pe = elements(claim), elements(practitioner_role)
    seq = ce.get("Claim.item.careTeamSequence")
    team_seq = ce.get("Claim.careTeam.sequence")
    provider = ce.get("Claim.careTeam.provider")
    role_period = pe.get("PractitionerRole.period")
    role_id = pe.get("PractitionerRole.id")
    if not all((seq, team_seq, provider, role_period, role_id)):
        return False
    return (
        seq.get("type", [{}])[0].get("code") == "positiveInt"
        and team_seq.get("type", [{}])[0].get("code") == "positiveInt"
        and ROLE_PROFILE in target_profiles(provider)
        and seq.get("min") == 0
        and team_seq.get("min") == 1
        and role_period.get("min") == 0
        and role_id.get("min") == 0
    )


def check() -> dict:
    digests = {key: sha256(path) for key, path in FILES.items()}
    for key, expected in EXPECTED.items():
        if digests[key] != expected:
            raise ValueError(f"huella discordante: {key} {digests[key]}")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    expected_manifest = {"sha256_archivo_distribucion": ARCHIVE_SHA256, "identificador": "SRC-0119", "paquete": "hl7.fhir.r5.core", "version": "5.0.0", "licencia": "CC0-1.0"}
    if any(manifest.get(key) != value for key, value in expected_manifest.items()):
        raise ValueError("metadatos del manifiesto discordantes")
    manifest_hashes = {row["ruta"].split("/")[-1]: row["sha256"] for row in manifest.get("archivos", [])}
    if manifest_hashes != {path.name: EXPECTED[key] for key, path in FILES.items()}:
        raise ValueError("inventario de huellas del manifiesto discordante")
    package = json.loads(FILES["package"].read_text(encoding="utf-8"))
    claim = json.loads(FILES["claim"].read_text(encoding="utf-8"))
    role = json.loads(FILES["practitioner_role"].read_text(encoding="utf-8"))
    use = json.loads(FILES["claim_use"].read_text(encoding="utf-8"))
    if (package.get("name"), package.get("version"), package.get("license")) != ("hl7.fhir.r5.core", "5.0.0", "CC0-1.0"):
        raise ValueError("metadatos de paquete inesperados")
    if claim.get("version") != "5.0.0" or role.get("version") != "5.0.0" or use.get("version") != "5.0.0":
        raise ValueError("versión de recurso distinta de FHIR R5 5.0.0")
    if claim.get("fuente") != "http://hl7.org/fhir/StructureDefinition/Claim" or claim.get("sha256_archivo_original") != "56e13f55a1334183113539ad69caa4d865c17fb4ce285efa07c2a5d0f9abfd47":
        raise ValueError("procedencia del extracto Claim discordante")
    if role.get("fuente") != "http://hl7.org/fhir/StructureDefinition/PractitionerRole" or role.get("sha256_archivo_original") != "5684c19b945e3c68de61cbbc78fbbe695ff29ae39a14c078092d8f9e9b0283f6":
        raise ValueError("procedencia del extracto PractitionerRole discordante")
    ce, pe = elements(claim), elements(role)
    required_paths = [
        "Claim.item.careTeamSequence", "Claim.careTeam.sequence", "Claim.careTeam.provider",
        "Claim.item.serviced[x]", "Claim.item.encounter", "Claim.use",
        "PractitionerRole.id", "PractitionerRole.period", "PractitionerRole.practitioner",
        "PractitionerRole.organization", "PractitionerRole.code",
    ]
    missing = [p for p in required_paths if p not in ce and p not in pe]
    if missing:
        raise ValueError(f"elementos ausentes: {missing}")
    if not check_link(claim, role):
        raise ValueError("no se encontró la ruta estructural de Claim a PractitionerRole")
    if "preauthorization" not in ce["Claim.use"].get("definition", "").casefold():
        raise ValueError("no se documentó preautorización en Claim.use")
    if "pre-determination" not in ce["Claim.use"].get("definition", "").casefold():
        raise ValueError("no se documentó predeterminación en Claim.use")
    if "predetermination" not in use.get("description", ""):
        raise ValueError("ValueSet claim-use no describe predeterminación")
    if ce["Claim.item.serviced[x]"].get("min") != 0 or ce["Claim.item.careTeamSequence"].get("min") != 0:
        raise ValueError("la opcionalidad de fecha/relación cambió")

    # Mutaciones solo en memoria: demuestran dependencia de los elementos estructurales.
    mutated_provider = json.loads(json.dumps(claim))
    mce = elements(mutated_provider)
    next(e for e in mutated_provider["elementos"] if e.get("path") == "Claim.careTeam.provider")["type"][0]["targetProfile"].remove(ROLE_PROFILE)
    negative_target_removed = not check_link(mutated_provider, role)
    if not negative_target_removed:
        raise ValueError("control negativo falló: quitó PractitionerRole pero aún acepta la ruta")
    mutated_sequence = json.loads(json.dumps(claim))
    mutated_sequence["elementos"] = [e for e in mutated_sequence["elementos"] if e.get("path") != "Claim.item.careTeamSequence"]
    negative_sequence_removed = not check_link(mutated_sequence, role)
    if not negative_sequence_removed:
        raise ValueError("control negativo falló: quitó careTeamSequence pero aún acepta la ruta")

    return {
        "resultado": "PASS",
        "fuente": {"id": "SRC-0119", "paquete": package["name"], "version": package["version"], "licencia": package["license"], "sha256_tgz": ARCHIVE_SHA256},
        "verificacion": "capacidad de representación en definiciones de estructura; no validación de instancia",
        "ruta": ["Claim.item.careTeamSequence (opcional)", "Claim.careTeam.sequence (clave local de enlace)", "Claim.careTeam.provider (Reference permite PractitionerRole)", "PractitionerRole.id / practitioner / organization / code / period"],
        "fecha_servicio": "Claim.item.serviced[x] admite date o Period, pero la definición no afirma una regla que compruebe su intersección con PractitionerRole.period",
        "limites": ["No se leyó una instancia Claim real.", "Claim.use permite claim, preauthorization y predetermination; no se infiere que el servicio ocurrió.", "La relación Claim.item.careTeamSequence y campos PractitionerRole.id, practitioner, organization y period son opcionales.", "Este control estático no prueba integridad referencial, ejecución, autorización efectiva ni alineación temporal entre recursos.", "No valida FHIR completo ni perfiles de implementación."],
        "controles": {"positivos": {"paquete_y_recursos_version_5_0_0": True, "ruta_careTeamSequence_a_PractitionerRole": True, "fechas_y_periodos_declarados": True}, "negativos": {"quitar_targetProfile_PractitionerRole_rompe_ruta": negative_target_removed, "quitar_careTeamSequence_rompe_ruta": negative_sequence_removed}},
        "instancia_claim_real_leida": False,
        "acto_real_observado": False,
        "sha256_archivos": digests,
        "manifiesto_verificado": True,
    }


def main() -> int:
    try:
        data = check()
        sys.stdout.buffer.write((json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8"))
        return 0
    except Exception as exc:
        sys.stderr.write(f"ERROR: {exc}\n")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
