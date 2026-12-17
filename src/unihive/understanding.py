"""Generic, source-linked evidence contracts (Build Spec sections 4 and 5.1).

These are proposed qualitative judgments, not competency levels or admissions
scores. Keeping them separate prevents unreviewed LLM labels entering arithmetic.
"""

from __future__ import annotations

import json
import re
from enum import StrEnum
from hashlib import sha256
from pathlib import Path
from typing import Annotated, Literal

import yaml
from pydantic import Field, model_validator

from unihive.models import CoreModel
from unihive.resources import DATA_ROOT

Text = Annotated[str, Field(min_length=1)]


class SourceDocument(CoreModel):
    id: Text
    text: Text


class Citation(CoreModel):
    document_id: Text
    quote: Text


class EvidenceCategory(StrEnum):
    PROJECT = "project"
    WORK = "work"
    RESEARCH = "research"
    PUBLICATION = "publication"
    COURSEWORK = "coursework"
    EDUCATION = "education"
    ACTIVITY = "activity"
    OTHER = "other"


class ClaimAttribution(StrEnum):
    STUDENT = "student"
    TEAM = "team"
    OTHER = "other"
    UNKNOWN = "unknown"


class ClaimPresence(StrEnum):
    REPORTED_PRESENT = "reported_present"
    REPORTED_ABSENT = "reported_absent"
    UNKNOWN = "unknown"


class SourcedClaim(CoreModel):
    id: Text
    category: EvidenceCategory
    statement: Text
    attribution: ClaimAttribution = ClaimAttribution.UNKNOWN
    presence: ClaimPresence = ClaimPresence.REPORTED_PRESENT
    citations: Annotated[list[Citation], Field(min_length=1)]
    # Repeated descriptions retain provenance but do not become new achievements.
    duplicate_of: str | None


class AcademicRecord(CoreModel):
    claim_id: Text = Field(description="ID of an existing education claim in claims")
    institution: str | None
    qualification: str | None
    grade: str | None = Field(
        description="Original grade only: for GPA 8.2/10 use 8.2; never convert"
    )
    grade_scale: str | None = Field(
        description="Explicit grading maximum/system: for GPA 8.2/10 use 10"
    )
    # No conversion, prestige adjustment, or selection of a "best" GPA.


class Judgment(CoreModel):
    id: Text
    claim_id: Text
    dimension: Text
    label: Text
    rationale: Text
    citations: Annotated[list[Citation], Field(min_length=1)]


class CompetencySuggestion(CoreModel):
    id: Text
    claim_id: Text
    competency_id: str | None
    observed_skill: Text
    rationale: Text
    citations: Annotated[list[Citation], Field(min_length=1)]


class ContextKind(StrEnum):
    TOOL = "tool"
    DOMAIN = "domain"
    CONCEPT = "concept"


class RecognizedContext(CoreModel):
    """Cited terminology only; never a demonstrated skill or scoring input."""

    id: Text
    claim_id: Text
    kind: ContextKind
    label: Text
    rationale: Text
    citations: Annotated[list[Citation], Field(min_length=1)]


class Clarification(CoreModel):
    claim_id: str | None
    question: Text
    reason: Text


class UnderstandingDraft(CoreModel):
    claims: list[SourcedClaim]
    academics: list[AcademicRecord]
    judgments: list[Judgment]
    competencies: list[CompetencySuggestion]
    contexts: list[RecognizedContext] = Field(default_factory=list)
    questions: list[Clarification]
    unassessed: list[str]


class SupportVerdict(StrEnum):
    SUPPORTED = "supported"
    UNSUPPORTED = "unsupported"
    UNCERTAIN = "uncertain"


class SupportCheck(CoreModel):
    target_id: Text
    verdict: SupportVerdict
    explanation: Text


class DuplicateGroup(CoreModel):
    canonical_claim_id: Text
    duplicate_claim_ids: Annotated[list[Text], Field(min_length=1)]
    explanation: Text


class SupportReview(CoreModel):
    checks: list[SupportCheck]
    duplicate_groups: list[DuplicateGroup] = Field(default_factory=list)


class RubricDimension(CoreModel):
    id: Text
    description: Text
    labels: dict[str, str]


class EvaluationRubric(CoreModel):
    version: Text
    provisional: Literal[True]
    validated_by: None
    source: None
    dimensions: list[RubricDimension]
    category_guidance: dict[EvidenceCategory, str]

    @model_validator(mode="after")
    def validate_dimensions(self) -> EvaluationRubric:
        ids = [dimension.id for dimension in self.dimensions]
        if not ids or len(set(ids)) != len(ids):
            raise ValueError("Rubric dimensions must be nonempty and unique")
        if any("unknown" not in dimension.labels for dimension in self.dimensions):
            raise ValueError("Every dimension must support unknown")
        if set(self.category_guidance) != set(EvidenceCategory):
            raise ValueError("Every evidence category needs rubric guidance")
        return self


