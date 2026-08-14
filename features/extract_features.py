"""
=========================================================
extract_features.py

Master Feature Extraction Module

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import pandas as pd
import traceback

from features.gate_counter import GateCounter
from features.wire_counter import WireCounter
from features.module_features import ModuleFeatures
from features.complexity import ComplexityAnalyzer


class FeatureExtractor:

    def __init__(self):

        self.gate_counter = GateCounter()

        self.wire_counter = WireCounter()

        self.module_features = ModuleFeatures()

        self.complexity = ComplexityAnalyzer()

    # --------------------------------------------------

    def extract(self, ast):
        """
        Extract all features from the AST.
        """

        features = {}

        # ---------------- Gate Features ----------------

        gate_features = self.gate_counter.count(ast)

        features.update(gate_features)

        # ---------------- Wire Features ----------------

        wire_features = self.wire_counter.count(ast)

        features.update(wire_features)

        # ---------------- Module Features ----------------

        module_features = self.module_features.extract(ast)

        features.update(module_features)

        # ---------------- Complexity Features ----------------

        complexity_features = self.complexity.analyze(ast)

        features.update(complexity_features)

        return features

    # --------------------------------------------------

    def to_dataframe(self, features):
        """
        Convert dictionary into Pandas DataFrame.
        """

        return pd.DataFrame([features])

    # --------------------------------------------------

    def save_csv(self, features, filename):
        """
        Save extracted features into CSV.
        """

        df = self.to_dataframe(features)

        df.to_csv(filename, index=False)

        print(f"\nFeatures saved to : {filename}")

    # --------------------------------------------------

    def print_features(self, features):
        """
        Print extracted features.
        """

        print("\n========== FEATURE SUMMARY ==========\n")

        for key, value in features.items():

            print(f"{key:30} : {value}")


# ==========================================================
# Standalone Testing
# ==========================================================

if __name__ == "__main__":

    from parser.ast_builder import ASTBuilder

    FILE = "dataset/correct/Gates/and_gate.v"

    try:

        # Build AST

        builder = ASTBuilder()
        ast = builder.build(FILE)

        # Extract Features

        extractor = FeatureExtractor()

        features = extractor.extract(ast)

        extractor.print_features(features)

        extractor.save_csv(features, "features_output.csv")

    except Exception as error:

        traceback.print_exc()
