"""Public-Suffix-List domain helpers for reproducible grouping."""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path
from urllib.parse import urlsplit

import pandas as pd
import tldextract


PROJECT_ROOT = Path(__file__).resolve().parents[1]
PSL_PATH = PROJECT_ROOT / "data" / "reference" / "public_suffix_list_2026-12-05.dat"


@lru_cache(maxsize=2)
def _extractor(include_psl_private_domains: bool = False) -> tldextract.TLDExtract:
    """Use only the committed PSL snapshot; never fetch a changing list."""
    if not PSL_PATH.is_file():
        raise FileNotFoundError(f"Pinned Public Suffix List is missing: {PSL_PATH}")
    return tldextract.TLDExtract(
        cache_dir=None,
        suffix_list_urls=(PSL_PATH.as_uri(),),
        fallback_to_snapshot=False,
        include_psl_private_domains=include_psl_private_domains,
    )


def _text(value: object) -> str | None:
    if pd.isna(value):
        return None
    text = str(value).strip()
    return text or None


def registered_domain_from_url(
    value: object, *, include_psl_private_domains: bool = False
) -> str | None:
    """Return the PSL-derived registrable domain, or ``None`` if unresolved."""
    text = _text(value)
    if text is None:
        return None
    result = _extractor(include_psl_private_domains)(text)
    return result.registered_domain.lower().rstrip(".") or None


def is_public_suffix_value(value: object) -> bool:
    """Return whether a non-empty value is itself a PSL public suffix."""
    text = _text(value)
    if text is None:
        return False
    result = _extractor(False)(text)
    return bool(result.suffix) and not bool(result.domain)


def validated_domain_from_url(value: object) -> tuple[str | None, str]:
    """Return a stable grouping key and its resolution class.

    Registered domains follow the ICANN PSL rules. IP hosts are grouped by
    their full address. Hosts without a PSL registrable domain fall back to
    the normalized full hostname and are explicitly labeled unresolved.
    """
    text = _text(value)
    if text is None:
        return None, "missing_url"
    result = _extractor(False)(text)
    if result.registered_domain:
        return result.registered_domain.lower().rstrip("."), "registered_domain"
    if result.ipv4:
        return result.ipv4.lower(), "ip_host"
    if result.ipv6:
        return result.ipv6.lower(), "ip_host"
    candidate = text if "://" in text or text.startswith("//") else f"//{text}"
    try:
        hostname = urlsplit(candidate).hostname
    except ValueError:
        hostname = None
    if hostname:
        return f"unresolved:{hostname.lower().rstrip('.')}", "unresolved_host"
    return None, "missing_url"


def normalize_domain_value(value: object) -> str | None:
    """Normalize a source-provided domain for a case-insensitive comparison."""
    text = _text(value)
    return text.lower().rstrip(".") if text else None