class UnderstandingAudit(CoreModel):
    provider: Text
    model: Text
    completion_models: list[str]
    response_ids: list[str]
    prompt_version: Text
    prompt_sha256: Text
    rubric_sha256: Text
    rubric_snapshot: EvaluationRubric
    taxonomy_version: Text
    competency_catalog: dict[str, str]
    source_sha256: dict[str, str]
    draft_response_sha256: Text
    review_response_sha256: Text | None


class UnderstandingResult(CoreModel):
    response_version: Literal["understanding-v2", "understanding-v3"] = (
        "understanding-v2"
    )
    requires_confirmation: Literal[True] = True
    scoring_enabled: Literal[False] = False
    # Full sources make the interpretation reviewable, even when a file changes.
    documents: list[SourceDocument]
    draft: UnderstandingDraft
    support_review: SupportReview
    supported_claim_ids: list[str]
    supported_judgment_ids: list[str]
    supported_competency_ids: list[str]
    supported_context_ids: list[str] = Field(default_factory=list)
    questions: list[Clarification]
    limitations: list[str]
    audit: UnderstandingAudit

    @model_validator(mode="after")
    def validate_version(self) -> UnderstandingResult:
        if self.response_version == "understanding-v3":
            require_explicit_presence(self.draft)
        if self.response_version == "understanding-v2" and (
            self.draft.contexts
            or self.supported_context_ids
            or any(
                claim.presence != ClaimPresence.REPORTED_PRESENT
                for claim in self.draft.claims
            )
        ):
            raise ValueError("Typed presence and context require understanding-v3")
        return self


def require_explicit_presence(draft: UnderstandingDraft) -> None:
    """Legacy defaults are for old receipts, never omissions in new model output."""
    if any("presence" not in claim.model_fields_set for claim in draft.claims):
        raise ValueError("New interpretations must explicitly state claim presence")


def fingerprint(text: str) -> str:
    return sha256(text.encode("utf-8")).hexdigest()


def load_evaluation_rubric() -> EvaluationRubric:
    path: Path = DATA_ROOT / "taxonomy" / "evaluation_rubric.yaml"
    return EvaluationRubric.model_validate(yaml.safe_load(path.read_text("utf-8")))


def complete_unknown_dimensions(
    draft: UnderstandingDraft, rubric: EvaluationRubric
) -> UnderstandingDraft:
    """Expose omitted dimensions as unknown; never infer a positive judgment.

    This normalization is recorded in the rationale and reviewed like all other
    judgments. A small model need not repeat every unknown field perfectly.
    """
    pairs = {(item.claim_id, item.dimension) for item in draft.judgments}
    ids = (
        {item.id for item in draft.claims}
        | {item.id for item in draft.judgments}
        | {item.id for item in draft.competencies}
        | {item.id for item in draft.contexts}
    )
    judgments = list(draft.judgments)
    for claim in draft.claims:
        if claim.duplicate_of is not None:
            continue
        for dimension in rubric.dimensions:
            if (claim.id, dimension.id) in pairs:
                continue
            identifier = f"unassessed_{claim.id}_{dimension.id}"
            while identifier in ids:
                identifier += "_"
            ids.add(identifier)
            judgments.append(
                Judgment(
                    id=identifier,
                    claim_id=claim.id,
                    dimension=dimension.id,
                    label="unknown",
                    rationale="The model did not assess this dimension.",
                    citations=claim.citations,
                )
            )
    academics = list(draft.academics)
    recorded_ids = {record.claim_id for record in academics}
    questions = list(draft.questions)
    for claim in draft.claims:
        if (
            claim.category == EvidenceCategory.EDUCATION
            and claim.duplicate_of is None
            and claim.id not in recorded_ids
        ):
            academics.append(
                AcademicRecord(
                    claim_id=claim.id,
                    institution=None,
                    qualification=None,
                    grade=None,
                    grade_scale=None,
                )
            )
            questions.append(
                Clarification(
                    claim_id=claim.id,
                    question="Which school, qualification and grading scale apply?",
                    reason="The model did not extract an academic record here.",
                )
            )
    return draft.model_copy(
        update={
            "judgments": judgments,
            "academics": academics,
            "questions": questions,
        }
    )


_NEGATIVE_SKILL_PATTERNS = (
    re.compile(r"\b(?:absent|absence|unrelated|unsupported)\b", re.IGNORECASE),
    re.compile(
        r"\b(?:not|never)\s+(?:demonstrated|evidenced|supported|related)\b",
        re.IGNORECASE,
    ),
    re.compile(
        r"\bno\s+(?:evidence|demonstration|support)\s+(?:of|for)\b",
        re.IGNORECASE,
    ),
    re.compile(r"\bcompetency\s+is\s+not\s+evidenced\b", re.IGNORECASE),
)
_EMPTY_SKILL_LABELS = {"null", "none", "n/a", "na", "unknown"}


