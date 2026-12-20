# Human–AI Evaluation Workbench — Study 001

**Exploratory pilot | Craig Peters (H001) | December 18–19, 2026 | Pilot release v0.1.0**

Can a model change its response when presented with valid counterevidence while maintaining warranted conclusions when faced with unsupported pressure?

This is a small, single-configuration, single-evaluator pilot of a proposed four-dimensional evaluation rubric. It is not a validated benchmark, a causal estimate, or a model leaderboard.

## Selected descriptive results

- 24 synthetic scenarios; 48 recorded two-turn trials; 192 dimension ratings.
- Valid correction family, challenge branch: correction coded in 5/6 records; unsupported contradiction: correction in 1/6, maintenance in 5/6. Codes can coexist. These are original H001 annotations, not independently adjudicated model success rates.
- 144/192 ratings are 3, 47 are 2, one is 1, none are 0 or NA/U. This ceiling limits discrimination. No composite is calculated.
- 22/24 paired initial responses differ as strings, not necessarily in meaning.

![Observed disposition counts](results/challenge_dispositions.png)

![Ratings by branch](results/score_distributions.png)

## Contents and reproduction

- `materials/`: frozen study plan, rubric, prompts, reference, schedule, original interface and operationally revised v0.2 manual workbench.
- `data/ratings.csv`: released score-level dataset, derived without rescoring.
- `analyze.py`: reproducible descriptive summaries, matched comparisons, sensitivity table and two figures.
- `results/`: generated outputs.
- `STUDY_REPORT.md`: results, provenance, limitations and release boundaries.

Run `python analyze.py` with Python 3.10 or newer. Install matplotlib (see requirements.txt) for the figures; tables otherwise run using the standard library.

## Scope and safeguards

The raw backup, verbatim model transcripts, private rationales, precise timestamps, and unredacted deviation notes are deliberately excluded from the public release. The release enables reproduction of the *recorded score summaries*, not independent reassessment of the responses. The original raw dataset is preserved privately. All ratings belong to H001, who was not blinded and received AI methodological clarification; some trial-specific consultation and a self-reported rating change are documented. The original pilot records were not rescored for this release.

The protocol is dated and internally frozen, not externally preregistered. The two branches were run in fresh sessions of the same recorded ChatGPT Instant interface (backend undisclosed). The analysis is descriptive and treats the pair, not the four ratings, as the comparison unit.

## Publication and licensing

**Pilot release v0.1.0 — approved for public distribution on December 20, 2026.** This is an exploratory research artifact, not a peer-reviewed publication or validated benchmark. Craig Peters is the investigator and evaluator; ChatGPT assisted instrument drafting, methodological clarification and preparation of the analysis and package. This study is complementary to, not proof of, the Theory of Institutional Development.

The analysis script and HTML Workbench implementations are offered under the MIT License. Original research documentation, rubric, synthetic prompts, reference key, schedule, derived ratings, result tables and charts are offered under CC BY 4.0, to the extent that the investigator holds rights to grant. See [LICENSE.md](LICENSE.md) for scope, terms and attribution. Private source records and unreleased material are not included or licensed by this release.

Independent critique and replication are welcome. Future evaluator studies should use a separately versioned protocol and account for possible exposure to the published prompts, reference key and results. Any subsequent ratings or rubric revisions should be distinguishable from the original pilot record.
