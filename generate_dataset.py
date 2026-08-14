"""
==========================================================
generate_dataset.py

Generates dataset/features.csv automatically
from all Verilog files.

Author : Mani
Project : AI Verilog Error Detector
==========================================================
"""

import os
import pandas as pd
import traceback

from parser.ast_builder import ASTBuilder
from features.extract_features import FeatureExtractor

# ----------------------------------------------------------

DATASET_FOLDER = "dataset"

OUTPUT_CSV = os.path.join(DATASET_FOLDER, "features.csv")

# ----------------------------------------------------------

builder = ASTBuilder()
extractor = FeatureExtractor()

dataset = []

# ----------------------------------------------------------

print("=" * 60)
print("Generating AI Dataset")
print("=" * 60)

for root, dirs, files in os.walk(DATASET_FOLDER):

    for file in files:

        if not file.endswith(".v"):
            continue

        filepath = os.path.join(root, file)

        print(f"Processing : {filepath}")

        try:

            ast = builder.build(filepath)

            features = extractor.extract(ast)

            # ------------------------------------------
            # Label
            # ------------------------------------------

            relative = os.path.relpath(root, DATASET_FOLDER)

            parts = relative.split(os.sep)

            if parts[0].lower() == "correct":

                label = "correct"

            else:

                if len(parts) >= 2:
                    label = parts[1]
                else:
                    label = "incorrect"

            # ------------------------------------------

            features["label"] = label

            features["file_name"] = file

            dataset.append(features)

        except Exception as e:

            print(f"FAILED : {filepath}")

            print(e)

            traceback.print_exc()

# ----------------------------------------------------------

df = pd.DataFrame(dataset)

df.to_csv(OUTPUT_CSV, index=False)

print()

print("=" * 60)

print("Dataset Generation Completed")

print(f"Samples : {len(df)}")

print(f"Saved : {OUTPUT_CSV}")

print("=" * 60)
