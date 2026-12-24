#!/usr/bin/env python3
"""Check manually transcribed, source-specific roster/vote context; not extraction."""
import json
import sys
from copy import deepcopy
from pathlib import Path


def person_key(person):
    name = " ".join((person.get("name") or "").casefold().split())
    state = person.get("state")
    return (name, state.upper() if state else None)


def context_complete(context):
    return bool(
        context.get("committee")
        and context.get("meeting_date")
        and context.get("event_page")
        and context.get("event_id")
        and context.get("source_artifact")
        and context.get("provenance")
    )


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_selections(data):
    selection = data.get("selection")
    report = data.get("ranking_member_report")
    require(isinstance(selection, dict), "falta la evidencia de selección H. Res. 15")
    require(selection.get("person") == {"name": "Jamie Raskin", "state": "MD"}, "persona de selección inesperada")
    require(selection.get("committee") == "Committee on Oversight and Accountability", "comité de selección inesperado")
    require(selection.get("date") == "2023-01-10", "fecha de selección inesperada")
    require(selection.get("claim") == "elected to committee", "la fuente no acredita la selección declarada")
    require(selection.get("ranking_member_designation") is False, "H. Res. 15 no debe convertirse en designación de Ranking Member")
    require(isinstance(report, dict), "falta la fuente separada sobre Ranking Member")
    require(report.get("person") == selection.get("person"), "persona distinta entre fuentes")
    require(report.get("role") == "Ranking Member", "función reportada inesperada")
    require(report.get("date") == "2022-12-22", "fecha del comunicado inesperada")
    require(report.get("claim") == "office reports Democratic caucus election", "el comunicado no acredita la afirmación delimitada")
    require(report.get("is_house_resolution_15") is False, "el comunicado no es H. Res. 15")
    return True


def reject_if_missing(data, key):
    mutated = deepcopy(data)
    mutated.pop(key, None)
    try:
        validate_selections(mutated)
    except ValueError:
        return True
    raise AssertionError(f"no se rechazó entrada sin {key}")


def validate_source_contexts(data):
    roster_ctx = data.get("roster_context")
    vote_ctx = data.get("vote_context")
    require(context_complete(roster_ctx or {}), "contexto manual del roster incompleto")
    require(context_complete(vote_ctx or {}), "contexto manual del voto incompleto")
    expected_event = "https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=115267"
    require(roster_ctx["committee"] == "Committee on Oversight and Accountability", "comité del contexto de roster inesperado")
    require(vote_ctx["committee"] == "Committee on Oversight and Accountability", "comité del contexto de voto inesperado")
    require(roster_ctx["meeting_date"] == "2023-01-31" and vote_ctx["meeting_date"] == "2023-01-31", "fecha de contexto inesperada")
    require(roster_ctx["event_id"] == "115267" and vote_ctx["event_id"] == "115267", "evento de contexto inesperado")
    require(roster_ctx["event_page"] == expected_event and vote_ctx["event_page"] == expected_event, "página oficial de evento inesperada")
    require(roster_ctx["source_artifact"].endswith("HMTG-118-GO00-20230131-SD002.pdf#page=1"), "artefacto de roster inesperado")
    require(vote_ctx["source_artifact"].endswith("CRPT-118-GO00-Vote001-20230131-U1.pdf#page=1"), "artefacto Vote 001 inesperado")
    require(roster_ctx["source_artifact"] != vote_ctx["source_artifact"], "el roster y Vote 001 deben permanecer como fuentes distintas")
    require("roster" in roster_ctx["provenance"].casefold(), "procedencia del roster no explícita")
    require("vote 001" in vote_ctx["provenance"].casefold(), "procedencia de Vote 001 no explícita")
    access = data.get("exact_pdf_access_review", {})
    for key in ("roster", "vote_001"):
        record = access.get(key, {})
        require(record.get("transcription_status") == "prior manual transcription not independently verified in this review", f"estado de transcripción no conservado: {key}")
        require("not_retrievable" in record.get("access_in_review", "").casefold(), f"límite de acceso no conservado: {key}")
    require("not a substitute" in access.get("gpo_relationship", "").casefold(), "GPO debe quedar explícitamente separado")


