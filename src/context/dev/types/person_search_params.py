# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import List, Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .._types import SequenceNotStr

__all__ = ["PersonSearchParams", "Semantic", "SemanticFilters", "Explicit"]


class Semantic(TypedDict, total=False):
    query: Required[str]
    """Plain-language description of the people to find.

    Up to 500 characters in `fast` mode and 5000 in `ultra` mode.
    """

    cursor: str
    """Cursor from the previous page's `next_cursor`.

    Omit for the first page. Send the same `query`, `mode`, and `filters` with it.
    """

    filters: SemanticFilters
    """Constraints every result must match, in addition to `query`."""

    mode: Literal["fast", "ultra"]
    """
    `fast` matches people on basic criteria such as role, location, or background;
    `ultra` runs a deeper search, checks every candidate against each criterion in
    your query, and adds a `match` score. Complex `ultra` searches can take up to 30
    seconds, so set your client timeout to match.
    """

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and request logs by them in the dashboard or with `GET /org/logs`.
    """

    type: Literal["semantic"]
    """Search from a plain-language description."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


class SemanticFilters(TypedDict, total=False):
    """Constraints every result must match, in addition to `query`."""

    countries: SequenceNotStr[str]
    """
    Only return people who live in these countries, as ISO 3166-1 alpha-2 codes such
    as `US`.
    """

    years_of_experience_max: int
    """Maximum years of professional experience."""

    years_of_experience_min: int
    """Minimum years of professional experience."""


class Explicit(TypedDict, total=False):
    type: Required[Literal["explicit"]]
    """Search with exact filters. Every result matches all of them."""

    cities: SequenceNotStr[str]
    """Cities people live in."""

    company_domains: SequenceNotStr[str]
    """Website domains of current employers to include, such as `stripe.com`."""

    countries: SequenceNotStr[str]
    """Countries people live in, as ISO 3166-1 alpha-2 codes such as `US`."""

    cursor: str
    """Cursor from the previous page's `next_cursor`.

    Omit for the first page. Send the same filters with it.
    """

    excluded_company_domains: SequenceNotStr[str]
    """Website domains of current employers to exclude."""

    functions: List[
        Literal[
            "accounting",
            "administrative",
            "advertising",
            "analyst",
            "art_creative",
            "business_development",
            "consulting",
            "customer_service",
            "design",
            "distribution",
            "education",
            "engineering",
            "finance",
            "general_business",
            "health_care_provider",
            "human_resources",
            "information_technology",
            "legal",
            "management",
            "manufacturing",
            "marketing",
            "other",
            "product_management",
            "production",
            "project_management",
            "public_relations",
            "purchasing",
            "quality_assurance",
            "research",
            "sales",
            "science",
            "strategy_planning",
            "supply_chain",
            "training",
            "writing_editing",
        ]
    ]
    """Job functions of the current role."""

    regions: SequenceNotStr[str]
    """States or provinces people live in, by full name, such as `California`."""

    seniorities: List[Literal["internship", "entry_level", "associate", "mid_senior_level", "director", "executive"]]
    """Seniority levels of the current role."""

    skills: SequenceNotStr[str]
    """Skills listed on the profile; any one matches."""

    tags: SequenceNotStr[str]
    """Labels for this request.

    Filter usage and request logs by them in the dashboard or with `GET /org/logs`.
    """

    titles: SequenceNotStr[str]
    """
    Current job titles; a title matches when it contains every word of any one entry
    (`vp sales` matches `VP of Sales, EMEA`).
    """

    years_of_experience_max: int
    """Maximum years of professional experience."""

    years_of_experience_min: int
    """Minimum years of professional experience."""

    zdr: Literal["enabled", "disabled"]
    """`enabled` turns on zero data retention.

    Returns 403 `ZDR_NOT_ENABLED` unless your organization has ZDR.
    """


PersonSearchParams: TypeAlias = Union[Semantic, Explicit]
