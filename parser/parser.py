"""
=========================================================
parser.py

Verilog Parser

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os

from pyverilog.vparser.parser import parse


class Parser:
    """
    Verilog Parser using PyVerilog
    """

    def __init__(self):

        self.ast = None
        self.directives = None

    # -----------------------------------------------------

    def parse_file(self, file_path):

        """
        Parse a Verilog (.v) file.

        Parameters
        ----------
        file_path : str

        Returns
        -------
        AST
        """

        if not os.path.exists(file_path):

            raise FileNotFoundError(
                f"File not found : {file_path}"
            )

        self.ast, self.directives = parse([file_path])

        return self.ast

    # -----------------------------------------------------

    def get_ast(self):

        return self.ast

    # -----------------------------------------------------

    def get_directives(self):

        return self.directives

    # -----------------------------------------------------

    def show_ast(self):

        if self.ast is None:

            print("AST not generated.")

            return

        self.ast.show()

    # -----------------------------------------------------

    def save_ast(self, filename="ast_output.txt"):

        if self.ast is None:

            print("AST not generated.")

            return

        import sys

        original_stdout = sys.stdout

        with open(filename, "w", encoding="utf-8") as f:

            sys.stdout = f

            self.ast.show()

            sys.stdout = original_stdout

        print(f"AST saved to {filename}")


# =========================================================
# Testing
# =========================================================

if __name__ == "__main__":

    filepath = input("Enter Verilog File Path : ").strip()

    parser = Parser()

    try:

        parser.parse_file(filepath)

        print("\nAST Generated Successfully.\n")

        parser.show_ast()

    except Exception as e:

        print("\nError")

        print(e)