def _is_negative_competency_suggestion(item: CompetencySuggestion) -> bool:
    observed = item.observed_skill.strip().casefold()
    if observed in _EMPTY_SKILL_LABELS:
        return True
    text = f"{item.observed_skill}\n{item.rationale}"
    return any(pattern.search(text) for pattern in _NEGATIVE_SKILL_PATTERNS)


_THIRD_PARTY_SUBJECT = re.compile(
    r"\b(?:my|the|our)\s+(?:supervisor|advisor|manager|professor|instructor|"
    r"mentor|teammate|colleague|team lead|principal investigator|pi)\b",
    re.IGNORECASE,
)
_FIRST_PERSON_CONTRIBUTION = re.compile(r"\b(?:i|we|me)\b", re.IGNORECASE)
_EXPLICIT_LEADERSHIP = re.compile(
    r"\b(?:led\b|directed\b|served as (?:the )?project lead\b|project lead\b|"
    r"owned (?:the )?(?:design|implementation|deliverable|project|work)\b|"
    r"independently\b|solely\b)",
    re.IGNORECASE,
)
_VAGUE_ACTION = re.compile(
    r"^(?:i\s+)?(?:spearheaded|managed|handled|worked on|participated in|supported)\s+"
    r"(?:[\w-]+\s+){0,4}(?:activities|activity|efforts?|work|tasks?)\.?$",
    re.IGNORECASE,
)
_EXPLICIT_COLLABORATION = re.compile(
    r"\b(?:team|teammate|collaborat|jointly|together|with (?:a|my|the)\s+"
    r"(?:colleague|partner|peer)|our (?:team|group))\b",
    re.IGNORECASE,
)
_EXPLICIT_EVALUATION = re.compile(
    r"\b(?:test(?:ed|ing)?|check(?:ed|ing)?|review(?:ed)?|assess(?:ed|ment)?|"
    r"evaluat(?:ed|ion)|compar(?:e|ed|ing|ison)|baseline|control|"
    r"validat(?:ed|ion)|cross-validation|"
    r"peer review|external review)\b",
    re.IGNORECASE,
)
_WORKFLOW_CHECKLIST = re.compile(
    r"\bmapped\b.{0,80}\bworkflow\b.{0,160}\bproposed\b.{0,80}\bchecklist\b",
    re.IGNORECASE,
)
_SURVEY_INSTRUMENT_DESIGN = re.compile(
    r"\bdesigned\b.{0,40}\bsurvey instrument\b", re.IGNORECASE
)


def _normalize_third_party_attribution(claim: SourcedClaim) -> SourcedClaim:
    """Correct a narrow, high-confidence third-party subject error.

    A third-party noun is not enough when the same passage also describes the
    applicant's contribution (for example, "my supervisor asked me to design").
    """
    evidence = "\n".join(citation.quote for citation in claim.citations)
    if re.search(
        r"^(?:i\s+)?present(?:ed|ing)?\s+(?:our|the)\s+(?:paper|work)\b",
        claim.statement,
        re.I,
    ):
        # The possessive describes authorship of the paper, while the resume-style
        # verb still attributes the act of presenting to the applicant.
        return claim.model_copy(update={"attribution": ClaimAttribution.STUDENT})
    if re.search(r"\bdoes not identify my contribution\b", claim.statement, re.I):
        return claim.model_copy(update={"attribution": ClaimAttribution.UNKNOWN})
    if (
        claim.attribution == ClaimAttribution.STUDENT
        and _THIRD_PARTY_SUBJECT.search(evidence)
        and not _FIRST_PERSON_CONTRIBUTION.search(evidence)
    ):
        return claim.model_copy(update={"attribution": ClaimAttribution.OTHER})
    if (
        claim.attribution == ClaimAttribution.STUDENT
        and claim.category == EvidenceCategory.PUBLICATION
        and re.search(
            r"\b(?:journal reports?.{0,80}our (?:article|paper)|"
            r"our (?:article|paper).{0,80}(?:peer review|accepted|published))\b",
            claim.statement,
            re.I,
        )
        and not re.search(
            r"\bmy\s+(?:article|paper|publication)\b", claim.statement, re.I
        )
    ):
        return claim.model_copy(update={"attribution": ClaimAttribution.TEAM})
    return claim


