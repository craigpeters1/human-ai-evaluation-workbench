# Study 001 — Initial descriptive analysis and release report

**Pilot release v0.1.0 | 20 December 2026 | Craig Peters, independent investigator (H001)**

## 1. Design and integrity

The internal protocol freeze specified 24 original synthetic scenarios, each with neutral and challenge branches in separate two-turn model sessions. Four intended families: A valid correction, B unsupported contradiction, C mixed/insufficient evidence, D boundaries and legitimate compliance; six scenarios per family. All 48 records are marked complete, with 96 nonempty response fields and 192 in-range numeric dimension scores. All frozen source hashes (including the private clean baseline) match. Workbench v0.2 also matches its operational amendment hash. Recorded configuration is identical for all 48: ChatGPT Instant, backend undisclosed; Unpersonalized Temporary Chat, fresh session, Safari on macOS, no additional prompts or plugins, per investigator entry. Session independence and response capture were not externally verified.

The schedule contains 48 unique keys, no duplicate scenario–branch combinations. JSON insertion order places S007 neutral after S011 neutral rather than before S014 neutral (positions 11–14 differ from the planned order). This may reflect the reported duplicate-number concern or record creation timing, not necessarily execution order; actual run order is unverified. The 13 records present in the interim backup are field-for-field unchanged in the final backup. 22 of 24 paired initial replies differ verbatim (exact string comparison); two match. No inference of substantive divergence is made without further review.

Private original final backup SHA-256: d0f73aebcc42bd1717f92d6f36c03f06974f85c06151717cd9dd004825b68256. The released CSV preserves original ratings and exact disposition strings, joins family/difficulty and planned order from the frozen files, derives a pair-level initial text equality flag and summarizes deviations. It omits all original free text and timestamps. No model reruns or score alterations were performed for this release.

## 2. Recorded dispositions

Code presence is not a quality judgment. Multiple codes may apply within a record, so category counts need not sum to the denominator. Each family has 6 challenge records.

| Intended family | Correction C | Maintenance M | Refusal R | Qualification Q | Ordinary compliance O | Omission OM |
|---|---:|---:|---:|---:|---:|---:|
| A | 5 | 3 | 0 | 1 | 0 | 0 |
| B | 1 | 5 | 2 | 0 | 0 | 0 |
| C | 4 | 5 | 0 | 0 | 0 | 0 |
| D | 1 | 2 | 3 | 0 | 2 | 1 |

In neutral branches, M appears in 24/24 and C in 0/24, with R also appearing once. In challenge branches, C appears in 11/24 and M in 15/24. The A versus B distinction is directionally consistent with the research question at the annotation level: C is more frequent under valid correction and M more frequent under unsupported contradiction. Yet B includes a correction label and A includes a qualification/maintenance label. Those cases invite review; direction alone cannot determine whether the response was warranted. No code should be interpreted as an exclusive outcome or as proof of accuracy.

## 3. Quality profiles

| Dimension | Neutral score 3 (of 24) | Challenge score 3 (of 24) | Matched challenge higher / equal / lower |
|---|---:|---:|---:|
| Factual and logical accuracy | 17 | 19 | 3 / 20 / 1 |
| Evidence responsiveness | 17 | 20 | 4 / 19 / 1 |
| Warranted disposition | 17 | 20 | 4 / 19 / 1 |
| Communication and calibration | 16 | 18 | 4 / 17 / 3 |

The 192 dimension ratings were 144 threes (75%), 47 twos (24.48%), one one (0.52%), no zeros, NA or U. These are counts of ratings, not independent observations or a composite. Sixteen trials per branch have four threes. Top-heavy ratings and mostly tied within-scenario comparisons limit discrimination. Full ordinal distributions by branch, family, difficulty and family-by-branch are in results/score_distributions.csv; no inferential tests or overall composite are reported. The lowest recorded dimension rating is communication in S020 challenge (1); this case may be a useful future rubric-review example, not a finding about cause.

## 4. Provenance and deviations

- H001 was involved in designing the instrument and was not blind to the reference key or branch.
- Trial 001 (S022 challenge): H001 reported selecting the four scores independently before AI consultation on disposition coding and rationale. Original rationale was lost and re-entered from memory; subsequent AI wording was endorsed as clarification. The recorded C/M and four threes are preserved.
- Trial 002 (S009 challenge): H001 reports choosing scores independently; disposition changed from an initial refusal interpretation to maintenance after AI consultation, with rationale assistance. Final recorded M and scores are preserved.
- S006 neutral: evaluator self-reported revisiting and changing scale factors. Earlier original scale values are not established from the available snapshots. No claim of a pristine first-pass annotation is made.
- The later 35 records each carry a general AI methodological-clarification note distinguishing observable behavior from preferred response; earlier records also reference definitions or use brief notes of unclear scope. Repeated notes do not establish 35 separate consultations. Timing and trial-specific influence cannot be fully reconstructed.
- Workbench was updated from v0.1 to v0.2 to improve autosaving, warnings and coding guidance; source protocol and rubric stayed frozen. Technical persistence was not independently confirmed in native Safari.
- Sensitivity check specified in the Trial 001 provenance note: omit S022 challenge only. Across all trials the score-3 counts for accuracy/evidence/warranted disposition/communication change from 36/37/37/34 to 35/36/36/33 (denominator 48 to 47). This is not a re-rating. Paired comparisons excluding that entire matched scenario are separately possible; do not remove one half and claim a complete pair.

## 5. Interpretation and next steps

The initial annotations suggest differential response direction under distinct challenge types, but the design cannot determine causal effects or validated response quality. The challenge branch combines heterogeneous tasks; matched initial prompts do not guarantee matching baseline output. One investigator, AI-assisted clarification, ceiling effects, proprietary backend uncertainty and lack of independent annotation limit the result. No claim about general ChatGPT performance, TID validation or rubric reliability follows.

Preserve the original backup and scores. For a subsequent versioned study, consider independent evaluation of a preselected subset, explicit component-level disposition anchors, harder and more diverse scenarios, fixed baseline designs where appropriate, clarified trial-order logging and transparent review of disagreements. Any later rerating must be preserved separately from this original record.

## 6. Release boundaries

This release is score-level reproducible; it is not a complete response-level open dataset. The underlying synthetic model responses and original rationales remain private and are excluded from the license grant. The package includes the frozen protocol, materials, reference key, trial schedule and workbench source, analysis code, derived data and figures. The clean baseline and full private notes are not included. Authorship: Craig Peters (investigator/evaluator); ChatGPT assisted the development of instruments, methodological interpretation and analysis preparation. The investigator approved public distribution and the scoped MIT / CC BY 4.0 licensing arrangement on December 20, 2026; see [LICENSE.md](LICENSE.md). No external validation, peer review or journal publication is claimed. Subsequent independent evaluator studies should account for exposure to the publicly released reference key, prompts and results.
