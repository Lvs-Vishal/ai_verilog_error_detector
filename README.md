# AI Verilog Error Detector

An AI-assisted static analysis tool for Verilog RTL. It parses a `.v` file
with PyVerilog, extracts gate/signal/module/complexity features from the
AST, runs deterministic verification checks (syntax, connection, logic,
latch, loop), and scores the design with a trained Random Forest
classifier across seven categories: `correct`, `syntax_error`,
`logic_error`, `connection_error`, `latch_error`, `loop_error`,
`multiple_error`.

It's an **AI-assisted** detector, not a replacement for simulation or
formal verification — see the Limitations section below.

## Setup

```bash
# 1. System dependency: Icarus Verilog (used by PyVerilog for preprocessing)
sudo apt-get install iverilog      # Linux
brew install icarus-verilog        # macOS
# Windows: install from http://bleyer.org/icarus/ and add its bin/ to PATH
iverilog -V                        # confirm it's on PATH

# 2. Python dependencies
pip install -r requirements.txt
```

## Running the web UI

```bash
python webapp.py
```

Then open **http://127.0.0.1:5000**. Drag in a `.v` file, or click one of
the bundled sample chips to see a result immediately. The page shows:

- an **LED status strip** — one indicator per verification check (syntax,
  connection, logic, latch, loop) — pass/fail/skipped
- the **AI prediction** with the classifier's confidence across all seven
  classes
- the **verification detail** — the specific issues each checker found
- **feature readouts** — gate counts, signal/module info, and RTL
  complexity metrics, exactly as extracted for the model

## Running the desktop (Tkinter) app

The original Tkinter GUI still works:

```bash
python main_desktop.py
```

(On some Linux distros Tkinter isn't installed by default —
`sudo apt-get install python3-tk` if you get a `ModuleNotFoundError`.)

## Command-line pipeline

```bash
python generate_dataset.py          # rebuild dataset/features.csv
python -m ai.train                  # retrain ai/model.pkl
python -m ai.predict                # predict on dataset/features.csv
```

## Project layout

```
ai/            classifier wrapper, training, prediction
dataset/       correct/ and Incorrect/ Verilog samples + features.csv
features/      gate/wire/module/complexity feature extractors
graph/         dataflow & dependency graph builders
gui/           Tkinter desktop GUI (app.py / upload.py / result.py)
parser/        Verilog reader + PyVerilog AST builder
reports/       HTML/PDF report generation
static/        web UI CSS/JS
templates/     web UI HTML
utils/         file/logging helpers
verification/  syntax, connection, logic, latch, loop checkers + rule engine
webapp.py      Flask entry point for the web UI
main_desktop.py entry point for the Tkinter desktop app
```

## Known limitations (worth knowing before you demo this)

- **Small training set.** `dataset/features.csv` has 174 samples across 7
  classes — expect low-confidence, sometimes wrong predictions on designs
  that don't closely resemble the training examples. A plain, correct AND
  gate can currently score higher on `connection_error` than `correct`.
- **The rule-based checkers and the ML model can disagree**, and that's
  by design — the loop checker only catches direct/indirect
  self-referencing assignments, so it can miss loops the classifier still
  picks up from structural features (and vice versa).
- **Some `syntax_error`-labeled dataset samples parse successfully** under
  PyVerilog (they use undeclared identifiers as case labels, which is a
  *semantic* problem PyVerilog doesn't reject at the syntax level) — so
  the syntax checker will report PASS on them even though the file is
  labeled as a syntax error and the model may still (correctly) call it
  one from structural cues.
- Structural features can't prove functional correctness — two designs
  with similar gate/signal counts can behave completely differently.

## Fixed during this pass

A few import mismatches were blocking the pipeline from running at all;
they're fixed in this copy:

- `ai/classifer.py` → renamed to `ai/classifier.py` (the module `ai/predict.py` imports)
- `verification/syntex_checker.py` → `verification/syntax_checker.py`
- `verification/Connection_checker.py` → `verification/connection_checker.py`
- `verification/rule_engine_checker.py` now imports `parser.parser.Parser` instead of the
  non-existent `parser.paraser.VerilogParser`, and calls `Parser().parse_file(...)`
- `main_desktop.py` (previously `main.py/main.py`) now imports the correct class name,
  `AIVerilogGUI`
- `main.py/`, `requirements.txt/`, and `README.md/` were folders containing a same-named
  file each (likely an accidental commit) — flattened into normal files