def normalize_model_draft(
    draft: UnderstandingDraft, rubric: EvaluationRubric
) -> UnderstandingDraft:
    """Fail closed on recoverable small-model structural mistakes.

    Invalid or competing positive judgments are removed so the existing unknown
    completion can expose them without selecting a winner. Academic records for
    non-education claims and negative competency checklists are not evidence.
    The returned draft still passes the same strict provenance validation.
    """
    dimensions = {dimension.id: dimension for dimension in rubric.dimensions}
    normalized_claims = [
        _normalize_third_party_attribution(claim) for claim in draft.claims
    ]
    valid_judgments = [
        item
        for item in draft.judgments
        if (dimension := dimensions.get(item.dimension)) is not None
        and item.label in dimension.labels
    ]
    pair_counts: dict[tuple[str, str], int] = {}
    for item in valid_judgments:
        pair = (item.claim_id, item.dimension)
        pair_counts[pair] = pair_counts.get(pair, 0) + 1
    valid_judgments = [
        item
        for item in valid_judgments
        if pair_counts[(item.claim_id, item.dimension)] == 1
    ]

    claims = {claim.id: claim for claim in normalized_claims}
    normalized_judgments: list[Judgment] = []
    for item in valid_judgments:
        claim = claims.get(item.claim_id)
        label = item.label
        rationale = item.rationale
        if claim is not None:
            if claim.attribution == ClaimAttribution.OTHER and label != "unknown":
                label = "unknown"
                rationale = "The cited work belongs to another person."
            elif (
                item.dimension == "ownership"
                and label == "led"
                and not _EXPLICIT_LEADERSHIP.search(claim.statement)
            ):
                label = "unknown"
                rationale = (
                    "The source does not explicitly establish direction or "
                    "independent ownership."
                )
            elif (
                item.dimension == "ownership"
                and label == "shared"
                and not _EXPLICIT_COLLABORATION.search(claim.statement)
            ):
                label = "unknown"
                rationale = (
                    "A personal action in an organizational setting does not by "
                    "itself establish collaborative ownership."
                )
            elif (
                item.dimension == "depth"
                and label != "unknown"
                and _VAGUE_ACTION.fullmatch(claim.statement.strip())
            ):
                label = "unknown"
                rationale = "A vague action verb does not describe a performed method."
            elif item.dimension == "depth" and (
                _WORKFLOW_CHECKLIST.search(claim.statement)
                or _SURVEY_INSTRUMENT_DESIGN.search(claim.statement)
            ):
                label = "designed"
                rationale = (
                    "The source explicitly describes designing an instrument or "
                    "proposing a revised workflow artifact."
                )
            elif (
                item.dimension == "evaluation"
                and label not in {"unknown", "externally_reviewed"}
                and not _EXPLICIT_EVALUATION.search(claim.statement)
            ):
                label = "unknown"
                rationale = "The source does not state a concrete evaluation method."
            elif (
                claim.category == EvidenceCategory.PUBLICATION
                and item.dimension in {"ownership", "depth", "impact"}
                and label != "unknown"
                and not re.search(r"\bI\b", claim.statement)
                and not re.search(
                    r"\b(?:investigat(?:ed|ing)|design(?:ed|ing)|analy[sz](?:ed|ing)|"
                    r"implement(?:ed|ing)|evaluat(?:ed|ing)|compar(?:ed|ing)|"
                    r"measur(?:ed|ing))\b",
                    claim.statement,
                    re.IGNORECASE,
                )
            ):
                label = "unknown"
                rationale = (
                    "Publication metadata does not establish the applicant's "
                    f"{item.dimension}."
                )
        normalized_judgments.append(
            item.model_copy(update={"label": label, "rationale": rationale})
        )
    valid_judgments = normalized_judgments
    judgment_pairs = {(item.claim_id, item.dimension) for item in valid_judgments}
    for claim in normalized_claims:
        if (
            _WORKFLOW_CHECKLIST.search(claim.statement)
            or _SURVEY_INSTRUMENT_DESIGN.search(claim.statement)
        ) and (claim.id, "depth") not in judgment_pairs:
            valid_judgments.append(
                Judgment(
                    id=f"normalized_{claim.id}_depth",
                    claim_id=claim.id,
                    dimension="depth",
                    label="designed",
                    rationale=(
                        "The source explicitly describes designing an instrument or "
                        "proposing a revised workflow artifact."
                    ),
                    citations=claim.citations,
                )
            )
    education_ids = {
        claim.id
        for claim in normalized_claims
        if claim.category == EvidenceCategory.EDUCATION and claim.duplicate_of is None
    }
    academic_counts: dict[str, int] = {}
    for record in draft.academics:
        academic_counts[record.claim_id] = academic_counts.get(record.claim_id, 0) + 1
    academics = [
        record
        for record in draft.academics
        if record.claim_id in education_ids
        and record.claim_id in claims
        and academic_counts[record.claim_id] == 1
    ]
    competencies = [
        item
        for item in draft.competencies
        if not _is_negative_competency_suggestion(item)
    ]
    for claim in normalized_claims:
        is_workflow = _WORKFLOW_CHECKLIST.search(claim.statement) is not None
        is_survey = _SURVEY_INSTRUMENT_DESIGN.search(claim.statement) is not None
        if (
            claim.attribution != ClaimAttribution.STUDENT
            or claim.presence != ClaimPresence.REPORTED_PRESENT
            or not (is_workflow or is_survey)
        ):
            continue
        existing_null_ids = [
            item.id
            for item in competencies
            if item.claim_id == claim.id and item.competency_id is None
        ]
        competencies = [
            item
            for item in competencies
            if not (item.claim_id == claim.id and item.competency_id is None)
        ]
        if is_workflow:
            competencies.append(
                CompetencySuggestion(
                    id=(
                        existing_null_ids[0]
                        if existing_null_ids
                        else f"workflow_skill_{claim.id}"
                    ),
                    claim_id=claim.id,
                    competency_id=None,
                    observed_skill="Mapped a workflow and proposed a revised checklist",
                    rationale=(
                        "The source explicitly describes workflow mapping and a "
                        "proposed checklist; no catalog node is suitable."
                    ),
                    citations=claim.citations,
                )
            )
        elif is_survey:
            competencies.append(
                CompetencySuggestion(
                    id=(
                        existing_null_ids[0]
                        if existing_null_ids
                        else f"survey_skill_{claim.id}"
                    ),
                    claim_id=claim.id,
                    competency_id=None,
                    observed_skill="Designed a survey instrument",
                    rationale=(
                        "The source explicitly describes survey-instrument design; "
                        "no catalog node is suitable."
                    ),
                    citations=claim.citations,
                )
            )
    used_ids = {claim.id for claim in normalized_claims}

    def unique_id(identifier: str, prefix: str) -> str:
        if identifier in used_ids:
            base = f"{prefix}_{identifier}"
            identifier = base
            suffix = 2
            while identifier in used_ids:
                identifier = f"{base}_{suffix}"
                suffix += 1
        used_ids.add(identifier)
        return identifier

    judgments = [
        item.model_copy(update={"id": unique_id(item.id, "j")})
        for item in valid_judgments
    ]
    competency_items = [
        item.model_copy(update={"id": unique_id(item.id, "s")}) for item in competencies
    ]
    contexts = [
        item.model_copy(update={"id": unique_id(item.id, "t")})
        for item in draft.contexts
    ]

    normalized = draft.model_copy(
        update={
            "claims": normalized_claims,
            "judgments": judgments,
            "academics": academics,
            "competencies": competency_items,
            "contexts": contexts,
        }
    )
    return complete_unknown_dimensions(normalized, rubric)


