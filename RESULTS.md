# M2 take-home results — 

## Step 8 Retrieval comparison (python -m eval.run ...)

| Configuration | hit@1 | recall@6 | nDCG@6 | grounded | wrong | abstain_prec | status_acc |
|---|---|---|---|---|---|---|---|
| dense only, no rerank | 0.79 | 1.00 | 0.91 | 0.89 | 0.04 | 0.67 | 0.88 |
| bm25 only, no rerank | 0.63 | 0.95 | 0.82 | 0.83 | 0.08 | 0.67 | 0.83 |
| hybrid, no rerank | 0.84 | 1.00 | 0.93 | 0.89 | 0.04 | 0.67 | 0.88 |
| hybrid + rerank | 0.89 | 1.00 | 0.94 | 0.89 | 0.04 | 0.67 | 0.88 |

## Step 7 Chunking choice for loyalty_terms (python -m eval.sweep ...)

### Header OFF

| child | overlap | hit@1 | recall@6 | nDCG@6 | grounded | wrong | status_acc |
|-------|---------|-------|----------|--------|----------|-------|------------|
| 15 | 0 | 0.79 | 0.95 | 0.87 | 0.72 | 0.12 | 0.75 |
| 15 | 10 | 0.79 | 0.95 | 0.87 | 0.72 | 0.12 | 0.75 |
| 40 | 0 | 0.84 | 0.95 | 0.89 | 0.78 | 0.12 | 0.79 | **best** |
| 40 | 10 | 0.84 | 0.95 | 0.89 | 0.78 | 0.12 | 0.79 |
| 80 | 0 | 0.74 | 0.95 | 0.85 | 0.78 | 0.12 | 0.79 |
| 80 | 10 | 0.74 | 0.95 | 0.85 | 0.78 | 0.12 | 0.79 |

### Header ON

| child | overlap | hit@1 | recall@6 | nDCG@6 | grounded | wrong | status_acc |
|-------|---------|-------|----------|--------|----------|-------|------------|
| 15 | 0 | 0.89 | 1.00 | 0.93 | 0.83 | 0.04 | 0.83 |
| 15 | 10 | 0.84 | 1.00 | 0.90 | 0.83 | 0.04 | 0.83 |
| 40 | 0 | 0.89 | 1.00 | 0.94 | 0.89 | 0.04 | 0.88 | **best** |
| 40 | 10 | 0.89 | 1.00 | 0.94 | 0.89 | 0.04 | 0.88 |
| 80 | 0 | 0.84 | 1.00 | 0.92 | 0.89 | 0.04 | 0.88 |
| 80 | 10 | 0.84 | 1.00 | 0.92 | 0.89 | 0.04 | 0.88 |

**Chosen:** child=40, overlap=0 (or 10), header=ON

**Why:** Header ON with child=40 achieves the best overall performance:

- Highest hit@1 (0.89) and nDCG@6 (0.94)
- Perfect recall@6 (1.00)
- Best grounded accuracy (0.89) and status_acc (0.88)
- Lowest wrong rate (0.04 vs 0.12 with header off)
- Overlap 0 vs 10 shows no difference, so overlap=0 is simpler

## Step 9 Abstain threshold (python -m eval.threshold)

| T | grounded | wrong | abstain_prec | status_acc |
|------|----------|-------|--------------|------------|
| 0.30 | 1.00 | 0.08 | 1.00 | 0.92 |
| 0.34 | 0.94 | 0.04 | 0.80 | 0.92 |
| 0.38 | 0.94 | 0.04 | 0.80 | 0.92 |
| 0.42 | 0.89 | 0.04 | 0.67 | 0.88 | **current** |
| 0.46 | 0.89 | 0.04 | 0.67 | 0.88 |
| 0.50 | 0.89 | 0.04 | 0.67 | 0.88 |
| 0.54 | 0.72 | 0.08 | 0.50 | 0.75 |
| 0.58 | 0.67 | 0.08 | 0.44 | 0.71 |
| 0.62 | 0.61 | 0.12 | 0.44 | 0.67 |

**Chosen threshold:** 0.34 or 0.38

**Why:** 

- T=0.34/0.38 achieves the best status_acc (0.92) tied with T=0.30
- Lower wrong rate (0.04) compared to T=0.30 (0.08)
- Good abstain_prec (0.80) — better than current T=0.42 (0.67)
- Trade-off: slightly lower grounded (0.94 vs 1.00 at T=0.30), but fewer wrong answers is preferable
- T=0.38 is preferred over T=0.34 as it's more conservative while maintaining the same metrics

## Step 10 Example outputs (paste JSON from python -m rag.ask)

### ## Step 10 Example outputs (python -m rag.ask)

## Step 10 Example outputs (python -m rag.ask)

### Grounded
**Query:** "What is the late checkout time for Gold Elite members?"

