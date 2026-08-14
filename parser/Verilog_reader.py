"""
=========================================================
verilog_reader.py

Verilog File Reader

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os


class VerilogReader:
    """
    Reads a Verilog source file.
    """

    def __init__(self, file_path=None):

        self.file_path = file_path
        self.code = ""

    # -----------------------------------------------------

    def set_file(self, file_path):

        """
        Set Verilog file path.
        """

        self.file_path = file_path

    # -----------------------------------------------------

    def exists(self):

        """
        Check whether the file exists.
        """

        if self.file_path is None:
            return False

        return os.path.isfile(self.file_path)

    # -----------------------------------------------------

    def read(self):

        """
        Read Verilog file contents.

        Returns
        -------
        str
            Verilog source code
        """

        if self.file_path is None:

            raise ValueError("Verilog file path is not specified.")

        if not self.exists():

            raise FileNotFoundError(
                f"File not found : {self.file_path}"
            )

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            self.code = file.read()

        return self.code

    # -----------------------------------------------------

    def get_code(self):

        """
        Return previously read source code.
        """

        return self.code

    # -----------------------------------------------------

    def get_filename(self):

        """
        Return only filename.
        """

        if self.file_path is None:
            return ""

        return os.path.basename(self.file_path)

    # -----------------------------------------------------

    def get_directory(self):

        """
        Return directory path.
        """

        if self.file_path is None:
            return ""

        return os.path.dirname(self.file_path)

    # -----------------------------------------------------

    def line_count(self):

        """
        Return total number of lines.
        """

        if self.code == "":
            self.read()

        return len(self.code.splitlines())

    # -----------------------------------------------------

    def character_count(self):

        """
        Return total number of characters.
        """

        if self.code == "":
            self.read()

        return len(self.code)

    # -----------------------------------------------------

    def summary(self):

        """
        Print file information.
        """

        print("\n========== VERILOG FILE ==========\n")

        print(f"Filename        : {self.get_filename()}")
        print(f"Directory       : {self.get_directory()}")
        print(f"Lines           : {self.line_count()}")
        print(f"Characters      : {self.character_count()}")

    # -----------------------------------------------------

    def save_copy(self, output_file):

        """
        Save a copy of the Verilog source.
        """

        if self.code == "":
            self.read()

        with open(output_file, "w", encoding="utf-8") as file:

            file.write(self.code)

        print(f"\nCopy saved to {output_file}")


# =========================================================
# Test
# =========================================================

if __name__ == "__main__":

    filepath = input("Enter Verilog File Path : ").strip()

    try:

        reader = VerilogReader(filepath)

        code = reader.read()

        reader.summary()

        print("\n========== SOURCE ==========\n")

        print(code)

    except Exception as e:

        print("\nError")
        print(e)
