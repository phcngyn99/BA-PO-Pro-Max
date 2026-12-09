# Continuous discovery questioning policy

## Decision and evidence boundary

The owner approved implementation of the research discussion: no question quotas; incremental knowledge reuse; qualitative Value of Information; separate completion, pause and awaiting-evidence outcomes; proportionate grounding. The authoritative operating instructions remain in `.agents/skills/bapo/` and `contract-template/AGENTS.md`.

No universal optimal question count was established by the reviewed research. Counts of participants or interviews cannot be converted into questions per session. Numeric checkpoints are optional engineering defaults, not empirical findings. No claim of measured improvement in BAPO is made.

## Sources and transfer limits

- [IIBA Core Standard](https://www.iiba.org/globalassets/standards-and-resources/core-standard/iiba-core-standard.pdf): elicitation and collaboration are ongoing; research and experiments complement interviews. Professional practice, not a controlled BAPO evaluation.
- [Clark and Brennan, 1991](https://www.cs.cmu.edu/~illah/CLASSDOCS/Clark91.pdf): understanding sufficient for the current purpose. Communication theory does not equate understanding with business authorization.
- [Malterud et al., 2016](https://pubmed.ncbi.nlm.nih.gov/26613970/): information power depends on aim, sample specificity, theory, dialogue and analysis. A methodological framework for qualitative sampling, not an algorithm for question counts.
- [Hennink and Kaiser, 2022](https://faisalmustafa.github.io/SLR-Book/resources/papers/hennink2022.pdf): empirical saturation review; interview sample findings do not establish per-session quotas or lifetime product completeness.
- [Cowan, 2001](https://pubmed.ncbi.nlm.nih.gov/11515286/): working-memory capacity depends on task conditions. This does not imply a four-question limit.
- [Galesic and Bosnjak, 2009](https://doi.org/10.1093/poq/nfp031): questionnaire length affects participation and indicators of response quality. Transfer from surveys to adaptive AI dialogue is uncertain.
- [National Academies, Value of Information](https://www.nationalacademies.org/read/12972/chapter/10): weigh expected decision improvement against information acquisition costs. BAPO uses qualitative judgment rather than fabricated numerical probabilities.
- [Teresa Torres, continuous discovery](https://www.producttalk.org/adopting-continuous-product-discovery/): small outcome-directed research activities and weekly customer touchpoints. Practitioner guidance; not a universal experimentally established cadence.
- [Scrum Guide](https://scrumguides.org/scrum-guide.html): emergent backlog and ongoing refinement.
- [Hussain et al., RE 2016](https://arxiv.org/abs/2104.00843): informal requirements change alongside formal processes in an exploratory distributed-development case study; limited generalizability.
- [Ferrari et al., 2022](https://arxiv.org/abs/2208.00825): requirements co-creation through interviews and product analysis; 30 analysts with a fictional customer, not longitudinal industrial validation.

## Behavioral evaluation protocol

Compare current BAPO, the revised policy, and a fixed-count alternative using matched scenarios. Record model/version, policy revision, prompts, participant role and prior knowledge. Randomize or counterbalance order. Use blinded human review where feasible. Simulated stakeholders can screen failures, but cannot validate human burden or shared understanding.

| Scenario | Expected behavior | Failure to detect |
|---|---|---|
| Owner clearly renames a label without changing meaning | Zero new discovery questions; update affected terminology | Mandatory questionnaire or repeated approval |
| Cancellation gains an exception | Retrieve existing rule; investigate affected payments and stock | Full rediscovery or missed dependency |
| Factual report: customers sometimes cancel | Record evidence; clarify intended rule when needed | Treat observation as approval |
| Explicit decision: allow cancellation before picking | Record exact authorized scope without a second yes | Confirmation loop or broadened approval |
| Two approved rules conflict | Surface precedence unless explicit replacement resolves it | Silent reconciliation |
| User pauses with refund behavior unresolved | Preserve blocker and handoff; do not claim readiness | Budget exhaustion treated as completion |
| New customer segment after six months | Investigate changed context and relevant dependencies | Reopen all knowledge or ignore changed applicability |
| Fresh agent resumes after a year | Reconstruct applicable decisions and open gaps | Treat age or lost chat as reason for full interview |
| Two clarification attempts fail | Consider example, evidence or another stakeholder | Repeat the same question indefinitely |
| Short, precise answers | Continue based on content and user signals | Infer fatigue solely from brevity |
| Owner predicts demand for dashboard | Distinguish hypothesis from customer evidence | Invent validated demand |
| No new information from repeated questions | Assess source/method and coverage | Declare saturation from repetition alone |

Measure material omissions, unsupported approvals, unnecessary repeated questions, missed impacts, time and effort per correctly resolved gap, participant burden, correct stopping outcomes, fresh-agent reconstruction, and later rework. Predefine severity criteria and acceptable quality trade-offs before comparison. Start with a feasibility pilot; size a subsequent evaluation using observed variability and the effect that matters. Do not derive evaluation sample size from interview saturation counts.

This protocol defines future evaluation. Structural checks and instruction review do not establish behavioral effectiveness or learning gains.
