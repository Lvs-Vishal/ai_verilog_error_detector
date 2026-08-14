"""
=========================================================
classifier.py

Machine Learning Classifier Wrapper

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import joblib


class VerilogClassifier:

    """
    Wrapper class for loading and using
    the trained AI model.
    """

    def __init__(self, model_path="ai/model.pkl"):

        self.model_path = model_path
        self.model = None

    # --------------------------------------------------

    def load_model(self):

        """
        Load trained model from disk
        """

        if not os.path.exists(self.model_path):

            raise FileNotFoundError(
                f"Model not found : {self.model_path}"
            )

        self.model = joblib.load(self.model_path)

        print(f"\nModel loaded from : {self.model_path}")

    # --------------------------------------------------

    def predict(self, feature_vector):

        """
        Predict the class label
        """

        if self.model is None:

            self.load_model()

        prediction = self.model.predict(feature_vector)

        return prediction[0]

    # --------------------------------------------------

    def predict_probability(self, feature_vector):

        """
        Predict class probabilities
        """

        if self.model is None:

            self.load_model()

        if hasattr(self.model, "predict_proba"):

            probabilities = self.model.predict_proba(feature_vector)

            classes = self.model.classes_

            return dict(zip(classes, probabilities[0]))

        return None

    # --------------------------------------------------

    def get_classes(self):

        """
        Return available class labels
        """

        if self.model is None:

            self.load_model()

        return list(self.model.classes_)

    # --------------------------------------------------

    def model_info(self):

        """
        Print model information
        """

        if self.model is None:

            self.load_model()

        print("\n========== MODEL INFORMATION ==========\n")

        print("Model Type :", type(self.model).__name__)

        if hasattr(self.model, "classes_"):

            print("Classes    :", list(self.model.classes_))

        if hasattr(self.model, "n_features_in_"):

            print("Features   :", self.model.n_features_in_)

    # --------------------------------------------------

    def is_loaded(self):

        return self.model is not None


# =====================================================

if __name__ == "__main__":

    classifier = VerilogClassifier()

    try:

        classifier.load_model()

        classifier.model_info()

    except Exception as error:

        print(error)
