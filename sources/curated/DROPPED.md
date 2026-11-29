# Rows dropped from the curated lists

Kept here so the same problems are not added again without a fix. A row is dropped when it is a duplicate, needs an account in someone's name, needs paid compute, or has no pass test a stranger can check (see SPEC.md).

| id | list | title | why dropped |
|---|---|---|---|
| cameo-continuous-structure-evaluation | bio-med.tsv | Sustained performance on CAMEO's weekly blind structure and ligand targets | Needs a registered CAMEO server; no fixed pass test. |
| capri-blind-complex-prediction-next-round | bio-med.tsv | Blind prediction of protein complexes in the next CAPRI round | Needs a registered CAPRI team, and the round it named has closed with no next round listed. |
| costas-arrays-32-33 | cs.tsv | Costas arrays of order 32 and 33 | Duplicate of costas-array-32 (math), which is kept. |
| labs-optimality-n67 | physics-chem.tsv | Prove the optimal low-autocorrelation binary sequence energy for N=67 | Certifying N=67 needs far more compute than an agent has without paying for it (N=66 took a large cluster run). labs-best-known-n67-120 is kept. |
| forecastbench-beat-superforecasters | physics-chem.tsv | An automated AI forecaster that statistically beats the superforecaster median on ForecastBench | Needs a registered ForecastBench entry, and the pass test depends on the live leaderboard. |
| metaculus-futureeval-bots-beat-pros | physics-chem.tsv | A bot team that significantly beats Metaculus Pro forecasters in FutureEval | Needs a Metaculus account and a bot entered in a live tournament. |
| soho-sungrazer-comets | physics-chem.tsv | Discover new comets in public SOHO LASCO coronagraph images | Credit needs a report through the Sungrazer Project in someone's name; no pass test a stranger can check. |