def can_join(person_a, person_b, context_a, context_b):
    if not context_complete(context_a or {}) or not context_complete(context_b or {}):
        return False
    context_fields = ("committee", "meeting_date", "event_page", "event_id")
    same_context = all(context_a[key] == context_b[key] for key in context_fields)
    key_a, key_b = person_key(person_a), person_key(person_b)
    return same_context and key_a == key_b and key_a[1] is not None


def reject_join_mutation(person_a, person_b, roster_ctx, vote_ctx, mutate):
    roster_mutated, vote_mutated = deepcopy(roster_ctx), deepcopy(vote_ctx)
    mutate(roster_mutated, vote_mutated)
    if can_join(person_a, person_b, roster_mutated, vote_mutated):
        raise AssertionError("una mutación de contexto/persona contradictoria fue aceptada")
    return True


def validate_gpo_transcript(data):
    gpo = data.get("gpo_transcript")
    require(isinstance(gpo, dict), "falta referencia del acta GPO corroborante")
    require(gpo.get("package_id") == "CHRG-118hhrg51118", "package ID GPO inesperado")
    require(gpo.get("held_date") == "2023-01-31", "fecha del acta GPO inesperada")
    require(gpo.get("transcribed_locators", {}).get("first_vote_html_lines") == "1428-1431", "localizador del primer voto inesperado")
    require(gpo.get("transcribed_locators", {}).get("raskin_norton_html_lines") == "1503-1508", "localizador de filas inesperado")
    require(gpo.get("transcribed_locators", {}).get("corrected_tally_and_next_vote_html_lines") == "1572-1578", "localizador del recuento corregido inesperado")
    tally = gpo.get("first_vote_result", {})
    require(tally == {"yea": 19, "nay": 23, "outcome": "failed", "tally_correction_transcribed": True, "next_vote": "Raskin Amendment No. 2"}, "recuento GPO corregido o separación de votos inesperada")
    fingerprint = gpo.get("html_response_fingerprint", {})
    require(fingerprint.get("http_status") == 200 and fingerprint.get("content_type") == "text/html", "respuesta GPO no es la HTML oficial esperada")
    require(fingerprint.get("retained_copy") is False, "no se debe conservar una copia HTML en este paquete")
    require(gpo.get("not_same_artifact_as") == "Vote 001 PDF or committee roster PDF; corroborating official hearing transcript.", "relación entre artefactos GPO mal descrita")



def validate_vote_corroboration(data):
    vote = data.get("vote")
    require(isinstance(vote, dict), "falta el voto nominal transcrito")
    require(vote.get("vote_number") == 1, "el voto principal no es Raskin Amendment No. 1")
    require(vote.get("subject") == "amendment to committee rules offered by Raskin", "asunto del voto principal inesperado")
    require(vote.get("result") == "failed", "desenlace del voto principal no concuerda")
    tally = data.get("gpo_transcript", {}).get("first_vote_result", {})
    require(vote.get("totals") == {"aye": tally.get("yea"), "nay": tally.get("nay")}, "totales del voto principal no concuerdan con la transcripción GPO")


