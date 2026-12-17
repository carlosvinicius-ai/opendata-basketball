# Abstract — Full Spectrum Player Value (FSPV)

**Title:** Full Spectrum Player Value (FSPV): Unifying On-Ball Decision Modeling and Graph-Based Off-Ball Spatial Gravity in Liga Endesa ACB  
**Competition:** SkillCorner × PySport Analytics Cup 2.0 (Basketball)  
**Theme:** Spacing and Advantage Creation — *"What Makes One Shot Better Than Another?"*

Traditional basketball evaluation suffers from terminal-event bias: box scores credit the shooter or assister while ignoring the sequential on-ball decisions that break down defensive shells and the off-ball gravity that opens driving and shooting lanes. We introduce **Full Spectrum Player Value (FSPV)**, an open-source analytical framework and interactive scouting cockpit built on SkillCorner's Liga Endesa ACB 2025/2026 tracking and dynamic event datasets.

FSPV decouples offensive impact into two orthogonal pillars:
1. **Ball Action Value (BAV):** A calibrated XGBoost state-space model evaluating shifts in scoring expectation ($\Delta P(\text{score} \mid S_i)$) across 15,087 sequenced micro-actions (`TOUCH`, `PASS`, `SHOT`, `PICK`, `DRIVE`, `DRIBBLE`), achieving a holdout Brier score of **0.2423** on chronologically split test games.
2. **Space Creation Index (SCI):** An inductive 2-layer **GraphSAGE** network operating on 11-node spatial proximity graphs, attributing off-ball gravity via deterministic *Input $\times$ Gradient* saliency and FIBA-bounded Voronoi space ownership.

Combined as $\text{FSPV} = 0.5\cdot\text{BAV}_z + 0.5\cdot\text{SCI}_z$ under strict AST-verified zero-leakage isolation, FSPV correlates significantly with 293-game season shooting efficiency (Spearman $\rho = +0.141, p = 0.042$), confirms that drives expand collective spacing ($\rho = +0.165$), and identifies elite dual-threat and motion specialists (Markus Howard, Patty Mills, Derek Needham). Engineered under Clean Architecture (74+ tests, 84% coverage, MIT license) with a zero-backend HTML5 Scouting Cockpit, FSPV provides a reproducible foundation for modern basketball analytics.
