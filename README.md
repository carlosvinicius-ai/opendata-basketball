# Full Spectrum Player Value (FSPV) — SkillCorner × PySport Analytics Cup 2.0

[![CI](https://github.com/carlosvinicius-ai/opendata-basketball/actions/workflows/ci.yml/badge.svg)](https://github.com/carlosvinicius-ai/opendata-basketball/actions/workflows/ci.yml)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Architecture: Clean Architecture](https://img.shields.io/badge/architecture-Clean%20Architecture-emerald.svg)](#architecture-clean-architecture)
[![Coverage: 84%](https://img.shields.io/badge/coverage-84%25-brightgreen.svg)](#testing--validation)
[![Zero-Leakage Guard](https://img.shields.io/badge/data%20leakage-0%20leaked%20features-success.svg)](#zero-data-leakage-guarantee)
[![License: MIT](https://img.shields.io/badge/license-MIT-purple.svg)](LICENSE)

> **Official Entry for the SkillCorner × PySport Analytics Cup 2.0 — Basketball (Liga Endesa ACB 2025/2026)**  
> **Theme Alignment:** *Spacing and Advantage Creation / "What Makes One Shot Better Than Another?"*  
> An open-source analytical framework and interactive tactical scouting cockpit unifying **Ball Action Value (BAV)** on-ball decision modeling with **Space Creation Index (SCI)** geometric graph neural representations into a standardized **Full Spectrum Player Value (FSPV)** metric.

---

## 🏀 Executive Summary & Competition Theme Alignment

Modern basketball analytics has long suffered from **terminal-event bias**: crediting the player taking the shot or recording the assist while undervaluing the sequential on-ball decisions that collapse the defense and the off-ball spatial gravity that creates open lanes.

Directly answering the **Analytics Cup 2.0 Basketball Theme** (*Spacing & Advantage Creation — "What Makes One Shot Better Than Another?"*), **Full Spectrum Player Value (FSPV)** decouples offensive value creation into two orthogonal, complementary pillars:

1. **Ball Action Value (BAV — On-Ball Advantage Creation):** A calibrated probabilistic state-space model (XGBoost) tracking the shift in possession scoring expectation $\Delta P(\text{score} \mid S_i)$ across **15,087 micro-actions** (`TOUCH`, `PASS`, `SHOT`, `PICK`, `DRIVE`, `DRIBBLE`), crediting creators whose drives, screens, and passes manufacture high-quality shots.
2. **Space Creation Index (SCI — Off-Ball Spatial Gravity):** An inductive **Graph Neural Network (GraphSAGE)** operating on 11-node spatial proximity graphs (5 offensive players, 5 defenders, 1 ball), attributing off-ball gravity, defensive distortion, and bounded FIBA Voronoi court dominance via deterministic *Input $\times$ Gradient* saliency.

$$\text{FSPV}(p) = \alpha \cdot \text{BAV}_z(p) + (1 - \alpha) \cdot \text{SCI}_z(p), \quad \alpha = 0.5$$

### 🏆 Top 5 Liga ACB Performers (Face Validity Audit)

| Rank | Player | Team | BAV ($z$) | SCI ($z$) | FSPV Score | FSPV Percentile | Tactical Archetype |
|:---:|:---|:---|:---:|:---:|:---:|:---:|:---|
| **1** | **Markus Howard** | Bitci Baskonia | **+1.73** | **+2.72** | **+2.22** | **100.0%** | **Dual-Threat Star:** EuroLeague top scorer; extreme off-ball gravity paired with lethal on-ball shot-making. |
| **2** | **Loucas Nzambi Maniema** | Dreamland Gran Canaria | **+3.97** | **0.00** | **+1.98** | **99.5%** | **On-Ball Finisher:** Dominant interior conversion and drive efficiency on high-leverage touches. |
| **3** | **Derek Ryan Needham** | Basquet Girona | **+0.64** | **+2.39** | **+1.51** | **99.0%** | **Floor General & Spacing Anchor:** Veteran playmaker whose court geometry optimization stretches opposing defenses. |
| **4** | **Patty Mills** | Lenovo Tenerife | **+0.89** | **+1.90** | **+1.39** | **98.5%** | **Off-Ball Motion Specialist:** NBA champion renowned for elite relocation, perimeter gravity, and catch-and-shoot execution. |
| **5** | **Sayon Keita** | BC Barcelona | **+2.41** | **0.00** | **+1.21** | **98.0%** | **Interior Hub:** High-efficiency paint scoring and rim gravity in Barcelona's half-court sets. |

---

## 🎯 Alignment with Analytics Cup 2.0 Judging Pillars

| Pillar (25% each) | How FSPV Delivers |
|---|---|
| **Innovation (25%)** | First open-source framework unifying VAEP-style sequential action valuation (**BAV**) with an inductive **GraphSAGE** spatial gravity model (**SCI**), Voronoi space ownership, and Pick-and-Roll coverage attribution on SkillCorner ACB tracking data. |
| **Technical Quality (25%)** | Strict **Clean Architecture** (zero-dependency `domain/` verified by AST tests), **zero-leakage** enforcement against 293-game aggregates, **74+ automated tests** (**84% coverage** on `use_cases/`), **0 Ruff lint errors**, formal math spec (`docs/SPEC.md`), and 6 ADRs. |
| **Practical Impact (25%)** | Coach-ready **Interactive Scouting Cockpit** (`reports/index.html`) featuring a 14×10 FIBA court spatial matrix, interactive positional radar, BAV-vs-SCI archetype quadrants, PnR coverage breakdown, and a per-player Scouting Drawer with automated tactical gameplan directives. |
| **Open Source Potential (25%)** | MIT-licensed installable Python package (`pyproject.toml`), modular CLI (`main.py`), reproducible `submission.ipynb`, cross-platform setup scripts (`setup_env.ps1` / `setup_env.sh`), and a community open-data export pack (`outputs/open_data/`). |

---

## 📊 Interactive Scouting Cockpit & Deliverables

The presentation layer delivers **zero-backend, offline-ready** interactive reports that scouts and judges can open directly in any modern browser:

- 🎛️ **Modular Interactive Scouting Cockpit:** [`reports/index.html`](reports/index.html) (`reports/css/styles.css` + `reports/js/*.js`)
  - **Executive KPI Top Bar** + collapsible *Methodological Audit & Scientific Rigor* drawer
  - **Reactive Global Filters** by ACB team, position (`PG`/`SG`/`SF`/`PF`/`C`), and real-time player search
  - **14×10 FIBA Court Spatial Matrix** (`court_matrix.js`) toggling between *Zone Leader* and *BAV vs. SCI Spatial Balance*
  - **Interactive Positional Radar** (`radar_chart.js`) comparing On-Ball (BAV) vs. Off-Ball (SCI) layers
  - **Tactical Archetype Quadrant Scatter** (`scatter_plot.js`) + Pick-and-Roll defensive coverage breakdown (`Drop`, `Switch`, `Blitz`, `Ice`)
  - **Slide-Over Scouting Drawer** (`scouting_drawer.js`) with individual radar vs. position mean, favorite scoring zones, PnR vulnerability profile, and automated coaching directives
- 📄 **Single-File Standalone Report:** [`reports/full_spectrum_player_value.html`](reports/full_spectrum_player_value.html)
- 📓 **Submission Notebook:** [`submission.ipynb`](submission.ipynb) (concise end-to-end walkthrough importing from `src/`)
- 📝 **Executive Abstract:** [`ABSTRACT.md`](ABSTRACT.md) (< 300 words, ready for competition portal)

---

## 🏗️ Architecture: Clean Architecture

The codebase strictly adheres to **Clean Architecture** across four isolated layers:

```text
src/
├── domain/            # ZERO external dependencies (stdlib only: math, dataclasses, enum)
│   ├── constants.py   # FIBA court dimensions, 25 fps tracking frequency, random seeds
│   ├── entities.py    # Player, Game, Chance, Action, TrackingFrame, PlayerValue
│   ├── value_objects.py # CourtCoordinate, TimeWindow, ShotRegion, ActionType, CoverageType
│   └── protocols.py   # ITrackingLoader, IEventLoader, IBAVModel, ISCIModel, IPlayerValueAggregator
├── use_cases/         # Application business rules & ML/GNN pipelines (84% test coverage)
│   ├── bav/           # ActionSequencer, StateExtractor, BAVModel, BAVScorer, SHAPExplainer, PossessionValueMap
│   ├── sci/           # GraphDatasetBuilder, GNNModel (GraphSAGE), SCICalculator, SpaceOwnership, ScreenGravity
│   └── player_value/  # Normalizer, Combiner, Validator, ArchetypeClusterer, DriveSpacing
├── infrastructure/    # Concrete I/O adapters & data ingestion
│   ├── event_loader.py    # Ingestion of 20 SkillCorner dynamic event tables
│   ├── tracking_loader.py # Streaming gzipped JSONL reader with frame-level filtering
│   ├── alias_resolver.py  # Canonical player deduplication (scalar + nested list columns)
│   ├── graph_builder.py   # Spatial proximity ε-ball graph construction
│   └── aggregate_loader.py# 293-game season aggregates loader (external validation only)
└── presentation/      # CLI, open-data packager, and HTML5/JS cockpit builders
    ├── cli.py             # Subcommands: demo, run-bav, run-sci, run-all, build-report
    ├── report_builder.py  # Standalone HTML5 & modular Scouting Cockpit generator
    ├── charts_generator.py# Static radar, dotplot, and court heatmap visualizers
    └── export_pack.py     # Community open-data packager (JSON + Parquet)
```

### Architectural Guardrails
- `domain/` has **zero external imports** (verified by AST static analysis in `tests/domain/test_zero_dependencies.py`).
- `presentation/` **never imports from `domain/` directly**; all interactions are mediated through `use_cases/` and `infrastructure/`.
- Core predictive models **never import season aggregate CSVs** (zero-leakage verified by AST tests).

---

## 🚀 Quickstart & Reproduction Guide

### 1. Automated Environment Setup (Recommended)

**Windows (PowerShell):**
```powershell
.\setup_env.ps1
```

**Linux / macOS:**
```bash
bash setup_env.sh
```

Or manually:
```bash
python -m venv venv
source venv/bin/activate        # Windows: .\venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python scripts/verify_environment.py
```

### 2. Rapid Demonstration (< 10 seconds, works out-of-the-box)
```bash
python main.py --demo
```

### 3. SkillCorner Open Data Setup (For Full 10-Game Training)
Per Analytics Cup rules, raw SkillCorner tracking archives (`*.jsonl.gz`) are excluded from this repository. To run full model retraining from raw tracking files:
```bash
python scripts/setup_data.py
# Follow printed instructions to clone SkillCorner/opendata-basketball into data/matches/
```

### 4. Full End-to-End & Modular Pipeline Commands
```bash
# Run full pipeline (BAV + SCI GNN + FSPV + External Validation + HTML5 Cockpit)
python main.py run-all --max-chances 10 --epochs 5

# Modular subcommands
python main.py run-bav
python main.py run-sci --epochs 10 --max-chances 15
python main.py build-report --output reports/full_spectrum_player_value.html
```

---

## 🧪 Testing & Validation

```bash
# Run full test suite with coverage on use_cases
pytest tests/ --cov=src/use_cases --cov-report=term-missing

# Run strict linting with Ruff
ruff check src/ tests/ scripts/ main.py

# Run zero-data-leakage AST guards
pytest tests/use_cases/test_leakage.py -v
```

### Validation Benchmark Summary

| Dimension | Target (ADR 0005) | Measured Value | Evaluation |
|---|---|---|---|
| **BAV Brier Score** | $< 0.25$ | **0.2423** | **PASS** (Calibrated on holdout games `188630` & `191313`) |
| **BAV Actions Evaluated** | $\ge 10,000$ | **15,087 actions** | **PASS** |
| **SCI Spatial Graphs** | $\ge 50$ | **100 chance graphs** | **PASS** |
| **Spearman $\rho$ vs. Season Shots** | $> 0.10$ | **$\rho = +0.141$ ($p = 0.042$)** | **PASS** (Statistically significant) |
| **Drive Penetration vs. Spacing** | $> 0.00$ | **$\rho = +0.165$** | **PASS** (Drives expand collective spacing) |
| **Code Coverage (`src/use_cases/`)** | $\ge 70\%$ | **84%** | **PASS** (74+ passing tests) |
| **Linter Compliance (`ruff`)** | 0 errors | **0 errors / warnings** | **PASS** |

See [`docs/VALIDATION_RESULTS.md`](docs/VALIDATION_RESULTS.md) for full calibration tables, statistical methodology, and face validity assessment.

---

## 🔒 Zero Data Leakage Guarantee

In accordance with **ADR 0005**:
1. **Feature Separation:** None of the 28 predictive features in BAV or node features in SCI overlap with the 293-game season aggregates (`acb_shotsaggregates_20252026.csv`, `acb_picksaggregates_20252026.csv`, `acb_drivesaggregates_20252026.csv`).
2. **AST Static Analysis:** Automated tests in [`tests/use_cases/test_leakage.py`](tests/use_cases/test_leakage.py) verify via AST inspection that no predictive module imports `aggregate_loader`.
3. **Post-Hoc Benchmarking:** Season aggregates are accessed exclusively by `src/use_cases/player_value/validator.py` *after* FSPV rankings have been generated independently from the 10-game sample.

---

## 📚 Technical Documentation & ADRs

- 📝 **[ABSTRACT.md](ABSTRACT.md):** Concise competition abstract (< 300 words).
- 📓 **[submission.ipynb](submission.ipynb):** Reproducible competition notebook (< 2,000 words).
- 📐 **[docs/SPEC.md](docs/SPEC.md):** Complete mathematical specification (BAV state transitions, GraphSAGE aggregation, Input $\times$ Gradient saliency, Voronoi weighting).
- 📋 **[docs/VALIDATION_RESULTS.md](docs/VALIDATION_RESULTS.md):** Full empirical audit and face validity report.
- ⚠️ **[docs/LIMITATIONS.md](docs/LIMITATIONS.md):** Analytical constraints, broadcast extrapolation (~17–24%), sample size considerations, and open-source roadmap.
- 🏛️ **Architecture Decision Records (`docs/adr/`):**
  - [ADR 0001: Analytical Framework: BAV + SCI](docs/adr/0001-analytical-framework-bav-sci.md)
  - [ADR 0002: Spatial Engine Selection](docs/adr/0002-spatial-engine-selection.md)
  - [ADR 0003: GNN Framework: GraphSAGE](docs/adr/0003-gnn-framework-selection.md)
  - [ADR 0004: Data Pipeline Architecture](docs/adr/0004-data-pipeline-architecture.md)
  - [ADR 0005: Validation Strategy](docs/adr/0005-validation-strategy.md)
  - [ADR 0006: Temporal Feature Engineering for BAV](docs/adr/0006-temporal-feature-engineering-bav.md)

---

## 📖 Citations & Acknowledgments

```bibtex
@inproceedings{decroos2019vaep,
  title={Actions Speak Louder than Goals: Valuing Player Actions in Soccer},
  author={Decroos, Tom and Bransen, Lotte and Van Haaren, Jan and Davis, Jesse},
  booktitle={Proceedings of the 25th ACM SIGKDD International Conference on Knowledge Discovery & Data Mining},
  pages={1851--1861},
  year={2019}
}

@article{hamilton2017graphsage,
  title={Inductive Representation Learning on Large Graphs},
  author={Hamilton, William L and Ying, Rex and Leskovec, Jure},
  journal={Advances in Neural Information Processing Systems (NeurIPS)},
  volume={30},
  year={2017}
}

@misc{skillcorner2026opendata,
  author={SkillCorner},
  title={SkillCorner Open Data: Basketball (Liga Endesa ACB 2025-2026)},
  year={2026},
  url={https://github.com/SkillCorner/opendata-basketball}
}
```

Special acknowledgment to **SkillCorner** and **PySport** for releasing the Liga Endesa ACB 2025/2026 open tracking dataset, and to the open-source maintainers of `polars`, `pytorch-geometric`, `xgboost`, `shap`, `floodlight`, `unravelsports`, and `mplbasketball`.

---

## 📄 License

This repository is distributed under the **MIT License**. See [LICENSE](LICENSE) for details.
