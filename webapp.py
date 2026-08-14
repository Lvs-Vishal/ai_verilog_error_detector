"""
=========================================================
webapp.py

Web UI for the AI Verilog Error Detector.

Wires the existing pipeline together:
    Verilog file
        -> ASTBuilder            (parser/ast_builder.py)
        -> FeatureExtractor      (features/extract_features.py)
        -> RuleEngine            (verification/rule_engine_checker.py)
        -> Predictor             (ai/predict.py)
and serves the result as JSON to the front end in
templates/index.html.

Run with:
    python webapp.py
Then open:
    http://127.0.0.1:5000
=========================================================
"""

import os
import sys
import uuid
import traceback
import tempfile

from flask import Flask, render_template, request, jsonify

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from parser.ast_builder import ASTBuilder
from features.extract_features import FeatureExtractor
from verification.rule_engine_checker import RuleEngine
import joblib

import pandas as pd

# ---------------------------------------------------------
# App setup
# ---------------------------------------------------------

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024  # 2 MB upload cap

if os.environ.get("VERCEL") or os.environ.get("DOCKER_ENV"):
    UPLOAD_DIR = tempfile.gettempdir()
else:
    UPLOAD_DIR = os.path.join(PROJECT_ROOT, "uploads_tmp")
    os.makedirs(UPLOAD_DIR, exist_ok=True)

MODEL_PATH = os.path.join(PROJECT_ROOT, "ai", "model.pkl")
DATASET_DIR = os.path.join(PROJECT_ROOT, "dataset")

# Load the trained model once at startup instead of per-request.
_predictor = None
_predictor_error = None
try:
    _predictor = joblib.load(MODEL_PATH)
except Exception as exc:  # model missing / not trained yet
    _predictor_error = str(exc)

# A curated set of bundled sample files so Vishal can demo the
# tool without needing to go find a .v file first.
SAMPLE_FILES = [
    {"label": "AND gate (correct)", "path": "correct/Gates/and_gate.v"},
    {"label": "2:4 Decoder (correct)", "path": "correct/Combinational/dec2_4.v"},
    {"label": "4-bit Johnson Counter (correct)", "path": "correct/Sequential/4_bit_jhonsoncount.v"},
    {"label": "Decoder with a latch bug", "path": "Incorrect/latch_error/dec2_4_lat.v"},
    {"label": "Full adder with a loop bug", "path": "Incorrect/loop_error/FA_loop.v"},
]


# ---------------------------------------------------------
# Helpers
# ---------------------------------------------------------

def resolve_sample_path(relative_path):
    """
    Turn a relative sample path into a safe absolute path,
    refusing anything that tries to escape dataset/.
    """
    candidate = os.path.realpath(os.path.join(DATASET_DIR, relative_path))
    dataset_real = os.path.realpath(DATASET_DIR)

    if not candidate.startswith(dataset_real + os.sep):
        raise ValueError("Invalid sample path")

    if not os.path.isfile(candidate):
        raise FileNotFoundError("Sample file not found")

    return candidate


