[![ProoV](https://img.shields.io/badge/ProoV-Project-6C5CE7)](https://projectstudy.in)

# Bahn Delay Predictor: Will My Train Be Late?

This repository is the starting point for a **ProoV Deep Project**. You are a junior
machine-learning engineer building the thing that could have warned a commuter their train
was going to be late. Your job is to build a real, honestly-evaluated **train-delay
predictor** on real German open data, by directing your own AI coding agent (IBM Bob, Claude
Code, Cursor, or Copilot) and catching the mistakes it makes along the way.

## About this ProoV project

This is a real, company-grade challenge from ProoV, an independent virtual
work-experience platform. Read the full brief on
[projectstudy.in](https://projectstudy.in/explore/experience-bahn-delay-predictor), and the
detailed version in [`docs/BRIEF.md`](docs/BRIEF.md).

> **Not affiliated / illustrative.** This is an independent, ProoV-owned educational case
> study. It uses **real German open data** (Deutsche Bahn punctuality data + Deutscher
> Wetterdienst weather observations) under nominative fair use, and it is **not affiliated
> with, endorsed by, or sponsored by** Deutsche Bahn AG or the Deutscher Wetterdienst. **IBM
> Bob** is a recommended AI coding tool; this project is not affiliated with IBM.

## What a strong submission looks like

A strong submission trains a real scikit-learn classifier and evaluates it **honestly** on a
**TIME-ordered** train/test split: earlier dates train, later dates test, never a random
split, because a random split lets the model peek at the future. It is compared honestly against the
dumb baseline ("always predict on-time" + the historical late-rate), and it **headlines
recall and precision on the "late" class**, not bare accuracy: an "always on-time" model
already scores around 90% accuracy while catching zero late trains, so bare accuracy is a
trap on this data.

The cleaning and feature work underneath that number has to be **leakage-free**: cancelled
trains are dropped or flagged, never counted as on-time; the target is `late_gt_5` (delay
strictly greater than 5 minutes, since Deutsche Bahn counts under 6 minutes as on time); and
every feature is something you would actually know **before** the train departs (hour,
weekday, train type, station, weather forecast, a public-holiday flag), never a column like
the actual arrival time that only exists after the outcome.

The repository itself is honest: a runnable README with **data attribution** to Deutsche
Bahn and the Deutscher Wetterdienst (CC BY 4.0) plus the **not-affiliated disclaimer**, a
model card with **real numbers and real limitations** (no 99%-accuracy over-claims), some
tests, and a commit history that shows real, attributable work from every teammate.
Alongside the repo you write a short **Findings & Decisions brief** (exported to PDF at
submit) that owns the judgment calls: the threshold you set and what it costs the commuter,
the metric you picked and why, and one concrete thing your AI agent got wrong that you had
to catch and override.

A hollow submission does the opposite: it reports bare accuracy, uses a random split, leaves
cancellations mixed into the on-time rate, over-claims in the README, and ships a brief that
describes work the repo doesn't actually contain.

## Your team

This is a **team Deep Project**, up to 4 people. Fill in this table as you go; it's the
README-side mirror of the individual contribution statement ProoV collects from every member
at submit, and it should tell the same story as your commit history.

| Name | GitHub handle | Role on this build | What I contributed |
|---|---|---|---|
| _e.g. Jane Doe_ | _@janedoe_ | _e.g. data cleaning + features_ | _e.g. wrote load_clean.py, found the cancellation leak_ |
| | | | |
| | | | |
| | | | |

## Getting started

This is a Python project. From the repo root:

```bash
# 1. Create and activate a virtual environment
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Data: data/bahn_delays.csv (the briefing's practice slice) is bundled so the
#    pipeline runs on day zero; for your final numbers, pull a real cut (data/SOURCES.md)
#    then run the pipeline module by module:
python -m src.load_clean          # LOAD + CLEAN: honest on-time rate, target defined
python -m src.features            # FEATURES: leakage-free feature matrix
python -m src.train                # TRAIN: classifier on a time-ordered split
python -m src.evaluate              # EVALUATE: recall/precision on "late", honest baseline comparison
```

The four `src/` modules ship as **stubs with docstrings and `TODO`s**; the build is yours.
Point your AI coding agent at them and work module by module, and re-run
`python -m src.evaluate` after every real change so you always know your honest number.

### Where your starting data lives

Everything you need to start is in [`data/`](data/):

| File | What it is |
|---|---|
| `data/bahn_delays.csv` | The declared-synthetic practice slice from the briefing (schema-matched to the real data). Bundled so your pipeline runs end to end on day zero; your final numbers should come from a real cut. |
| `data/SOURCES.md` | Where to get the real dataset (Deutsche Bahn open punctuality data on Hugging Face, CC BY 4.0, plus Deutscher Wetterdienst weather, CC BY 4.0), and how to cut a workable slice. **Start here.** |
| `data/sample_slice_schema.md` | The exact column schema your `load_clean.py` should expect, matching the in-app practice slice. |

Trained model artifacts go in [`models/`](models/) (git-tracked so the grader can see what you
shipped, but keep large binaries out; a small `.pkl`/`.joblib` is fine). Your written brief
lives in [`docs/`](docs/): see [`docs/BRIEF.md`](docs/BRIEF.md) for the challenge and
[`docs/FINDINGS_AND_DECISIONS.md`](docs/FINDINGS_AND_DECISIONS.md) for the brief skeleton you
fill in and export to PDF at submit.

### Pointing your AI coding agent at it

You direct an AI coding agent, **IBM Bob** (30-day student access:
`https://ibm.biz/student-bobathon`), **Claude Code**, **Cursor**, or **Copilot**, to build
this *with* you. A good first move is to open the repo in your agent and ask it to read
`README.md`, `docs/BRIEF.md`, and `data/SOURCES.md`, then help you design the LOAD → CLEAN →
FEATURES → TRAIN → EVALUATE loop. Watch for the same three mistakes a fast-but-fallible agent
tends to make on this problem: counting cancellations as on-time, defaulting to a random
train/test split, and writing a README that over-claims accuracy. You stay the engineer: you
catch those, you decide the threshold, and you own the result. See
[`CONTRIBUTING.md`](CONTRIBUTING.md) for the habit that keeps a team submission honest.

---

*Built as a ProoV Deep Project · case study on German rail punctuality · real open data under
nominative fair use · not affiliated with Deutsche Bahn AG or IBM.*
