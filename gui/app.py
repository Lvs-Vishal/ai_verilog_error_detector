"""
=========================================================
app.py

Main GUI Application

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import tkinter as tk
from tkinter import ttk

from gui.upload import UploadFrame
from gui.result import ResultFrame


class AIVerilogGUI(tk.Tk):

    def __init__(self):

        super().__init__()

        self.title("AI Verilog Error Detector")

        self.geometry("1100x700")

        self.minsize(900, 600)

        self.configure(bg="white")

        self.selected_file = None

        self._create_widgets()

    # -----------------------------------------------------

    def _create_widgets(self):

        title = tk.Label(

            self,

            text="AI Verilog Error Detector",

            font=("Arial", 22, "bold"),

            bg="white",

            fg="navy"

        )

        title.pack(pady=10)

        subtitle = tk.Label(

            self,

            text="Automatic Verilog Error Detection using Machine Learning",

            font=("Arial", 11),

            bg="white",

            fg="gray"

        )

        subtitle.pack()

        separator = ttk.Separator(self, orient="horizontal")

        separator.pack(fill="x", padx=10, pady=10)

        self.upload_frame = UploadFrame(

            self,

            self.file_selected

        )

        self.upload_frame.pack(

            fill="x",

            padx=20,

            pady=10

        )

        self.result_frame = ResultFrame(self)

        self.result_frame.pack(

            fill="both",

            expand=True,

            padx=20,

            pady=10

        )

        bottom = tk.Frame(self, bg="white")

        bottom.pack(fill="x", pady=10)

        self.status = tk.Label(

            bottom,

            text="Ready",

            anchor="w",

            bg="white",

            fg="green"

        )

        self.status.pack(

            side="left",

            padx=10

        )

    # -----------------------------------------------------

    def file_selected(self, filename):

        self.selected_file = filename

        self.status.config(

            text=f"Selected File : {filename}",

            fg="blue"

        )

        self.result_frame.clear()

    # -----------------------------------------------------

    def show_result(self, result):

        self.result_frame.display(result)

        self.status.config(

            text="Analysis Completed",

            fg="green"

        )


if __name__ == "__main__":

    app = AIVerilogGUI()

    app.mainloop()
