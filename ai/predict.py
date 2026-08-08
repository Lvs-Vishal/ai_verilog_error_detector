"""
=========================================================
predict.py

Prediction Module
AI Verilog Error Detector

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import pandas as pd

from ai.classifier import VerilogClassifier


class Predictor:

    def __init__(self,
                 model_path="ai/model.pkl"):

        self.classifier = VerilogClassifier(model_path)

        self.classifier.load_model()

    # -----------------------------------------------------

    def predict_from_dataframe(self, dataframe):

        """
        Predict from pandas DataFrame
        """

        prediction = self.classifier.predict(dataframe)

        probability = self.classifier.predict_probability(dataframe)

        return prediction, probability

    # -----------------------------------------------------

    def predict_from_csv(self, csv_file):

        """
        Predict from CSV file
        """

        if not os.path.exists(csv_file):

            raise FileNotFoundError(

                f"CSV file not found : {csv_file}"

            )

        df = pd.read_csv(csv_file)

        # Remove label column if present

        if "label" in df.columns:

            df = df.drop(columns=["label"])

        # Remove non-numeric columns

        df = df.select_dtypes(

            include=["int64", "float64", "bool"]

        )

        prediction = self.classifier.predict(df)

        probability = self.classifier.predict_probability(df)

        return prediction, probability

    # -----------------------------------------------------

    def print_prediction(self,
                         prediction,
                         probability=None):

        print("\n===================================")

        print("Prediction Result")

        print("===================================\n")

        print(f"Detected Error : {prediction}")

        if probability is not None:

            print("\nConfidence")

            print("----------------------")

            for key, value in probability.items():

                print(f"{key:25}: {value*100:.2f}%")

    # -----------------------------------------------------

    def predict(self, feature_source):

        """
        Automatically detect whether the input
        is a CSV file or DataFrame.
        """

        if isinstance(feature_source, str):

            prediction, probability = self.predict_from_csv(

                feature_source

            )

        elif isinstance(feature_source, pd.DataFrame):

            prediction, probability = self.predict_from_dataframe(

                feature_source

            )

        else:

            raise TypeError(

                "Input must be CSV path or pandas DataFrame."

            )

        self.print_prediction(

            prediction,

            probability

        )

        return prediction


# =========================================================

if __name__ == "__main__":

    predictor = Predictor(

        model_path="ai/model.pkl"

    )

    try:

        predictor.predict(

            "dataset/features.csv"

        )

    except Exception as error:

        print("\nERROR")

        print(error)
