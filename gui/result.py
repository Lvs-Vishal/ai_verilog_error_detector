"""
=========================================================
result.py

Result Display Panel

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import tkinter as tk
from tkinter import ttk


class ResultFrame(tk.Frame):

    def __init__(self, parent):

        super().__init__(parent)

        self.configure(bg="white")

        self.create_widgets()

    # -----------------------------------------------------

    def create_widgets(self):

        title = tk.Label(

            self,

            text="Analysis Result",

            font=("Arial", 16, "bold"),

            bg="white",

            fg="navy"

        )

        title.pack(anchor="w", pady=(5, 10))

        self.text = tk.Text(

            self,

            width=120,

            height=28,

            font=("Consolas", 10),

            wrap="word"

        )

        scrollbar = ttk.Scrollbar(

            self,

            orient="vertical",

            command=self.text.yview

        )

        self.text.configure(yscrollcommand=scrollbar.set)

        self.text.pack(side="left", fill="both", expand=True)

        scrollbar.pack(side="right", fill="y")

    # -----------------------------------------------------

    def clear(self):

        self.text.delete(1.0, tk.END)

    # -----------------------------------------------------

    def display(self, result):

        self.clear()

        if result is None:

            self.text.insert(tk.END, "No Result Available")

            return

        # ---------------- Prediction ----------------

        prediction = result.get("prediction", "Unknown")

        confidence = result.get("confidence", 0)

        self.text.insert(tk.END, "========== AI Prediction ==========\n\n")

        self.text.insert(

            tk.END,

            f"Prediction : {prediction}\n"

        )

        self.text.insert(

            tk.END,

            f"Confidence : {confidence:.2f}%\n\n"

        )

        # ---------------- Errors ----------------

        errors = result.get("errors", [])

        self.text.insert(

            tk.END,

            "========== Detected Errors ==========\n\n"

        )

        if len(errors) == 0:

            self.text.insert(

                tk.END,

                "No Errors Found.\n\n"

            )

        else:

            for err in errors:

                self.text.insert(

                    tk.END,

                    f"• {err}\n"

                )

            self.text.insert(tk.END, "\n")

        # ---------------- Features ----------------

        features = result.get("features", {})

        self.text.insert(

            tk.END,

            "========== Extracted Features ==========\n\n"

        )

        if len(features) == 0:

            self.text.insert(

                tk.END,

                "No Features Available\n"

            )

        else:

            for key, value in features.items():

                self.text.insert(

                    tk.END,

                    f"{key:30} : {value}\n"

                )

        self.text.insert(tk.END, "\n")

    # -----------------------------------------------------

    def append_message(self, message):

        self.text.insert(tk.END, message + "\n")

        self.text.see(tk.END)

    # -----------------------------------------------------

    def show_error(self, error_message):

        self.clear()

        self.text.insert(

            tk.END,

            "========== ERROR ==========\n\n"

        )

        self.text.insert(

            tk.END,

            error_message

        )
