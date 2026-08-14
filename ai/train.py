"""
=========================================================
train.py

Train Machine Learning Model
for AI Verilog Error Detector

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)


class ModelTrainer:

    def __init__(
            self,
            dataset_path="dataset/features.csv",
            model_path="ai/model.pkl"
    ):

        self.dataset_path = dataset_path
        self.model_path = model_path

        self.model = RandomForestClassifier(
            n_estimators=200,
            random_state=42
        )

    # -----------------------------------------------------

    def load_dataset(self):

        if not os.path.exists(self.dataset_path):

            raise FileNotFoundError(
                f"\nDataset not found : {self.dataset_path}"
            )

        df = pd.read_csv(self.dataset_path)

        print("\nDataset Loaded Successfully")

        print("Total Samples :", len(df))

        print("Columns :", len(df.columns))

        return df

    # -----------------------------------------------------

    def preprocess(self, dataframe):

        if "label" not in dataframe.columns:

            raise ValueError(
                "\nDataset must contain 'label' column."
            )

        X = dataframe.drop(columns=["label"])

        # Remove text columns automatically
        X = X.select_dtypes(
            include=["int64", "float64", "bool"]
        )

        y = dataframe["label"]

        X_train, X_test, y_train, y_test = train_test_split(
            X,
            y,
            test_size=0.20,
            random_state=42,
            stratify=y
        )
        
        # -----------------------------------------------------
        # Data Augmentation (Oversampling) on Training Set Only
        # -----------------------------------------------------
        train_df = pd.concat([X_train, y_train], axis=1)
        max_size = train_df['label'].value_counts().max()
        balanced_dfs = [train_df]
        
        for class_index, group in train_df.groupby('label'):
            if len(group) < max_size:
                oversampled = group.sample(max_size - len(group), replace=True, random_state=42)
                balanced_dfs.append(oversampled)
        
        train_df = pd.concat(balanced_dfs).sample(frac=1, random_state=42).reset_index(drop=True)
        
        X_train = train_df.drop(columns=["label"])
        y_train = train_df["label"]

        return X_train, X_test, y_train, y_test

    # -----------------------------------------------------

    def train(self):

        dataframe = self.load_dataset()

        X_train, X_test, y_train, y_test = \
            self.preprocess(dataframe)

        print("\nTraining Random Forest Model...\n")

        self.model.fit(

            X_train,

            y_train

        )

        prediction = self.model.predict(X_test)

        accuracy = accuracy_score(

            y_test,

            prediction

        )

        print("===================================")

        print(f"Accuracy : {accuracy*100:.2f}%")

        print("===================================\n")

        print("Classification Report\n")

        print(

            classification_report(

                y_test,

                prediction

            )

        )

        print("Confusion Matrix\n")

        print(

            confusion_matrix(

                y_test,

                prediction

            )

        )

        self.save_model()

    # -----------------------------------------------------

    def save_model(self):

        directory = os.path.dirname(self.model_path)

        if directory != "":

            os.makedirs(

                directory,

                exist_ok=True

            )

        joblib.dump(

            self.model,

            self.model_path

        )

        print("\nModel Saved Successfully")

        print(

            f"Location : {self.model_path}"

        )


# =========================================================

if __name__ == "__main__":

    trainer = ModelTrainer(

        dataset_path="dataset/features.csv",

        model_path="ai/model.pkl"

    )

    trainer.train()
