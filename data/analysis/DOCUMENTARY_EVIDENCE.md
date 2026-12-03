# Documentary mechanism tracing: pilot source cards

**Date:** 2026-12-03  
**Purpose:** add a documentary evidence stream that explains mechanisms and managerial rationales, not just where contributions land.  
**Scope:** 16 primary/near-primary sources selected for mechanism tracing; not a representative sample and not counted as independent events.

## Inclusion rule

A source enters the pilot if it provides at least three of:

1. a named actor/provider;
2. a specific artifact layer or technical practice;
3. a mechanism linking external innovation to validation, integration, or governance;
4. a verbatim claim or quantitative result;
5. an identifiable source URL and date.

Priority is given to documents that trace an **external innovation → adoption → measurable consequence** sequence. Only the PipelineRL → Ai2 Olmo 3 trace satisfies this fully.

## Coding fields

- `actor`: organization/person making the claim or taking the action;
- `source_type`: earnings call, engineering note, technical report, interview, benchmark, expert report;
- `layer`: learned core, training infrastructure, knowledge representation, shared toolchain, etc.;
- `mechanism`: M1 architectural friction, M2 integration-enabled absorption, M3 cross-layer capacity, governance;
- `verbatim_or_metric`: short quote or exact number;
- `what_it_supports`: the narrow inference licensed by the source;
- `limit`: self-report, selection, bundling, non-representativeness, or alternative explanation;
- `alternative`: rival explanation.

## Key limits

- Earnings calls and CEO essays are **strategic accounts**, not neutral descriptions.
- Meta treats Llama as part of “general infrastructure”; the paper's learned-core/supporting-infrastructure distinction is analytical, not the firm's own taxonomy.
- The Olmo 3 improvement bundles PipelineRL with truncation importance sampling, threading and batching; it cannot be attributed to PipelineRL alone.
- The Olmo 3 case is **not** evidence that Ai2's prior openness caused the adoption, nor that later external model contributions were absorbed more successfully.
- TIES/MergeBench/Carnegie are **secondary technical evidence**, not field evidence from the provider sample.
- The full corpus target (360–700 documents) is future work; this pilot is not a systematic review.

## Use in the paper

- Main text: compact mechanism-trace table and three interpretive paragraphs.
- Data package: this CSV and coding note.
- The counts in the paper remain the archival counts; documentary sources are not added to the 360-record denominator.

## R6 supplement

Arcee/MergeKit, MOPD, Open-MOPD and NVIDIA NeMo-RL are coded separately in `r6_supplement.csv`. They are not added to the 16 documentary source cards, because they are a mechanism-specific supplement rather than additional archival records or independent documentary cases.
