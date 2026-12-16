"""Independent v2 intake rejects reused sources and stays unready when empty."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest
from pydantic import ValidationError

from qa.evaluation_v2 import (
    V1,
    V2,
    Adjudication,
    CollectionApproval,
    CollectionChannel,
    CollectionProvenance,
    EvaluationCase,
    EvidenceDocument,
    EvidenceKind,
    IndependentReview,
    RubricApproval,
    SemanticClearance,
    V2Manifest,
    differing_field_paths,
    existing_corpus,
    normalized_text,
    render_blind_packet,
    screen_intake,
    source_similarity,
    text_digest,
    validate_repository,
)
from qa.frozen_evaluation import file_digest


def control_case(text: str = "DOCUMENT CONTROL TOKEN") -> EvaluationCase:
    """Use non-student control text in memory; never seed a v2 case file."""
    when = datetime(2026, 10, 17, tzinfo=UTC)
    return EvaluationCase(
        schema_version="independent-evaluation-case-v2",
        case_id="ev2-0123456789ab",
        blind_id="B2-0123456789AB",
        domain_tags=["control"],
        provenance=CollectionProvenance(
            participant_key="p-0123456789abcdef",
            lineage_key="ln-0123456789abcdef",
            channel=CollectionChannel.STUDENT_DIRECT,
            collector_id="test-collector",
            collected_at=when,
            consent_record_ref="TEST_ONLY",
            permission_scope="evaluation_review_only",
            anonymized_by="test-anonymizer",
            anonymized_at=when,
            privacy_checked_by="test-privacy-reviewer",
            privacy_checked_at=when,
            originality_attested_by="test-collector",
            originality_attested_at=when,
            no_development_reuse_attested=True,
        ),
        documents=[
            EvidenceDocument(
                document_id="doc-1",
                kind=EvidenceKind.OTHER,
                anonymized_text=text,
                text_sha256=text_digest(text),
                original_artifact_sha256=text_digest("TEST_ONLY_ORIGINAL"),
                secure_original_ref="TEST_ONLY",
                extraction_method="test-control",
            )
        ],
    )


def test_empty_v2_is_versioned_and_readiness_blocked():
    before = {
        path.relative_to(V1).as_posix(): file_digest(path)
        for path in V1.rglob("*")
        if path.is_file()
    }
    status = validate_repository()
    after = {
        path.relative_to(V1).as_posix(): file_digest(path)
        for path in V1.rglob("*")
        if path.is_file()
    }
    assert before == after
    assert status.evaluation_ready is False
    assert status.source_cases == 0
    assert status.target_cases == 20
    assert status.independently_reviewed_cases == 0
    assert status.adjudicated_cases == 0
    assert "rubric_human_approval_missing" in status.blockers
    assert "collection_coverage_approval_missing" in status.blockers
    assert (V2 / "cases.jsonl").read_bytes() == b""
    assert (V2 / "rubric_approval.json").read_text("utf-8").strip() == "null"


def test_all_500_sources_are_compared_with_frozen_membership():
    corpus, lineages = existing_corpus()
    assert len(corpus) == 500
    assert len(lineages) == 134
    assert sum(item[1] == "evaluation" for item in corpus.values()) == 80
    assert sum(item[1] == "development_exposed" for item in corpus.values()) == 112


def test_exact_corpus_reuse_and_normalized_duplicates_rejected():
    corpus, lineages = existing_corpus()
    source = next(iter(corpus.values()))[0]
    with pytest.raises(ValueError, match="Duplicate source"):
        screen_intake([control_case(source)], corpus, lineages)
    with pytest.raises(ValueError, match="Duplicate source"):
        screen_intake(
            [control_case("Alpha, Beta!")],
            {"old-control": ("alpha beta", "development_exposed", "old-lineage")},
            {"old-lineage"},
        )


def test_source_digests_provenance_and_unknown_fields_are_enforced():
    case = control_case()
    document = case.documents[0].model_dump(mode="json")
    document["text_sha256"] = text_digest("different")
    with pytest.raises(ValidationError, match="fingerprint mismatch"):
        EvidenceDocument.model_validate(document)
    provenance = case.provenance.model_dump(mode="json")
    provenance["no_development_reuse_attested"] = False
    with pytest.raises(ValidationError, match="no development reuse"):
        CollectionProvenance.model_validate(provenance)
    raw = case.model_dump(mode="json")
    raw["model_prediction"] = {"label": "forbidden"}
    with pytest.raises(ValidationError, match="Extra inputs"):
        EvaluationCase.model_validate(raw)


def test_semantic_screen_flags_candidates_but_does_not_clear_them():
    assert normalized_text("Résumé—研究") == "résumé 研究"
    assert source_similarity("alpha beta gamma", "alpha beta gamma delta") >= 0.65
    case = control_case("DOCUMENT CONTROL TOKEN A")
    hits = screen_intake(
        [case],
        {"old-control": ("DOCUMENT CONTROL TOKEN B", "evaluation", "old-lineage")},
        {"old-lineage"},
    )
    assert [item.existing_case_id for item in hits[case.case_id]] == ["old-control"]
    second = case.model_copy(
        update={"case_id": "ev2-aaaaaaaaaaaa", "blind_id": "B2-AAAAAAAAAAAA"}
    )
    with pytest.raises(ValueError, match="Duplicate v2 participant"):
        screen_intake([case, second], {}, set())


def test_original_artifact_cannot_be_reused_across_v2_cases():
    first = control_case()
    second_text = "DIFFERENT DOCUMENT CONTROL TOKEN"
    second = first.model_copy(
        update={
            "case_id": "ev2-aaaaaaaaaaaa",
            "blind_id": "B2-AAAAAAAAAAAA",
            "provenance": first.provenance.model_copy(
                update={
                    "participant_key": "p-aaaaaaaaaaaaaaaa",
                    "lineage_key": "ln-aaaaaaaaaaaaaaaa",
                }
            ),
            "documents": [
                first.documents[0].model_copy(
                    update={
                        "anonymized_text": second_text,
                        "text_sha256": text_digest(second_text),
                    }
                )
            ],
        }
    )
    with pytest.raises(ValueError, match="Original artifact reused"):
        screen_intake([first, second], {}, set())


def test_every_changed_review_field_has_a_disagreement_path():
    left = {"claims": [{"presence": "unknown", "quote": "CONTROL"}]}
    right = {"claims": [{"presence": "reported_present", "quote": "CONTROL"}]}
    assert differing_field_paths(left, right) == {"$.claims[0].presence"}
    assert differing_field_paths(left, left) == set()
    assert differing_field_paths({"claims": []}, right) == {"$.claims"}


def test_blind_packet_omits_mapping_and_provenance():
    case = control_case()
    packet = render_blind_packet([case])
    assert case.blind_id in packet
    assert case.documents[0].anonymized_text in packet
    assert case.case_id not in packet
    assert case.provenance.participant_key not in packet
    assert case.documents[0].secure_original_ref not in packet
    assert "Blank worksheet" in packet


def test_control_only_intake_cannot_bypass_human_review_gates(tmp_path: Path):
    """A temporary non-student control probes gates; repository v2 stays empty."""
    directory = tmp_path / "v2-control"
    directory.mkdir()
    for name in (
        "manifest.json",
        "rubric_approval.json",
        "collection_approval.json",
        "semantic_clearances.jsonl",
        "independent_reviews.jsonl",
        "adjudications.jsonl",
    ):
        (directory / name).write_bytes((V2 / name).read_bytes())
    case = control_case()
    manifest = json.loads((directory / "manifest.json").read_text("utf-8"))
    manifest["case_ids"] = [case.case_id]
    (directory / "manifest.json").write_text(json.dumps(manifest), "utf-8")
    (directory / "cases.jsonl").write_text(case.model_dump_json() + "\n", "utf-8")
    status = validate_repository(directory)
    assert status.evaluation_ready is False
    assert status.source_cases == 1
    assert "rubric_human_approval_missing" in status.blockers
    assert "collection_coverage_approval_missing" in status.blockers
    assert f"semantic_clearance_missing:{case.case_id}" in status.blockers
    assert f"two_independent_reviews_missing:{case.case_id}" in status.blockers
    assert f"human_adjudication_missing:{case.case_id}" in status.blockers
    assert (V2 / "cases.jsonl").read_bytes() == b""


@pytest.mark.parametrize(
    ("filename", "model"),
    [
        ("manifest.schema.json", V2Manifest),
        ("case.schema.json", EvaluationCase),
        ("semantic_clearance.schema.json", SemanticClearance),
        ("independent_review.schema.json", IndependentReview),
        ("adjudication.schema.json", Adjudication),
        ("rubric_approval.schema.json", RubricApproval),
        ("collection_approval.schema.json", CollectionApproval),
    ],
)
def test_exported_schemas_match_executable_contract(filename, model):
    assert json.loads((V2 / filename).read_text("utf-8")) == model.model_json_schema()