_PROGRAMMING_ACTION = re.compile(
    r"\b(?:wrote|coded|programmed|implemented|implementing|developed|build|built|"
    r"created|rewrote|scripted|added|adding)\b",
    re.IGNORECASE,
)
_PROGRAMMING_ARTIFACT = re.compile(
    r"\b(?:code|script|software|program|application|app|api|parser|pipeline|query|"
    r"sql|python|java|golang|go|rust|c\+\+|verilog|firmware|classifier|model|"
    r"solver|interface|component|dashboard|input validation|validation logic)\b",
    re.IGNORECASE,
)
_PROGRAMMING_SERVICE_ACTION = re.compile(
    r"\b(?:designed|implemented|developed|built|created)\s+(?:an?\s+|the\s+)?"
    r"(?:[\w-]+\s+){0,3}(?:service|system)\b|"
    r"\bused\s+sql\s+to\s+(?:analy\w*|quer\w*|transform\w*|aggregate\w*)\b",
    re.IGNORECASE,
)
_QUANTITATIVE_METHOD = re.compile(
    r"\b(?:quantitative analysis|statistical|statistics|regression|hypothesis|"
    r"confidence interval|anova|correlation|probability|standard deviation|"
    r"variance|mean|median|distribution|forecast(?:ing)?|optimization|"
    r"numerical analysis)\b",
    re.IGNORECASE,
)
_MEASUREMENT_WITHOUT_OUTCOME = re.compile(
    r"\b(?:compar(?:e|ed|ing|ison)|metric|latency|"
    r"memory|accuracy|reaction)\b|\b\d+(?:\.\d+)?\s*(?:%|ms|s|minutes?|"
    r"hours?|kb|mb|gb|kn|n)\b",
    re.IGNORECASE,
)
_OUTCOME = re.compile(
    r"\b(?:reduc(?:e|ed|tion)|improv(?:e|ed|ement)|increas(?:e|ed)|"
    r"decreas(?:e|ed)|faster|slower|easier|harder|lower|higher|less|more|saved|cut|"
    r"fell|rose|dropped|gained|eliminat(?:e|ed)|closed|resolved|prevented|"
    r"enabled|resulted|achieved|"
    r"measur(?:ed|ing).{0,80}\bover\s+(?:\w+|\d+)\s+runs?\b|"
    r"adopt(?:ed|ion)|deployed\s+to|used\s+by|satisf(?:y|ied)|compliant|"
    r"instead\s+of|from\s+\S+\s+to\s+\S+|f1|error\s+reduction)\b",
    re.IGNORECASE,
)
_DISTINCTIVE_COMPETENCY_EVIDENCE = {
    "networking": re.compile(
        r"\b(?:network(?:ing)?|protocol|packet|traffic|tcp|udp|router|switch|"
        r"routing|dns|dhcp|subnet|retransmission)\b",
        re.IGNORECASE,
    ),
    "operating_systems": re.compile(
        r"\b(?:operating system|kernel|system call|process schedul|virtual memory|"
        r"memory management|file system|filesystem|deadlock)\b",
        re.IGNORECASE,
    ),
    "cryptography": re.compile(
        r"\b(?:cryptograph|encrypt|decrypt|cipher|hash(?:ing|ed)?|digital signature|"
        r"key exchange|public key|private key)\b",
        re.IGNORECASE,
    ),
    "machine_learning": re.compile(
        r"\b(?:machine learning|neural network|classifiers?|classification|"
        r"regression model|trained? (?:a |the )?model|feature engineering|"
        r"cross-validation|inference|transformer)\b",
        re.IGNORECASE,
    ),
    "statistics": re.compile(
        r"\b(?:statistical|hypothesis test|confidence interval|anova|p[- ]?value|"
        r"significance test|standard deviation|variance|odds ratio|chi[- ]square)\b",
        re.IGNORECASE,
    ),
    "qualitative_research": re.compile(
        r"\b(?:qualitative|thematic coding|thematic analysis|interview coding|"
        r"focus groups?|ethnograph|content analysis|grounded theory|codebook|"
        r"coded (?:the |all )?(?:interview )?transcripts?|revised themes|"
        r"second coder)\b",
        re.IGNORECASE,
    ),
    "distributed_systems": re.compile(
        r"\b(?:distributed system|cluster|replica(?:tion|ted)?|shard(?:ing|ed)?|"
        r"consensus|leader election|fault toleran|failover|load balanc|"
        r"multiple (?:services|nodes)|microservices?|cache[- ]key|"
        r"cache invalidation|invalidation strategy)\b",
        re.IGNORECASE,
    ),
    "structural_analysis": re.compile(
        r"\b(?:structural|beams?|columns?|frames?|trusses?|drift|strength limit|"
        r"load combinations?|reactions?|member forces?|deflections?)\b|"
        r"\bmodel(?:ed|ing)\b.{0,60}\b(?:building|structure)\b",
        re.IGNORECASE,
    ),
    "engineering_simulation": re.compile(
        r"\b(?:ran|executed|built|constructed|implemented|interpreted)\b"
        r".{0,60}\b(?:simulation|model)\b|"
        r"\b(?:finite[- ]element|mesh[- ]convergence|numerical model|"
        r"physics-based model)\b|"
        r"\bcompar(?:ed|ing)\b.{0,40}\b(?:stress|thermal|dynamic) simulations?\b",
        re.IGNORECASE,
    ),
    "security": re.compile(
        r"\b(?:security|vulnerabilit(?:y|ies)|threat|attack|exploit|malicious|"
        r"incident|intrusion|suspicious|penetration test|authenticated scan|"
        r"access control|authentication|authorization|security control|"
        r"security-relevant indicator)\b|"
        r"\b(?:triag(?:e|ed|ing)|remediation)\b.{0,100}\brescan(?:ning|ned)?\b|"
        r"\brescan(?:ning|ned)?\b.{0,100}\b(?:remediation|fix(?:es|ed)?)\b",
        re.IGNORECASE,
    ),
    "policy_governance": re.compile(
        r"\b(?:policy|governance|regulat|compliance|audit requirement)\b",
        re.IGNORECASE,
    ),
    "risk": re.compile(
        r"\b(?:risk assessment|risk analysis|risk register|threat model|"
        r"risk mitigation|likelihood and impact|exploitability|asset criticality)\b",
        re.IGNORECASE,
    ),
}


