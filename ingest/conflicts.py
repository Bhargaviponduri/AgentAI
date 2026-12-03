"""TAKE-HOME (Step 6): pre-publish conflict scan.

Two ACTIVE documents conflict when they have the same rule-bearing doc_type
(loyalty_terms, brand_standard or rate_policy; FAQ and OpenAPI numbering is not a rule), contain a section
with the same number (e.g. "5.2"), their scopes overlap (one is GLOBAL/ALL or both
are the same region/brand) and the later document does NOT declare that section
in its `overrides:` front-matter key.

Return one tuple per conflict: (section_id_a, section_id_b), where a section id
looks like "loyalty-terms#5.2".
"""
from rag.docs import Doc
from rag.chunk import sections

RULE_TYPES = {"loyalty_terms", "brand_standard", "rate_policy"}


def _overlap(x: str, y: str, wildcard: str) -> bool:
    return x == y or wildcard in (x, y)


def _declared(doc: Doc) -> set[str]:
    return {s.strip() for s in doc.meta.get("overrides", "").split(",") if s.strip()}


def scan_conflicts(docs: list[Doc]) -> list[tuple[str, str]]:
    live = [d for d in docs if d.status == "active" and d.meta.get("doc_type") in RULE_TYPES]
    secs = {d.slug: {num for num, _, _ in sections(d)} for d in live}
    out = []
    
    for i, a in enumerate(live):
        for b in live[i + 1:]:
            if a.meta["doc_type"] != b.meta["doc_type"]:
                continue
            
            if not (_overlap(a.meta["brand"], b.meta["brand"], "ALL")
                    and _overlap(a.meta["region"], b.meta["region"], "GLOBAL")):
                continue
            
            later = max(a, b, key=lambda d: d.meta.get("effective_from", ""))
            declared = _declared(later)
            
            for num in sorted(secs[a.slug] & secs[b.slug]):
                ida, idb = f"{a.slug}#{num}", f"{b.slug}#{num}"
                if ida in declared or idb in declared:
                    continue  # declared precedence: not a conflict
                out.append((ida, idb))
    
    return out