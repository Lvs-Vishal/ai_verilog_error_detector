"""
=========================================================
upload.py

Upload Panel

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import tkinter as tk
from tkinter import filedialog, messagebox


class UploadFrame(tk.Frame):

    def __init__(self, parent, callback=None):

        super().__init__(parent)

        self.callback = callback

        self.selected_file = None

        self.configure(bg="white")

        self.create_widgets()

    # --------------------------------------------------

    def create_widgets(self):

        title = tk.Label(

            self,

            text="Select Verilog File",

            font=("Arial", 14, "bold"),

            bg="white",

            fg="navy"

        )

        title.pack(anchor="w", pady=(5, 10))

        frame = tk.Frame(self, bg="white")

        frame.pack(fill="x")

        self.filename_var = tk.StringVar()

        self.entry = tk.Entry(

            frame,

            textvariable=self.filename_var,

            font=("Arial", 10),

            state="readonly",

            width=80

        )

        self.entry.pack(

            side="left",

            fill="x",

            expand=True,

            padx=(0, 10)

        )

        browse_btn = tk.Button(

            frame,

            text="Browse",

            width=12,

            bg="#007ACC",

            fg="white",

            command=self.browse_file

        )

        browse_btn.pack(side="left")

        info = tk.Label(

            self,

            text="Supported File Type : *.v",

            font=("Arial", 9),

            bg="white",

            fg="gray"

        )

        info.pack(anchor="w", pady=5)

    # --------------------------------------------------

    def browse_file(self):

        filename = filedialog.askopenfilename(

            title="Select Verilog File",

            filetypes=[

                ("Verilog Files", "*.v"),

                ("All Files", "*.*")

            ]

        )

        if filename == "":

            return

        if not filename.lower().endswith(".v"):

            messagebox.showerror(

                "Invalid File",

                "Please select a Verilog (.v) file."

            )

            return

        self.selected_file = filename

        self.filename_var.set(filename)

        if self.callback is not None:

            self.callback(filename)

    # --------------------------------------------------

    def get_file(self):

        return self.selected_file

    # --------------------------------------------------

    def clear(self):

        self.selected_file = None

        self.filename_var.set("")

    # --------------------------------------------------

    def file_exists(self):

        if self.selected_file is None:

            return False

        return os.path.exists(self.selected_file)

    # --------------------------------------------------

    def get_filename(self):

        if self.selected_file is None:

            return ""

        return os.path.basename(self.selected_file)

    # --------------------------------------------------

    def get_directory(self):

        if self.selected_file is None:

            return ""

        return os.path.dirname(self.selected_file)