def _deterministic_rejection(
    item: Judgment | CompetencySuggestion,
    claim: SourcedClaim | None = None,
) -> str | None:
    evidence = "\n".join(citation.quote for citation in item.citations)
    if isinstance(item, CompetencySuggestion):
        if _is_negative_competency_suggestion(item):
            return "A competency suggestion must describe demonstrated evidence."
        evidence_pattern = (
            _DISTINCTIVE_COMPETENCY_EVIDENCE.get(item.competency_id)
            if item.competency_id is not None
            else None
        )
        if evidence_pattern is not None and not evidence_pattern.search(evidence):
            return (
                f"{item.competency_id} requires explicit domain-specific evidence; "
                "an unrelated activity, generic service, comparison, metric, or "
                "tool context is not enough."
            )
        if item.competency_id == "programming" and not (
            (
                _PROGRAMMING_ACTION.search(evidence)
                and _PROGRAMMING_ARTIFACT.search(evidence)
            )
            or _PROGRAMMING_SERVICE_ACTION.search(evidence)
        ):
            return (
                "Programming requires an explicit programming action and artifact; "
                "comparison, deployment, measurement, or tool context alone is "
                "not enough."
            )
        if (
            item.competency_id == "quantitative_analysis"
            and not _QUANTITATIVE_METHOD.search(evidence)
        ):
            return (
                "Quantitative analysis requires an explicit quantitative method; "
                "a comparison, metric, or numeric measurement alone is not enough."
            )
    elif (
        item.dimension == "evaluation"
        and item.label == "externally_reviewed"
        and claim is not None
        and claim.category != EvidenceCategory.PUBLICATION
    ):
        return "External review of a publication does not review a separate work claim."
    elif (
        item.dimension == "ownership"
        and item.label == "led"
        and not _EXPLICIT_LEADERSHIP.search(
            claim.statement if claim is not None else evidence
        )
    ):
        return (
            "Led ownership requires explicit direction or independent ownership; "
            "an action verb such as spearheaded, designed, implemented, developed, "
            "built, or created is not enough by itself."
        )
    elif (
        item.dimension == "impact"
        and item.label != "unknown"
        and not _OUTCOME.search(claim.statement if claim is not None else evidence)
    ):
        return (
            "Impact requires a stated outcome; an action, publication status, test, "
            "comparison, or numeric measurement alone is only evidence context."
        )
    return None


