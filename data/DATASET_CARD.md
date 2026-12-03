# Dataset Card — Architectural ACAP Evidence Dataset v1.0

## Motivation

Foundation-model providers can open weights while retaining control over integration infrastructure. This dataset supports research on **architectural absorptive capacity**: the layer-specific capacity to recognize, validate and reintegrate external innovations. It separates three questions that are often conflated:

1. How much external innovation is generated?
2. Which contributions are integrated into provider-maintained infrastructure?
3. Which contributions return to the model layer as parameters, modules or training knowledge?

## Composition

- **360 canonical evidence records** plus a six-event post-freeze case supplement and a four-row R6 mechanism supplement from six source families (39 registry, 167 merged PRs, 63 initially open PRs, 37 release links, 39 governance events, 15 knowledge edges).
- **93,613 all-state PRs** created in the target window across 41 repositories.
- **100 audited PRs** (63 open + 37 unique release-linked) for public affiliation.
- **507 review events** for 230 PRs (167 merged + 63 open), aggregated into review coverage and latency.
- **8 seed-model lineage validations** against an independent phylogeny.
- **Provider transparency controls** (FMTI Dec 2025; 100 indicators × 13 providers).
- **Supplementary metadata**: Software Heritage origins, ModelScope model cards, OpenAlex references, OpenWeights catalog.

## Collection

- GitHub REST `/repos/{owner}/{repo}/pulls?state=all&sort=created&direction=desc`, with outcomes at 2026-12-02T00:00:00Z.
- Repository frame: 43 repositories across Llama, Qwen, Gemma, DeepSeek, Mistral, OLMo, Granite/InstructLab, shared infrastructure.
- Public-account audit: GitHub profile, `author_association`, first commit email domain.
- Phylogeny: pinned 2026-11-05 open-model phylogeny snapshot; manuscript snapshot 2026-11-20.
- FMTI: December 2025 release.
- Epoch AI: release-date/accessibility controls.
- Supplementary sources were collected only as targeted metadata; no full Software Heritage archive or model weights were downloaded.

## Preprocessing

- PR dedupe by `repo + number`; 13 pagination duplicates removed.
- Evidence dedupe keys: `gh:owner/repo#number` for PRs/issues, normalized URL for non-PR records, `case:<id>` for governance events.
- Six release-linked PRs merged into the 167-PR screen; one related URL retained as a distinct event.
- Affiliation: `no_public_affiliation_found`, `unverified`, and `community` are harmonized to **community**.
- `strict_recursive_return` harmonized to `no` / `not_established`.
- Date fields normalized to UTC `YYYY-MM-DD` where available.

## Uses

- Estimate descriptive 90-day merge rates by repository group.
- Compare infrastructure vs model-layer evidence composition.
- Audit how much “community contribution” survives public-affiliation screening.
- Validate declared lineage counts against an independent snapshot.
- Reuse the codebook/schemas for replication or extension.

## Limitations

- **Repository-frame, not random sample.** The cohort covers 41 of 43 selected repositories. `postgres/postgres` uses mailing lists (404); `instructlab/taxonomy` had no PRs; `openstack/nova` uses Gerrit (2 PR rows).
- **Shared repositories dominate.** The comparison covers 93,585 PRs after excluding two archived InstructLab repositories and the OpenStack mirror; 87,524 are shared infrastructure. The overall 53.7% 90-day merge rate is not a provider absorption rate.
- **Review-event data are partial.** 507 reviews cover 230 PRs; only 37/167 merged PRs have an approval timestamp before merge. No review→merge probability can be estimated.
- **Affiliation is public-account evidence**, not employment verification. 28 of 100 audited PRs are classified community because no public affiliation was confirmed.
- **Evidence records are heterogeneous.** 360 records are not 360 independent returns; 154 new records are not 154 returns.
- **Lineage is declared lineage.** Phylogeny nodes are not weight-similarity proof; processed graph is filtered to 965,292 connected nodes.
- **FMTI is transparency, not openness.**
- **OpenWeights is AI-generated** and is included for discovery only.

## Ethical and legal

- Only public GitHub accounts, public repository metadata, public model cards and public release pages are used.
- GitHub usernames are retained for reproducibility; no private emails or non-public personal data are included.
- Source licenses vary; see `manifest.csv` and `tables/external_sources.csv`. The compilation is CC BY 4.0.
- Removal requests for a public account can be handled by replacing the login with a pseudonymous ID in a future version.

## Maintenance

Version 1.0.0 is frozen at 2026-12-02. Future versions should expand review-event coverage, complete the 43-repository frame, and extend the affiliation audit to all merged PRs.
