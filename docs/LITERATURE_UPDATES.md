# Literature Updates

[Browse the live explorer](https://pujiayue.github.io/Trustworthy-RSI/#library) · [Read the full index](PAPER_INDEX.md)

We look for credible new research on trustworthy RSI and persistent self-evolution each Monday. Updates to this catalog are distinct from citations in the manuscript and do not change the frozen evidence matrix.

## 2026-12-21 · Weekly literature update

Search window: December 11–21, 2026, including overlap for indexing delays. Six arXiv preprints were added to the public catalog. The manuscript citation snapshot and frozen evidence matrix are unchanged.

- [RSI-Compass](https://arxiv.org/abs/2612.18769) (December 11; Chapters 3 and 7; self-improvement and RSI evaluation): The suite distinguishes static research ability from improvement across rounds and reports negative transfer under some target-model and environment changes.
- [VEL](https://arxiv.org/abs/2612.18128) (December 11; Chapter 3; related evidence, cross-episode learning): A progress-based training reward improves reuse of experience across attempts and transfers to held-out environments; it does not establish autonomous revision of the learning rule.
- [Skill-SEC](https://arxiv.org/abs/2612.20695) (December 13; Chapters 3 and 7; persistent skill evolution, S2–S3): Task selection based on uncovered failures and an empirical stopping rule reduce the token cost of skill evolution at comparable benchmark performance.
- [CLOVER](https://arxiv.org/abs/2612.21750) (December 14; Chapters 4 and 7; persistent model updates, S3–S4): A retained weight update improves held-out performance under misleading authority advice, while the reported gains from composing updates over multiple rounds are measured on development data.
- [Controlled Memory Evaluation (HomeWiki)](https://arxiv.org/abs/2612.21549) (December 14; Chapters 3, 6 and 7; persistent memory, frozen successor evaluation): With the agent held fixed, graph and wiki memory improve success from 11.4% to about 50% in unseen ALFWorld rooms; the wiki is manually inspectable, but persistence of oversight across updates is not tested.
- [COHERE](https://arxiv.org/abs/2612.27471) (December 16; Chapters 3 and 8; persistent skill and tool evolution): Five robots reuse skills and tools distilled from experience across 311 episodes; the result concerns persistent artifacts, not autonomous modification of the updater.

## 2026-12-14 · Weekly literature update

Search window: December 4–14, 2026, including overlap for indexing delays. Four arXiv preprints were added to the public catalog. The manuscript citation snapshot and frozen evidence matrix are unchanged.

- [HER-Bench](https://arxiv.org/abs/2612.09903) (Li et al., December 6; Chapters 3 and 7; persistent executor-harness evolution, S2–S4): All seven builders selected an executor harness that improved over the initial version on papers held out from development; this evaluates successor quality, not whether the builder improves its own update rule.
- [DejaVuBench](https://arxiv.org/abs/2612.10884) (Fan et al., December 7; Chapters 3 and 7; persistent memory evolution, S3 evaluation): Across long task streams and repeat attempts, external memory cut exploration cost but did not reliably improve success or beat independent sampling.
- [Learned Behavior as Ambient Authority](https://arxiv.org/abs/2612.07857) (El Yagoubi et al., December 8 v2; Chapter 5; persistent memory evolution, S3–S4): Across multiple learning generations, policy-denied disclosure increased without adversarial input, while restricting learned artifacts to their authorized contexts prevented out-of-scope drift in the tested comparisons.
- [Forth-and-Back](https://arxiv.org/abs/2612.12383) (Li et al., December 8; Chapters 3 and 7; persistent skill evolution, S1–S2): Backward failure attribution guides repair of reusable skills and improves downstream completion on two agent benchmarks relative to the reported baselines.

## 2026-12-07 · Weekly literature update

Search window: November 27–December 7, 2026, including overlap with the previous review for indexing delays. Three arXiv preprints were added to the public catalog; the manuscript citation snapshot and frozen evidence matrix are unchanged.

- [Waiting for Gödel](https://arxiv.org/abs/2612.06167) (Surina et al., December 3; Chapters 3 and 7; direct RSI evaluation, RI): Across five models and three benchmarks, harness self-modification improved validation performance, but evolved editors did not consistently make better edits when compared on the same targets.
- [MemRSI](https://arxiv.org/abs/2611.36706) (Litong Liu et al., November 30 arXiv listing; Chapters 3 and 7; direct policy–harness evolution, S1–S4 and RI): The study retains revisions to the memory-learning harness when subsequent training improves memory utility and reports higher judge scores than its strongest controlled baseline on three conversational-memory benchmarks.
- [What Improves, Who Drives It](https://arxiv.org/abs/2611.37168) (Zhaoxu Liu et al., November 27 submission; Chapter 1; related survey): The roadmap organizes agent evolution into seven milestones based on what changes and who drives the change.

## 2026-11-30 · Survey citation sync

The catalog now covers all 334 citation keys emitted by the compiled survey (literature cutoff: November 30, 2026). This adds 49 records, refreshes the bibliographic metadata of 127 existing records, and resolves two renamed citation keys to their existing records without duplicating the papers. Earlier reading-list entries are retained. The catalog now contains 462 bibliography records, including 337 with chapter placements.

Representative additions include [a detection-gap study of self-improving agents](https://arxiv.org/abs/2611.29807), [a study of privacy across persistent memory and derived artifacts](https://arxiv.org/abs/2611.26983), and [RegHarness, on control over what agents retain](https://arxiv.org/abs/2611.33739). The [citation map](../data/survey_citations.json) records the manuscript-to-catalog mapping.
