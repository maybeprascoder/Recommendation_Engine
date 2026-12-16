"""Generic evidence contracts, semantic review filtering, and real CLI smoke."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

from unihive.llm.analysis_cli import RecordedClient, RecordedResponses
from unihive.llm.provider import ProviderError
from unihive.llm.understanding import _draft_schema, analyze_documents
from unihive.understanding import (
    SourceDocument,
    SupportReview,
    UnderstandingDraft,
    complete_unknown_dimensions,
    load_evaluation_rubric,
    normalize_model_draft,
    supported_ids,
    validate_draft,
)

TEXT = (
    "I designed a rainwater monitor and compared sensor readings "
    "against a manual gauge."
)
ROOT = Path(__file__).resolve().parents[1]


def example() -> dict:
    citation = {"document_id": "document-1", "quote": TEXT}
    return {
        "claims": [
            {
                "id": "c1",
                "category": "project",
                "statement": TEXT,
                "attribution": "student",
                "citations": [citation],
                "duplicate_of": None,
            }
        ],
        "academics": [],
        "judgments": [
            {
                "id": "j" + str(i),
                "claim_id": "c1",
                "dimension": dimension,
                "label": label,
                "rationale": "The passage describes the work.",
                "citations": [citation],
            }
            for i, (dimension, label) in enumerate(
                [
                    ("ownership", "unknown"),
                    ("depth", "designed"),
                    ("evaluation", "compared"),
                    ("impact", "unknown"),
                ]
            )
        ],
        "competencies": [
            {
                "id": "s1",
                "claim_id": "c1",
                "competency_id": None,
                "observed_skill": "sensor evaluation",
                "rationale": "Explicit comparison with a reference gauge.",
                "citations": [citation],
            }
        ],
        "questions": [],
        "unassessed": ["Ownership and adoption are not established."],
    }


def review_for(draft: dict) -> dict:
    return {
        "checks": [
            {
                "target_id": item["id"],
                "verdict": "supported",
                "explanation": "Consistent with the supplied passage.",
            }
            for key in ("claims", "judgments", "competencies")
            for item in draft[key]
        ]
    }


def parse(data: dict) -> UnderstandingDraft:
    return UnderstandingDraft.model_validate_json(json.dumps(data), strict=True)


def validate(data: dict) -> None:
    validate_draft(
        parse(data),
        [SourceDocument(id="document-1", text=TEXT)],
        load_evaluation_rubric(),
        {"programming": "Writing software"},
    )


def test_unfamiliar_project_is_preserved_without_invented_taxonomy() -> None:
    data = example()
    validate(data)
    responses = RecordedResponses(
        draft=parse(data), review=SupportReview(**review_for(data))
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=TEXT)],
        RecordedClient(responses),
        taxonomy_version="test-v1",
        competency_catalog={},
    )
    assert result.supported_claim_ids == ["c1"]
    assert result.supported_judgment_ids == ["j1", "j2"]
    assert result.supported_competency_ids == ["s1"]
    assert not result.scoring_enabled and result.requires_confirmation
    assert result.audit.provider == "recorded-offline"
    assert result.audit.rubric_snapshot.provisional


@pytest.mark.parametrize(
    "mutation",
    [
        "quote",
        "blank_quote",
        "source",
        "competency",
        "label",
        "dimension",
        "missing_dimension",
        "duplicate_id",
        "duplicate_dimension",
        "claim_reference",
        "self_duplicate",
        "unknown_duplicate",
        "question_reference",
    ],
)
def test_invalid_provenance_and_references_fail_closed(mutation: str) -> None:
    data = example()
    if mutation == "quote":
        data["claims"][0]["citations"][0]["quote"] = (
            "I published a top conference paper."
        )
    elif mutation == "blank_quote":
        data["claims"][0]["citations"][0]["quote"] = " "
    elif mutation == "source":
        data["claims"][0]["citations"][0]["document_id"] = "nonexistent"
    elif mutation == "competency":
        data["competencies"][0]["competency_id"] = "invented"
    elif mutation == "label":
        data["judgments"][0]["label"] = "world_class"
    elif mutation == "dimension":
        data["judgments"][0]["dimension"] = "prestige"
    elif mutation == "missing_dimension":
        data["judgments"].pop()
    elif mutation == "duplicate_id":
        data["judgments"][0]["id"] = "c1"
    elif mutation == "duplicate_dimension":
        data["judgments"][0]["dimension"] = "depth"
    elif mutation == "claim_reference":
        data["judgments"][0]["claim_id"] = "invented"
    elif mutation == "self_duplicate":
        data["claims"][0]["duplicate_of"] = "c1"
    elif mutation == "unknown_duplicate":
        data["claims"][0]["duplicate_of"] = "missing"
    elif mutation == "question_reference":
        data["questions"] = [
            {"claim_id": "missing", "question": "Explain?", "reason": "Missing"}
        ]
    with pytest.raises(ValueError):
        validate(data)


def test_rejected_claim_suppresses_even_accepted_child_judgments() -> None:
    data = example()
    checks = review_for(data)
    checks["checks"][0]["verdict"] = "unsupported"
    checks["checks"][0]["explanation"] = (
        "Source describes coursework, not a publication."
    )
    assert supported_ids(parse(data), SupportReview(**checks)) == ([], [], [])


@pytest.mark.parametrize("mutation", ["missing", "duplicate", "invented"])
def test_review_requires_exact_target_coverage(mutation: str) -> None:
    data = example()
    checks = review_for(data)
    if mutation == "missing":
        checks["checks"].pop()
    elif mutation == "duplicate":
        checks["checks"].append(checks["checks"][0])
    else:
        checks["checks"][0]["target_id"] = "invented"
    with pytest.raises(ValueError, match="exactly once"):
        supported_ids(parse(data), SupportReview(**checks))


def test_semantic_rejection_generates_clarification() -> None:
    data = example()
    checks = review_for(data)
    checks["checks"][2]["verdict"] = "uncertain"
    client = RecordedClient(
        RecordedResponses(draft=parse(data), review=SupportReview(**checks))
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=TEXT)],
        client,
        taxonomy_version="test",
        competency_catalog={},
    )
    assert "j1" not in result.supported_judgment_ids
    assert result.questions[0].claim_id == "c1"


def test_invalid_draft_does_not_make_review_call() -> None:
    data = example()
    data["claims"][0]["citations"][0]["quote"] = "invented quote"
    client = RecordedClient(
        RecordedResponses(draft=parse(data), review=SupportReview(checks=[]))
    )
    with pytest.raises(ProviderError, match="source passage"):
        analyze_documents(
            [SourceDocument(id="document-1", text=TEXT)],
            client,
            taxonomy_version="test",
            competency_catalog={},
        )
    assert next(client._responses).checks == []


def test_generation_schema_only_allows_exact_source_citation_passages() -> None:
    documents = [
        SourceDocument(
            id="source",
            text="First exact source line.\nSecond exact source line.",
        )
    ]
    schema = _draft_schema(documents, load_evaluation_rubric())
    citation = schema["$defs"]["Citation"]["properties"]
    assert citation["document_id"]["enum"] == ["source"]
    assert citation["quote"]["enum"] == [
        "First exact source line.",
        "Second exact source line.",
    ]
    assert "First source line..." not in citation["quote"]["enum"]


def test_model_normalization_fails_closed_on_invalid_and_duplicate_judgments() -> None:
    data = example()
    data["judgments"] = [
        {
            **data["judgments"][0],
            "id": "invalid",
            "dimension": "evaluation",
            "label": "reported",
        },
        {
            **data["judgments"][1],
            "id": "depth-a",
            "dimension": "depth",
            "label": "applied",
        },
        {
            **data["judgments"][1],
            "id": "depth-b",
            "dimension": "depth",
            "label": "designed",
        },
    ]
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    by_dimension = {item.dimension: item for item in draft.judgments}
    assert set(by_dimension) == {"ownership", "depth", "evaluation", "impact"}
    assert by_dimension["depth"].label == "unknown"
    assert by_dimension["evaluation"].label == "unknown"
    assert by_dimension["depth"].id.startswith("unassessed_")
    validate_draft(
        draft,
        [SourceDocument(id="document-1", text=TEXT)],
        load_evaluation_rubric(),
        {},
    )


def test_model_normalization_repairs_missing_and_stray_academic_records() -> None:
    data = example()
    education = "Example College, BSc."
    data["claims"].append(
        {
            "id": "education",
            "category": "education",
            "statement": education,
            "attribution": "student",
            "citations": [{"document_id": "document-1", "quote": education}],
            "duplicate_of": None,
        }
    )
    data["academics"] = [
        {
            "claim_id": "c1",
            "institution": None,
            "qualification": None,
            "grade": None,
            "grade_scale": None,
        }
    ]
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert [record.claim_id for record in draft.academics] == ["education"]
    assert all(
        getattr(draft.academics[0], field) is None
        for field in ("institution", "qualification", "grade", "grade_scale")
    )
    validate_draft(
        draft,
        [SourceDocument(id="document-1", text=TEXT + "\n" + education)],
        load_evaluation_rubric(),
        {},
    )


def test_database_comparison_cannot_create_catalog_checklist_or_credit() -> None:
    text = "Compared two database engines using query latency and memory consumption."
    citation = {"document_id": "source", "quote": text}
    raw = {
        "claims": [
            {
                "id": "c1",
                "category": "activity",
                "statement": text,
                "attribution": "student",
                "presence": "reported_present",
                "citations": [citation],
                "duplicate_of": None,
            }
        ],
        "academics": [],
        "judgments": [
            {
                "id": "impact",
                "claim_id": "c1",
                "dimension": "impact",
                "label": "measured",
                "rationale": "Metrics were named.",
                "citations": [citation],
            }
        ],
        "competencies": [
            {
                "id": "quant",
                "claim_id": "c1",
                "competency_id": "quantitative_analysis",
                "observed_skill": "Compared performance metrics",
                "rationale": "Latency and memory were compared.",
                "citations": [citation],
            },
            {
                "id": "programming",
                "claim_id": "c1",
                "competency_id": "programming",
                "observed_skill": "null",
                "rationale": "Programming is not evidenced.",
                "citations": [citation],
            },
            {
                "id": "security",
                "claim_id": "c1",
                "competency_id": "security",
                "observed_skill": "Security not demonstrated",
                "rationale": "The activity is unrelated to security.",
                "citations": [citation],
            },
        ],
        "contexts": [],
        "questions": [],
        "unassessed": [],
    }
    raw_draft = UnderstandingDraft.model_validate(raw)
    normalized = normalize_model_draft(raw_draft, load_evaluation_rubric())
    assert [item.id for item in normalized.competencies] == ["quant"]
    review = SupportReview.model_validate(
        {
            "checks": [
                {
                    "target_id": item.id,
                    "verdict": "supported",
                    "explanation": "The model accepted the proposal.",
                }
                for item in [
                    *normalized.claims,
                    *normalized.judgments,
                    *normalized.competencies,
                ]
            ]
        }
    )
    result = analyze_documents(
        [SourceDocument(id="source", text=text)],
        RecordedClient(RecordedResponses(draft=raw_draft, review=review)),
        taxonomy_version="test",
        competency_catalog={
            "programming": "Writing software",
            "quantitative_analysis": "Using quantitative methods",
            "security": "Security methods",
        },
    )
    assert not result.supported_competency_ids
    assert not result.supported_judgment_ids
    assert {item.id for item in result.draft.competencies} == {"quant"}
    assert (
        next(
            check
            for check in result.support_review.checks
            if check.target_id == "quant"
        ).verdict
        == "unsupported"
    )


def test_service_cache_design_can_support_distributed_systems() -> None:
    text = (
        "I independently designed the cache-key and invalidation strategy for our "
        "catalog service, then compared load tests with caching disabled; p95 "
        "latency fell from 420 ms to 270 ms."
    )
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text,
        category="project",
        citations=[citation],
    )
    data["judgments"] = []
    data["competencies"] = [
        {
            "id": "distributed",
            "claim_id": "c1",
            "competency_id": "distributed_systems",
            "observed_skill": "Designed caching for a service",
            "rationale": "A service cache was designed and tested.",
            "citations": [citation],
        }
    ]
    raw_draft = UnderstandingDraft.model_validate(data)
    normalized = normalize_model_draft(raw_draft, load_evaluation_rubric())
    review = SupportReview.model_validate(
        {
            "checks": [
                {
                    "target_id": item.id,
                    "verdict": "supported",
                    "explanation": "The model accepted the proposal.",
                }
                for item in [
                    *normalized.claims,
                    *normalized.judgments,
                    *normalized.competencies,
                ]
            ]
        }
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=text)],
        RecordedClient(RecordedResponses(draft=raw_draft, review=review)),
        taxonomy_version="test",
        competency_catalog={"distributed_systems": "Distributed systems"},
    )
    assert result.supported_competency_ids == ["distributed"]
    check = next(
        item for item in result.support_review.checks if item.target_id == "distributed"
    )
    assert check.verdict == "supported"


def test_normalization_corrects_unambiguous_third_party_attribution() -> None:
    text = "My supervisor designed the threat model and selected the security controls."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text, attribution="student", citations=[citation]
    )
    data["judgments"] = [
        {
            **item,
            "citations": [citation],
        }
        for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "other"
    assert {item.label for item in draft.judgments} == {"unknown"}


def test_normalization_preserves_student_contribution_with_supervisor_context() -> None:
    text = "My supervisor asked me to design the threat model."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text, attribution="student", citations=[citation]
    )
    data["judgments"] = [
        {
            **item,
            "citations": [citation],
        }
        for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "student"


def test_our_paper_does_not_erase_student_presentation_attribution() -> None:
    text = "Presented our paper at the International Conference on Emerging Ideas."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text,
        category="publication",
        attribution="student",
        citations=[citation],
    )
    data["judgments"] = [
        {**item, "citations": [citation]} for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "student"


def test_our_paper_corrects_team_attribution_for_student_presentation() -> None:
    text = "Presented our paper at the International Conference on Emerging Ideas."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text,
        category="publication",
        attribution="team",
        citations=[citation],
    )
    data["judgments"] = [
        {**item, "citations": [citation]} for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "student"


def test_explicitly_unidentified_contribution_normalizes_to_unknown() -> None:
    text = "The source does not identify my contribution to the paper."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(statement=text, citations=[citation])
    data["judgments"] = [
        {**item, "citations": [citation]} for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "unknown"


def test_normalization_preserves_explicit_uncatalogued_workflow_skill() -> None:
    text = (
        "I mapped the clinic's referral workflow, interviewed five coordinators, "
        "and proposed a revised handoff checklist."
    )
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(statement=text, citations=[citation])
    data["judgments"] = [
        {**item, "citations": [citation]} for item in data["judgments"]
    ]
    data["judgments"][0]["label"] = "shared"
    data["competencies"] = [
        {
            "id": f"null-{index}",
            "claim_id": "c1",
            "competency_id": None,
            "observed_skill": skill,
            "rationale": "The model split one workflow activity.",
            "citations": [citation],
        }
        for index, skill in enumerate(
            ["workflow mapping", "stakeholder interviews", "checklist proposal"]
        )
    ]
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert len(draft.competencies) == 1
    skill = draft.competencies[0]
    assert skill.competency_id is None
    assert skill.observed_skill == "Mapped a workflow and proposed a revised checklist"
    by_dimension = {item.dimension: item.label for item in draft.judgments}
    assert by_dimension["ownership"] == "unknown"
    assert by_dimension["depth"] == "designed"


def test_publication_metadata_is_team_scoped_and_does_not_inflate_work_labels() -> None:
    text = "The journal reports that our article completed external peer review."
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(
        statement=text,
        category="publication",
        attribution="student",
        citations=[citation],
    )
    labels = {
        "ownership": "shared",
        "depth": "applied",
        "evaluation": "externally_reviewed",
        "impact": "reported",
    }
    data["judgments"] = [
        {
            **item,
            "label": labels[item["dimension"]],
            "citations": [citation],
        }
        for item in data["judgments"]
    ]
    data["competencies"] = []
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert draft.claims[0].attribution == "team"
    by_dimension = {item.dimension: item.label for item in draft.judgments}
    assert by_dimension == {
        "ownership": "unknown",
        "depth": "unknown",
        "evaluation": "externally_reviewed",
        "impact": "unknown",
    }


@pytest.mark.parametrize(
    ("text", "label", "expected_label", "expected_verdict"),
    [
        ("Spearheaded data migration activities.", "led", "unknown", "supported"),
        ("I led the data migration team.", "led", "led", "supported"),
        ("I independently designed the migration plan.", "led", "led", "supported"),
    ],
)
def test_led_requires_explicit_direction_or_independent_ownership(
    text: str, label: str, expected_label: str, expected_verdict: str
) -> None:
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(statement=text, citations=[citation])
    data["judgments"] = [
        {
            "id": "ownership",
            "claim_id": "c1",
            "dimension": "ownership",
            "label": label,
            "rationale": "Proposed ownership.",
            "citations": [citation],
        }
    ]
    data["competencies"] = []
    raw_draft = UnderstandingDraft.model_validate(data)
    normalized = normalize_model_draft(raw_draft, load_evaluation_rubric())
    normalized_ownership = next(
        item for item in normalized.judgments if item.id == "ownership"
    )
    assert normalized_ownership.label == expected_label
    review = SupportReview.model_validate(
        {
            "checks": [
                {
                    "target_id": item.id,
                    "verdict": "supported",
                    "explanation": "The model accepted the proposal.",
                }
                for item in [*normalized.claims, *normalized.judgments]
            ]
        }
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=text)],
        RecordedClient(RecordedResponses(draft=raw_draft, review=review)),
        taxonomy_version="test",
        competency_catalog={},
    )
    check = next(
        item for item in result.support_review.checks if item.target_id == "ownership"
    )
    assert check.verdict == expected_verdict


@pytest.mark.parametrize(
    ("text", "competency_id"),
    [
        (
            "Triaged findings, reproduced issues, and verified remediation by "
            "rescanning after fixes.",
            "security",
        ),
        (
            "I defined triage rules using exploitability and asset criticality.",
            "risk",
        ),
        (
            "Reduced API errors after adding input validation.",
            "programming",
        ),
        (
            "I created a codebook, coded all interview transcripts, and revised "
            "themes after comparing a sample with a second coder.",
            "qualitative_research",
        ),
    ],
)
def test_explicit_bounded_activity_survives_deterministic_competency_guards(
    text: str, competency_id: str
) -> None:
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(statement=text, citations=[citation])
    data["judgments"] = []
    data["competencies"] = [
        {
            "id": "skill",
            "claim_id": "c1",
            "competency_id": competency_id,
            "observed_skill": "Explicit bounded activity",
            "rationale": "The cited activity directly demonstrates the skill.",
            "citations": [citation],
        }
    ]
    raw_draft = UnderstandingDraft.model_validate(data)
    normalized = normalize_model_draft(raw_draft, load_evaluation_rubric())
    review = SupportReview.model_validate(
        {
            "checks": [
                {
                    "target_id": item.id,
                    "verdict": "supported",
                    "explanation": "The model accepted the proposal.",
                }
                for item in [
                    *normalized.claims,
                    *normalized.judgments,
                    *normalized.competencies,
                ]
            ]
        }
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=text)],
        RecordedClient(RecordedResponses(draft=raw_draft, review=review)),
        taxonomy_version="test",
        competency_catalog={competency_id: competency_id},
    )
    assert result.supported_competency_ids == ["skill"]


@pytest.mark.parametrize(
    ("text", "competency_id"),
    [
        (
            "I selected beam and column sizes against drift and strength limits.",
            "engineering_simulation",
        ),
        (
            "I compared simulation traces before and after the controller fix.",
            "engineering_simulation",
        ),
        (
            "I defined boundary conditions for a bracket model and compared "
            "predicted strain with a load test.",
            "structural_analysis",
        ),
        (
            "I used stratified cross-validation to compare logistic regression "
            "with gradient boosting.",
            "statistics",
        ),
        (
            "I designed a survey instrument and led the analysis.",
            "qualitative_research",
        ),
    ],
)
def test_adjacent_engineering_activity_does_not_create_unstated_competency(
    text: str, competency_id: str
) -> None:
    data = example()
    citation = {"document_id": "document-1", "quote": text}
    data["claims"][0].update(statement=text, citations=[citation])
    data["judgments"] = []
    data["competencies"] = [
        {
            "id": "skill",
            "claim_id": "c1",
            "competency_id": competency_id,
            "observed_skill": "Adjacent engineering skill",
            "rationale": "The model inferred an adjacent competency.",
            "citations": [citation],
        }
    ]
    raw_draft = UnderstandingDraft.model_validate(data)
    normalized = normalize_model_draft(raw_draft, load_evaluation_rubric())
    review = SupportReview.model_validate(
        {
            "checks": [
                {
                    "target_id": item.id,
                    "verdict": "supported",
                    "explanation": "The model accepted the proposal.",
                }
                for item in [
                    *normalized.claims,
                    *normalized.judgments,
                    *normalized.competencies,
                ]
            ]
        }
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text=text)],
        RecordedClient(RecordedResponses(draft=raw_draft, review=review)),
        taxonomy_version="test",
        competency_catalog={competency_id: competency_id},
    )
    assert "skill" not in result.supported_competency_ids
    check = next(
        item for item in result.support_review.checks if item.target_id == "skill"
    )
    assert check.verdict == "unsupported"


def test_model_normalization_does_not_cap_positive_cross_domain_skills() -> None:
    data = example()
    data["competencies"] = [
        {
            **data["competencies"][0],
            "id": f"skill-{index}",
            "observed_skill": f"demonstrated method {index}",
        }
        for index in range(24)
    ]
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    assert len(draft.competencies) == 24


def test_model_normalization_repairs_nonclaim_id_collisions() -> None:
    data = example()
    data["competencies"][0]["id"] = "c1"
    data["contexts"] = [
        {
            "id": "c1",
            "claim_id": "c1",
            "kind": "concept",
            "label": "sensor comparison",
            "rationale": "The source describes the concept.",
            "citations": data["claims"][0]["citations"],
        }
    ]
    draft = normalize_model_draft(parse(data), load_evaluation_rubric())
    all_ids = [
        item.id
        for item in [
            *draft.claims,
            *draft.judgments,
            *draft.competencies,
            *draft.contexts,
        ]
    ]
    assert len(all_ids) == len(set(all_ids))
    assert draft.competencies[0].id.startswith("s_c1")
    assert draft.contexts[0].id.startswith("t_c1")


def test_real_cli_offline_and_no_overwrite(tmp_path: Path) -> None:
    source = tmp_path / "student.txt"
    source.write_text(TEXT, encoding="utf-8")
    recorded = tmp_path / "responses.json"
    data = example()
    recorded.write_text(
        json.dumps({"draft": data, "review": review_for(data)}), encoding="utf-8"
    )
    output = tmp_path / "result.json"
    executable = Path(sys.executable).with_name(
        "unihive.exe" if os.name == "nt" else "unihive"
    )
    command = [
        str(executable),
        "analyze",
        "--input",
        str(source),
        "--recorded-responses",
        str(recorded),
        "--output",
        str(output),
    ]
    first = subprocess.run(
        command, capture_output=True, text=True, timeout=30, cwd=tmp_path
    )
    assert first.returncode == 0, first.stderr
    result = json.loads(output.read_text("utf-8"))
    assert result["supported_judgment_ids"] == ["j1", "j2"]
    assert result["audit"]["provider"] == "recorded-offline"
    second = subprocess.run(
        command, capture_output=True, text=True, timeout=30, cwd=tmp_path
    )
    assert second.returncode == 2
    assert "already exists" in second.stderr
    assert source.read_text("utf-8") == TEXT


def test_multiple_grading_scales_preserved_and_conversion_rejected() -> None:
    data = example()
    first = "Example College, BSc, GPA 8.2/10."
    second = "Sample Institute, MSc, GPA 3.6/4.0."
    data["claims"] = []
    data["judgments"] = []
    data["competencies"] = []
    for index, text in enumerate([first, second]):
        claim_id = f"a{index}"
        citations = [{"document_id": "document-1", "quote": text}]
        data["claims"].append(
            {
                "id": claim_id,
                "category": "education",
                "statement": text,
                "citations": citations,
                "duplicate_of": None,
            }
        )
        for dimension in load_evaluation_rubric().dimensions:
            data["judgments"].append(
                {
                    "id": claim_id + dimension.id,
                    "claim_id": claim_id,
                    "dimension": dimension.id,
                    "label": "unknown",
                    "rationale": "Degree alone does not establish work quality.",
                    "citations": citations,
                }
            )
    data["academics"] = [
        {
            "claim_id": "a0",
            "institution": "Example College",
            "qualification": "BSc",
            "grade": "8.2",
            "grade_scale": "10",
        },
        {
            "claim_id": "a1",
            "institution": "Sample Institute",
            "qualification": "MSc",
            "grade": "3.6",
            "grade_scale": "4.0",
        },
    ]
    documents = [SourceDocument(id="document-1", text=first + "\n" + second)]
    validate_draft(parse(data), documents, load_evaluation_rubric(), {})
    data["academics"][0]["grade"] = "3.28"
    with pytest.raises(ValueError, match="preserve"):
        validate_draft(parse(data), documents, load_evaluation_rubric(), {})


def test_duplicate_description_retains_source_without_extra_judgments() -> None:
    data = example()
    duplicate = dict(data["claims"][0], id="c2", duplicate_of="c1")
    data["claims"].append(duplicate)
    validate(data)
    claims, judgments, _ = supported_ids(parse(data), SupportReview(**review_for(data)))
    assert claims == ["c1"]
    assert judgments == ["j1", "j2"]
    data["judgments"].append(dict(data["judgments"][1], id="j_dup", claim_id="c2"))
    validate(data)
    assert (
        "j_dup" not in supported_ids(parse(data), SupportReview(**review_for(data)))[1]
    )


def test_missing_dimensions_become_explicit_unknown_never_positive():
    data = example()
    data["judgments"] = []
    draft = complete_unknown_dimensions(parse(data), load_evaluation_rubric())
    assert len(draft.judgments) == 4
    assert {item.label for item in draft.judgments} == {"unknown"}
    validate_draft(
        draft,
        [SourceDocument(id="document-1", text=TEXT)],
        load_evaluation_rubric(),
        {},
    )
    reviewed = review_for(draft.model_dump(mode="json"))
    assert supported_ids(draft, SupportReview(**reviewed))[1] == []


def test_empty_interpretation_skips_review_and_asks_for_evidence():
    data = {key: [] for key in example()}
    data["unassessed"] = ["Skills are listed without supporting activities."]
    client = RecordedClient(
        RecordedResponses(
            draft=parse(data),
            review=SupportReview(checks=[]),
        )
    )
    result = analyze_documents(
        [SourceDocument(id="document-1", text="Skills: Python, leadership")],
        client,
        taxonomy_version="test",
        competency_catalog={},
    )
    assert result.supported_claim_ids == []
    assert len(result.audit.response_ids) == 1
    assert result.audit.review_response_sha256 is None
    assert result.questions[0].claim_id is None
    assert next(client._responses).checks == []  # No unnecessary review call.


def test_incomplete_education_gets_unknown_record_and_clarification():
    data = example()
    data["claims"][0]["category"] = "education"
    draft = complete_unknown_dimensions(parse(data), load_evaluation_rubric())
    validate_draft(
        draft,
        [SourceDocument(id="document-1", text=TEXT)],
        load_evaluation_rubric(),
        {},
    )
    academic = draft.academics[0]
    assert academic.claim_id == "c1"
    assert academic.grade is None and academic.grade_scale is None
    assert academic.qualification is None and academic.institution is None
    assert "did not extract" in draft.questions[0].reason


@pytest.mark.parametrize("attribution", ["other", "team", "unknown"])
def test_other_peoples_work_cannot_grant_student_judgments(attribution):
    data = example()
    data["claims"][0]["attribution"] = attribution
    claims, judgments, competencies = supported_ids(
        parse(data),
        SupportReview(**review_for(data)),
    )
    assert claims == ["c1"]  # Context is preserved, not credited to the student.
    assert judgments == [] and competencies == []


def test_reviewer_detected_duplicates_are_not_counted_twice():
    data = example()
    data["claims"].append(dict(data["claims"][0], id="c2"))
    for item in list(data["judgments"]):
        data["judgments"].append(dict(item, id=item["id"] + "b", claim_id="c2"))
    review = review_for(data)
    review["duplicate_groups"] = [
        {
            "canonical_claim_id": "c1",
            "duplicate_claim_ids": ["c2"],
            "explanation": "Same deliverable repeated under internship.",
        }
    ]
    claims, judgments, _ = supported_ids(parse(data), SupportReview(**review))
    assert claims == ["c1"]
    assert judgments == ["j1", "j2"]


@pytest.mark.parametrize("duplicates", [["c1"], ["missing"], ["c2", "c2"]])
def test_invalid_duplicate_groups_are_rejected(duplicates):
    data = example()
    data["claims"].append(dict(data["claims"][0], id="c2"))
    review = review_for(data)
    review["duplicate_groups"] = [
        {
            "canonical_claim_id": "c1",
            "duplicate_claim_ids": duplicates,
            "explanation": "Invalid group",
        }
    ]
    with pytest.raises(ValueError, match="Duplicate groups"):
        supported_ids(parse(data), SupportReview(**review))