```json
{
  "schema_version": "policy_result/v1",
  "status": "grounded",
  "passages": [
    {
      "chunk_id": "kb:loyalty-terms#3.1.0",
      "text": "Gold Elite members may request late checkout until 2:00 pm. Platinum Elite, Titanium Elite and Ambassador Elit...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:guest-faq#1.0",
      "text": "Standard checkout is 12:00 noon. Elite members can request late checkout at check-in; times depend on your tie...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:loyalty-api-openapi#2.0",
      "text": "Returns the list of elite benefits that apply to a given reservation id: late checkout time, welcome gift, upg...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:ritz-carlton-brand-standards#8.1.0",
      "text": "Standard checkout time at Ritz-Carlton hotels is 12:00 noon. Late checkout until 1:00 pm may be offered to any...",
      "scope": "Ritz-Carlton · GLOBAL"
    }
  ],
  "citations": [
    {
      "chunk_id": "kb:loyalty-terms#3.1.0",
      "doc_title": "Marriott Bonvoy Programme Terms (synthetic training copy)",
      "section_path": "3 Elite benefits > 3.1 Late checkout",
      "effective_from": "2026-01-01",
      "relevance": 0.979
    },
    {
      "chunk_id": "kb:guest-faq#1.0",
      "doc_title": "Guest FAQ - Stays and Benefits (synthetic training copy)",
      "section_path": "1 Can I check out later than noon?",
      "effective_from": "2026-01-20",
      "relevance": 0.896
    },
    {
      "chunk_id": "kb:loyalty-api-openapi#2.0",
      "doc_title": "Loyalty API - Operations Reference (synthetic training copy)",
      "section_path": "2 GET /members/{member_id}/benefits",
      "effective_from": "2026-01-05",
      "relevance": 0.584
    },
    {
      "chunk_id": "kb:ritz-carlton-brand-standards#8.1.0",
      "doc_title": "Ritz-Carlton Brand Standards - Guest Services (synthetic training copy)",
      "section_path": "8 Departure > 8.1 Checkout time",
      "effective_from": "2026-01-15",
      "relevance": 0.584
    }
  ],
  "reason": null,
  "conflicts": [],
  "overrides_applied": [],
  "index_version": "kb-2026.11.3",
  "trace_id": "053fbe1bfb20"
}
```

### Abstain
**Query:** "What is the cancellation fee for rate code XYZ9?"

```json
{
  "schema_version": "policy_result/v1",
  "status": "abstain",
  "passages": [],
  "citations": [],
  "reason": "low_relevance",
  "conflicts": [],
  "overrides_applied": [],
  "index_version": "kb-2026.11.3",
  "trace_id": "812371d91090"
}
```

### Conflict
**Query:** "Region EMEA: does a guest earn points on a stay booked through Expedia?"

```json
{
  "schema_version": "policy_result/v1",
  "status": "conflict",
  "passages": [
    {
      "chunk_id": "kb:loyalty-terms#5.2.0",
      "text": "Stays booked through third-party travel sites (online travel agencies such as Expedia or Booking.com) are not ...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:guest-faq#2.0",
      "text": "Points and elite benefits generally require booking directly with Marriott. Some regions have different rules ...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:loyalty-terms-emea-addendum#5.2.0",
      "text": "At participating EMEA properties, stays booked through approved online travel agency partners earn base points...",
      "scope": "ALL · EMEA"
    },
    {
      "chunk_id": "kb:loyalty-faq-partners#2.0",
      "text": "No. Flights booked through partner travel sites do not earn hotel points; only hotel stays on qualifying rates...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:loyalty-terms#5.1.0",
      "text": "Members earn base points on qualifying rates booked directly through Marriott channels, including the Marriott...",
      "scope": "ALL · GLOBAL"
    },
    {
      "chunk_id": "kb:group-rate-policy#5.1.0",
      "text": "Meeting planners earn 2 points per US dollar on eligible meeting spend, up to 60,000 points per event. Attende...",
      "scope": "ALL · GLOBAL"
    }
  ],
  "citations": [
    {
      "chunk_id": "kb:loyalty-terms#5.2.0",
      "doc_title": "Marriott Bonvoy Programme Terms (synthetic training copy)",
      "section_path": "5 Earning points > 5.2 Third-party bookings",
      "effective_from": "2026-01-01",
      "relevance": 0.98
    },
    {
      "chunk_id": "kb:guest-faq#2.0",
      "doc_title": "Guest FAQ - Stays and Benefits (synthetic training copy)",
      "section_path": "2 Will I earn points if I booked through a travel website?",
      "effective_from": "2026-01-20",
      "relevance": 0.911
    },
    {
      "chunk_id": "kb:loyalty-terms-emea-addendum#5.2.0",
      "doc_title": "Bonvoy EMEA Regional Addendum (synthetic training copy)",
      "section_path": "5 Earning points > 5.2 Third-party bookings",
      "effective_from": "2026-03-01",
      "relevance": 0.972
    },
    {
      "chunk_id": "kb:loyalty-faq-partners#2.0",
      "doc_title": "Bonvoy Partner Earning FAQ (synthetic training copy)",
      "section_path": "2 Do I earn points on airline tickets booked through Marriott?",
      "effective_from": "2026-01-25",
      "relevance": 0.911
    },
    {
      "chunk_id": "kb:loyalty-terms#5.1.0",
      "doc_title": "Marriott Bonvoy Programme Terms (synthetic training copy)",
      "section_path": "5 Earning points > 5.1 Eligible rates",
      "effective_from": "2026-01-01",
      "relevance": 0.574
    },
    {
      "chunk_id": "kb:group-rate-policy#5.1.0",
      "doc_title": "Group and Meetings Rate Policy (synthetic training copy)",
      "section_path": "5 Points for meetings > 5.1 Planner points",
      "effective_from": "2026-02-01",
      "relevance": 0.407
    }
  ],
  "reason": null,
  "conflicts": [
    ["kb:loyalty-terms#5.2", "kb:loyalty-terms-emea-addendum#5.2"]
  ],
  "overrides_applied": [],
  "index_version": "kb-2026.11.3",
  "trace_id": "6ea800891dc5"
}
```

**Conflict explanation:** The global policy (loyalty-terms#5.2) states third-party bookings do NOT earn points, but the EMEA addendum (loyalty-terms-emea-addendum#5.2) states participating EMEA properties DO allow base points for approved OTA partners. This conflict was not declared in the overrides, requiring human review.