def run_pipeline(verilog_path, display_name):
    """
    Runs the full analysis pipeline on a Verilog file already
    saved on disk and returns a JSON-serialisable dict.
    """

    result = {
        "filename": display_name,
        "syntax_ok": True,
        "syntax_error": None,
        "prediction": None,
        "prediction_label": None,
        "confidence": None,
        "model_error": _predictor_error,
        "verification": None,
        "features": None,
    }

    # ---------------- Verification (syntax / connection / logic / latch / loop) ----------------
    try:
        engine = RuleEngine()
        verification_report = engine.verify(verilog_path)
    except Exception:
        verification_report = {
            "overall_status": "FAILED",
            "reason": "Verification engine crashed: " + traceback.format_exc(limit=1),
        }

    result["verification"] = verification_report

    if verification_report.get("overall_status") == "FAILED" and "reason" in verification_report:
        # Syntax error path - AST cannot be built reliably.
        result["syntax_ok"] = False
        result["syntax_error"] = verification_report.get("syntax", {}).get("message")
        result["prediction"] = "syntax_error"
        result["prediction_label"] = "Syntax Error"
        return result

    # ---------------- Parse + Features ----------------
    builder = ASTBuilder()
    ast = builder.build(verilog_path)

    if ast is None:
        result["syntax_ok"] = False
        result["syntax_error"] = builder.get_error()
        result["prediction"] = "syntax_error"
        result["prediction_label"] = "Syntax Error"
        return result

    extractor = FeatureExtractor()
    raw_features = extractor.extract(ast)

    result["features"] = {
        "gates": {
            k: raw_features[k]
            for k in ("AND", "OR", "XOR", "XNOR", "NAND", "NOR", "NOT", "BUF",
                      "LOGICAL_AND", "LOGICAL_OR", "TOTAL_GATES")
        },
        "signals": {
            k: raw_features[k]
            for k in ("inputs", "outputs", "inouts", "wires", "registers", "total_signals")
        },
        "module": {
            "name": raw_features.get("MODULE_NAME", ""),
            "inputs": raw_features.get("INPUTS", 0),
            "outputs": raw_features.get("OUTPUTS", 0),
            "inouts": raw_features.get("INOUTS", 0),
            "wires": raw_features.get("WIRES", 0),
            "registers": raw_features.get("REGISTERS", 0),
            "assign_statements": raw_features.get("ASSIGN_STATEMENTS", 0),
            "always_blocks": raw_features.get("ALWAYS_BLOCKS", 0),
            "module_instances": raw_features.get("MODULE_INSTANCES", 0),
            "total_signals": raw_features.get("TOTAL_SIGNALS", 0),
        },
        "complexity": {
            "if_statements": raw_features.get("IF_STATEMENTS", 0),
            "case_statements": raw_features.get("CASE_STATEMENTS", 0),
            "for_loops": raw_features.get("FOR_LOOPS", 0),
            "while_loops": raw_features.get("WHILE_LOOPS", 0),
            "arithmetic_operations": raw_features.get("ARITHMETIC_OPERATIONS", 0),
            "logic_operations": raw_features.get("LOGIC_OPERATIONS", 0),
            "estimated_complexity": raw_features.get("ESTIMATED_COMPLEXITY", 0),
        },
    }

    # ---------------- AI Prediction ----------------
    if _predictor is not None:
        try:
            df = pd.DataFrame([raw_features]).select_dtypes(include=["int64", "float64", "bool"])
            
            # Align features with expected features if possible
            if hasattr(_predictor, "feature_names_in_"):
                expected = list(_predictor.feature_names_in_)
                for col in expected:
                    if col not in df.columns:
                        df[col] = 0
                df = df[expected]
            
            prediction = _predictor.predict(df)[0]
            probability = None
            if hasattr(_predictor, "predict_proba"):
                probs = _predictor.predict_proba(df)[0]
                classes = _predictor.classes_
                probability = dict(zip(classes, probs))

            result["prediction"] = str(prediction)
            result["prediction_label"] = str(prediction).replace("_", " ").title()

            if probability:
                confidence = {str(k): float(v) for k, v in probability.items()}
                result["confidence"] = dict(
                    sorted(confidence.items(), key=lambda item: item[1], reverse=True)
                )
        except Exception:
            result["model_error"] = "Prediction failed: " + traceback.format_exc(limit=1)

    # Deterministic Override: If RuleEngine verified 0 errors, the file is 100% correct.
    # This prevents the noisy Random Forest model from misclassifying perfectly valid files.
    if verification_report.get("total_errors") == 0:
        result["prediction"] = "correct"
        result["prediction_label"] = "Correct"
        if result["confidence"]:
            result["confidence"] = {"correct": 1.0}

    return result


# ---------------------------------------------------------
# Routes
# ---------------------------------------------------------

@app.route("/")
def index():
    return render_template("index.html", samples=SAMPLE_FILES)


@app.route("/api/analyze", methods=["POST"])
def api_analyze():
    if "verilog_file" not in request.files:
        return jsonify({"error": "No file uploaded."}), 400

    upload = request.files["verilog_file"]

    if upload.filename == "":
        return jsonify({"error": "No file selected."}), 400

    if not upload.filename.lower().endswith(".v"):
        return jsonify({"error": "Please upload a Verilog (.v) file."}), 400

    safe_name = f"{uuid.uuid4().hex}.v"
    saved_path = os.path.join(UPLOAD_DIR, safe_name)
    upload.save(saved_path)

    try:
        result = run_pipeline(saved_path, upload.filename)
        return jsonify(result)
    except Exception:
        return jsonify({
            "error": "Analysis failed unexpectedly.",
            "details": traceback.format_exc(limit=3),
        }), 500
    finally:
        try:
            os.remove(saved_path)
        except OSError:
            pass


@app.route("/api/analyze-sample", methods=["POST"])
def api_analyze_sample():
    data = request.get_json(silent=True) or {}
    relative_path = data.get("path", "")

    try:
        abs_path = resolve_sample_path(relative_path)
    except (ValueError, FileNotFoundError) as exc:
        return jsonify({"error": str(exc)}), 400

    try:
        result = run_pipeline(abs_path, os.path.basename(abs_path))
        return jsonify(result)
    except Exception:
        return jsonify({
            "error": "Analysis failed unexpectedly.",
            "details": traceback.format_exc(limit=3),
        }), 500


if __name__ == "__main__":
    print("\nAI Verilog Error Detector - Web UI")
    print("Open http://127.0.0.1:5000 in your browser\n")
    debug_mode = os.environ.get("FLASK_DEBUG", "0") == "1"
    app.run(debug=debug_mode, host="0.0.0.0", port=5000)