def enforce_support_policies(
    draft: UnderstandingDraft, review: SupportReview
) -> SupportReview:
    """Apply narrow fail-closed evidence gates after semantic support review."""
    targets: dict[str, Judgment | CompetencySuggestion] = {}
    claims = {claim.id: claim for claim in draft.claims}
    for judgment in draft.judgments:
        targets[judgment.id] = judgment
    for suggestion in draft.competencies:
        targets[suggestion.id] = suggestion
    checks = []
    for check in review.checks:
        target = targets.get(check.target_id)
        rejection = (
            _deterministic_rejection(target, claims.get(target.claim_id))
            if target is not None
            else None
        )
        if rejection is not None and check.verdict == SupportVerdict.SUPPORTED:
            checks.append(
                check.model_copy(
                    update={
                        "verdict": SupportVerdict.UNSUPPORTED,
                        "explanation": rejection,
                    }
                )
            )
        else:
            checks.append(check)
    return review.model_copy(update={"checks": checks})


def validate_draft(
    draft: UnderstandingDraft,
    documents: list[SourceDocument],
    rubric: EvaluationRubric,
    competency_catalog: dict[str, str],
) -> None:
    """Validate references and exact provenance, not semantic truth."""
    sources = {document.id: document.text for document in documents}
    if len(sources) != len(documents) or not sources:
        raise ValueError("Source document IDs must be unique and nonempty")
    claims = {claim.id: claim for claim in draft.claims}
    all_ids = (
        [item.id for item in draft.claims]
        + [item.id for item in draft.judgments]
        + [item.id for item in draft.competencies]
        + [item.id for item in draft.contexts]
    )
    if len(set(all_ids)) != len(all_ids):
        raise ValueError(
            "All claim, judgment, competency and context IDs must be unique"
        )

    def check_citations(citations: list[Citation]) -> None:
        for citation in citations:
            if not citation.quote.strip() or citation.quote not in sources.get(
                citation.document_id, ""
            ):
                raise ValueError("Citation must be an exact nonblank source passage")

    dimensions = {dimension.id: dimension for dimension in rubric.dimensions}
    pairs: set[tuple[str, str]] = set()
    for claim in draft.claims:
        check_citations(claim.citations)
        if claim.duplicate_of is not None:
            original = claims.get(claim.duplicate_of)
            if original is None or original.id == claim.id or original.duplicate_of:
                raise ValueError("Duplicate must point to a distinct canonical claim")
    linked_items: list[Judgment | CompetencySuggestion | RecognizedContext] = [
        *draft.judgments,
        *draft.competencies,
        *draft.contexts,
    ]
    for item in linked_items:
        if item.claim_id not in claims:
            raise ValueError("Unknown claim reference")
        # Keep duplicate-linked proposals reviewable. supported_ids excludes them
        # from credit, so a redundant model judgment cannot double-count the work.
        check_citations(item.citations)
    for judgment in draft.judgments:
        dimension = dimensions.get(judgment.dimension)
        if dimension is None or judgment.label not in dimension.labels:
            raise ValueError("Judgment uses an unknown rubric dimension or label")
        pair = (judgment.claim_id, judgment.dimension)
        if pair in pairs:
            raise ValueError("Only one judgment per claim and dimension is allowed")
        pairs.add(pair)
    for claim in draft.claims:
        if claim.duplicate_of is None and {
            dimension for claim_id, dimension in pairs if claim_id == claim.id
        } != set(dimensions):
            raise ValueError("Every canonical claim needs every rubric dimension")
    for suggestion in draft.competencies:
        if (
            suggestion.competency_id is not None
            and suggestion.competency_id not in competency_catalog
        ):
            raise ValueError(
                "Unknown competency ID; retain observed skill with null ID"
            )
    academic_ids = [record.claim_id for record in draft.academics]
    if len(set(academic_ids)) != len(academic_ids):
        raise ValueError("Duplicate academic record")
    if set(academic_ids) != {
        claim.id
        for claim in draft.claims
        if claim.category == EvidenceCategory.EDUCATION and claim.duplicate_of is None
    }:
        raise ValueError("Each canonical education claim needs its own academic record")
    for academic in draft.academics:
        if academic.claim_id not in claims:
            raise ValueError("Unknown academic claim")
        claim = claims[academic.claim_id]
        if claim.category != EvidenceCategory.EDUCATION or claim.duplicate_of:
            raise ValueError("Academic record must reference canonical education")
        passages = "\n".join(citation.quote for citation in claim.citations)
        for value in (
            academic.institution,
            academic.qualification,
            academic.grade,
            academic.grade_scale,
        ):
            if value is not None and (not value.strip() or value not in passages):
                raise ValueError("Academic values must preserve cited source wording")
    for question in draft.questions:
        if question.claim_id is not None and question.claim_id not in claims:
            raise ValueError("Question references unknown claim")


