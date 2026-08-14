"""
predict.py
AI Verilog Error Detector - Prediction Module
"""

import os
import sys
import traceback
import joblib
import pandas as pd

from parser.ast_builder import ASTBuilder
from features.extract_features import FeatureExtractor


MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model.pkl"
)


class VerilogPredictor:

    def __init__(self, model_path=MODEL_PATH):

        self.model_path = model_path

        if not os.path.exists(self.model_path):
            raise FileNotFoundError(
                f"Model not found: {self.model_path}"
            )

        self.model = joblib.load(self.model_path)

        print(f"\nModel loaded from : {self.model_path}")

    # -----------------------------------------------------

    def validate_file(self, verilog_file):

        if not os.path.exists(verilog_file):
            raise FileNotFoundError(
                f"Verilog file not found:\n{verilog_file}"
            )

        if not verilog_file.lower().endswith(
            (".v", ".sv", ".vh")
        ):
            raise ValueError(
                "Input file must be a Verilog/SystemVerilog file."
            )

    # -----------------------------------------------------

    def parse_file(self, verilog_file):

        print(
            f"\nReading Verilog file : {verilog_file}"
        )

        builder = ASTBuilder()

        ast = builder.build(verilog_file)

        if ast is None:
            raise ValueError(
                "AST generation failed."
            )

        print("AST generated successfully.")

        return ast

    # -----------------------------------------------------

    def extract_features(self, ast):

        print("\nExtracting features...")

        extractor = FeatureExtractor()

        features = extractor.extract(ast)

        if not features:
            raise ValueError(
                "No features were extracted from the Verilog file."
            )

        print(
            f"Features extracted : {len(features)}"
        )

        return features

    # -----------------------------------------------------

    def prepare_dataframe(self, features):

        dataframe = pd.DataFrame([features])

        print(
            f"Prediction feature count : "
            f"{len(dataframe.columns)}"
        )

        # -------------------------------------------------
        # Get feature names expected by the trained model
        # -------------------------------------------------

        expected_features = None

        if hasattr(self.model, "feature_names_in_"):

            expected_features = list(
                self.model.feature_names_in_
            )

        # -------------------------------------------------
        # Align prediction features with training features
        # -------------------------------------------------

        if expected_features is not None:

            for column in expected_features:

                if column not in dataframe.columns:

                    dataframe[column] = 0

            dataframe = dataframe[
                expected_features
            ]

        return dataframe

    # -----------------------------------------------------

    def predict(self, verilog_file):

        self.validate_file(verilog_file)

        try:

            # ---------------------------------------------
            # Parse
            # ---------------------------------------------

            ast = self.parse_file(
                verilog_file
            )

            # ---------------------------------------------
            # Feature extraction
            # ---------------------------------------------

            features = self.extract_features(
                ast
            )

            # ---------------------------------------------
            # Show features for debugging
            # ---------------------------------------------

            print("\nExtracted Features:")

            for name, value in features.items():

                print(
                    f"{name:30} : {value}"
                )

            # ---------------------------------------------
            # Convert to DataFrame
            # ---------------------------------------------

            dataframe = self.prepare_dataframe(
                features
            )

            print(
                "\nFeatures sent to AI model."
            )

            # ---------------------------------------------
            # Prediction
            # ---------------------------------------------

            prediction = self.model.predict(
                dataframe
            )[0]

            # ---------------------------------------------
            # Probability
            # ---------------------------------------------

            probabilities = None

            if hasattr(
                self.model,
                "predict_proba"
            ):

                probabilities = (
                    self.model.predict_proba(
                        dataframe
                    )[0]
                )

            # ---------------------------------------------
            # Display result
            # ---------------------------------------------

            print("\n")
            print("=" * 50)
            print(
                "       AI VERILOG ERROR DETECTOR"
            )
            print("=" * 50)

            print(
                f"\nInput File : {verilog_file}"
            )

            print(
                f"\nDetected Error : {prediction}"
            )

            # ---------------------------------------------
            # Confidence
            # ---------------------------------------------

            if probabilities is not None:

                print("\nConfidence\n")

                classes = self.model.classes_

                probability_pairs = list(
                    zip(
                        classes,
                        probabilities
                    )
                )

                probability_pairs.sort(
                    key=lambda x: x[1],
                    reverse=True
                )

                for label, probability in probability_pairs:

                    print(
                        f"{str(label):25} : "
                        f"{probability * 100:.2f}%"
                    )

            print("\n" + "=" * 50)

            return prediction

        except Exception:

            print("\nERROR")
            traceback.print_exc()

            return None


# =========================================================
# Command Line Interface
# =========================================================

def main():

    if len(sys.argv) < 2:

        print(
            "\nUsage:"
        )

        print(
            'python -m ai.predict "path_to_verilog_file.v"'
        )

        print(
            "\nExample:"
        )

        print(
            'python -m ai.predict '
            '"C:\\Users\\Maran\\Desktop\\test_design.v"'
        )

        return

    verilog_file = sys.argv[1]

    predictor = VerilogPredictor()

    predictor.predict(
        verilog_file
    )


# =========================================================

if __name__ == "__main__":

    main()