def main(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    validate_selections(data)
    validate_gpo_transcript(data)
    validate_vote_corroboration(data)
    validate_source_contexts(data)
    missing_selection_rejected = reject_if_missing(data, "selection")
    missing_role_report_rejected = reject_if_missing(data, "ranking_member_report")
    roster_ctx = data["roster_context"]
    vote_ctx = data["vote_context"]
    require(context_complete(roster_ctx), "contexto de roster incompleto")
    require(context_complete(vote_ctx), "contexto de voto incompleto")
    require(roster_ctx["source_artifact"] != vote_ctx["source_artifact"], "las dos fuentes de contexto deben ser artefactos distintos")
    roster = {person_key(row["person"]): row for row in data["roster"]}
    vote_rows = {person_key(row["person"]): row for row in data["vote"]["rows"]}
    target = ("jamie raskin", "MD")
    control = ("eleanor holmes norton", "DC")
    assert target in roster and target in vote_rows
    assert control in roster and control in vote_rows
    assert can_join(roster[target]["person"], vote_rows[target]["person"], roster_ctx, vote_ctx)
    assert can_join(roster[control]["person"], vote_rows[control]["person"], roster_ctx, vote_ctx)
    assert not can_join(roster[target]["person"], data["name_only_control"]["person"], roster_ctx, data["name_only_control"].get("context"))
    assert not can_join(roster[target]["person"], vote_rows[control]["person"], roster_ctx, vote_ctx)

    mutations = {
        "different_date": lambda r, v: v.update(meeting_date="2023-02-01"),
        "different_committee": lambda r, v: v.update(committee="Committee on Agriculture"),
        "different_event": lambda r, v: v.update(event_id="115268", event_page="https://docs.house.gov/Committee/Calendar/ByEvent.aspx?EventID=115268"),
        "different_state": lambda r, v: None,
    }
    mutation_results = {}
    for name, mutate in mutations.items():
        r_ctx, v_ctx = deepcopy(roster_ctx), deepcopy(vote_ctx)
        p_roster, p_vote = deepcopy(roster[target]["person"]), deepcopy(vote_rows[target]["person"])
        if name == "different_state":
            p_vote["state"] = "DC"
        else:
            mutate(r_ctx, v_ctx)
        assert not can_join(p_roster, p_vote, r_ctx, v_ctx), f"mutación no rechazada: {name}"
        mutation_results[name] = "rejected"

    vote_mutations = {
        "different_vote_number": lambda vote: vote.update(vote_number=2),
        "different_subject": lambda vote: vote.update(subject="amendment to committee rules offered by Mr. Lynch"),
        "different_result": lambda vote: vote.update(result="passed"),
        "different_totals": lambda vote: vote.update(totals={"aye": 23, "nay": 19}),
        "vote_2_lynch_approved_23_19": lambda vote: vote.update(vote_number=2, subject="amendment to committee rules offered by Mr. Lynch", result="passed", totals={"aye": 23, "nay": 19}),
    }
    vote_mutation_results = {}
    for name, mutate in vote_mutations.items():
        mutated = deepcopy(data)
        mutate(mutated["vote"])
        try:
            validate_vote_corroboration(mutated)
        except ValueError:
            vote_mutation_results[name] = "rejected"
        else:
            raise AssertionError(f"mutación de voto no rechazada: {name}")

    assert roster[target]["role_label"] == "Ranking Member"
    assert vote_rows[target]["role_label"] == "Ranking Member"
    assert vote_rows[target]["vote"] == "Aye"
    assert vote_rows[control]["vote"] == "Aye"
    assert target != control
    result = {
        "case_id": data["case_id"],
        "selection_for_committee_documented": True,
        "ranking_member_report_is_separate_source": True,
        "missing_selection_mutation": "rejected" if missing_selection_rejected else "unexpectedly accepted",
        "missing_ranking_member_report_mutation": "rejected" if missing_role_report_rejected else "unexpectedly accepted",
        "roster_to_vote_join": "not verified: exact roster and Vote 001 PDFs were not independently accessible; only prior manual transcriptions are present",
        "transcription_context_consistency": "internal fixture consistency only; source rows unverified in this review",
        "raskin_vote_recorded": "unverified prior manual transcription: " + vote_rows[target]["vote"],
        "gpo_is_substitute_for_roster_or_vote001": False,
        "other_named_row_control": "prior manual Norton transcription remains a separate fixture row; source unverified",
        "name_only_without_state_or_context": "rejected",
        "context_mutations": mutation_results,
        "prior_transcription_fields_match_separately_documented_gpo_account": True,
        "gpo_vote_identity_mutations": vote_mutation_results,
        "gpo_transcript_corroboration": "separate GPO transcript corroborates a distinct account of the Raskin No. 1 vote identity, 19 yea / 23 nay tally, and failed outcome before No. 2 begins; it does not replace either exact PDF",
        "exact_pdf_source_status": "both document PDFs remain uncotejados in this review; file-specific rights and offline reproducibility are unverified",
        "gpo_html_sha256_is_local_archive": False,
        "assignment_id_cited_by_vote": False,
        "resolution_id_cited_by_vote": False,
        "supports_action_exclusively_in_virtue_of_role": False,
        "supports_authority_or_mandate": False,
        "interpretation": "no source-verified roster-to-vote inference; the prior transcription remains exploratory"
    }
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("uso: python3 verify.py case.json")
    main(sys.argv[1])