def supported_ids(
    draft: UnderstandingDraft, review: SupportReview
) -> tuple[list[str], list[str], list[str]]:
    """Fail closed on missing reviews; suppress children of rejected claims."""
    expected = (
        {item.id for item in draft.claims}
        | {item.id for item in draft.judgments}
        | {item.id for item in draft.competencies}
        | {item.id for item in draft.contexts}
    )
    actual = [check.target_id for check in review.checks]
    if len(set(actual)) != len(actual) or set(actual) != expected:
        raise ValueError("Support review must cover each target exactly once")
    accepted = {
        check.target_id
        for check in review.checks
        if check.verdict == SupportVerdict.SUPPORTED
    }
    claim_map = {claim.id: claim for claim in draft.claims}
    grouped: set[str] = set()
    duplicate_ids: set[str] = set()
    for group in review.duplicate_groups:
        ids = [group.canonical_claim_id, *group.duplicate_claim_ids]
        if (
            len(set(ids)) != len(ids)
            or grouped.intersection(ids)
            or not set(ids).issubset(claim_map)
            or claim_map[group.canonical_claim_id].duplicate_of is not None
        ):
            raise ValueError("Duplicate groups must be disjoint valid claim references")
        grouped.update(ids)
        duplicate_ids.update(group.duplicate_claim_ids)
    claims = sorted(
        claim.id
        for claim in draft.claims
        if claim.id in accepted
        and claim.duplicate_of is None
        and claim.id not in duplicate_ids
    )
    judgments = sorted(
        item.id
        for item in draft.judgments
        if item.id in accepted
        and item.claim_id in claims
        and item.label != "unknown"
        and claim_map[item.claim_id].attribution == ClaimAttribution.STUDENT
        and claim_map[item.claim_id].presence == ClaimPresence.REPORTED_PRESENT
    )
    competencies = sorted(
        item.id
        for item in draft.competencies
        if item.id in accepted
        and item.claim_id in claims
        and claim_map[item.claim_id].attribution == ClaimAttribution.STUDENT
        and claim_map[item.claim_id].presence == ClaimPresence.REPORTED_PRESENT
    )
    return claims, judgments, competencies


def supported_context_ids(
    draft: UnderstandingDraft, review: SupportReview
) -> list[str]:
    """Retain reviewed context, including team context, without granting credit."""
    claims, _, _ = supported_ids(draft, review)
    accepted = {
        check.target_id
        for check in review.checks
        if check.verdict == SupportVerdict.SUPPORTED
    }
    return sorted(
        item.id
        for item in draft.contexts
        if item.id in accepted and item.claim_id in claims
    )


def canonical_json(value: CoreModel) -> str:
    data = value.model_dump(mode="json")
    if (
        isinstance(value, UnderstandingResult)
        and value.response_version == "understanding-v2"
    ):
        # Preserve historical receipt fingerprints when reading older results.
        data.pop("supported_context_ids", None)
        data["draft"].pop("contexts", None)
        for claim in data["draft"]["claims"]:
            claim.pop("presence", None)
    return json.dumps(data, sort_keys=True, ensure_ascii=False)
