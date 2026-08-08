"""
=========================================================
syntax_checker.py

Checks Verilog syntax using PyVerilog.

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import tempfile

from pyverilog.vparser.parser import parse


class SyntaxChecker:
    """
    Verilog Syntax Checker
    """

    def __init__(self):
        pass

    def check(self, file_path):
        """
        Checks whether the given Verilog file contains syntax errors.

        Returns:
        {
            "status": True/False,
            "error_type": "Syntax Error" or None,
            "message": "...",
            "line": line_number
        }
        """

        if not os.path.exists(file_path):
            return {
                "status": False,
                "error_type": "File Error",
                "message": "File not found",
                "line": None
            }

        try:
            # Parse Verilog
            ast, directives = parse([file_path])

            return {
                "status": True,
                "error_type": None,
                "message": "No Syntax Error",
                "line": None
            }

        except Exception as e:

            line_number = None

            try:
                text = str(e)

                if "line:" in text.lower():
                    part = text.lower().split("line:")[1]
                    line_number = int(part.split()[0])

            except Exception:
                line_number = None

            return {
                "status": False,
                "error_type": "Syntax Error",
                "message": str(e),
                "line": line_number
            }

    def check_code(self, verilog_code):
        """
        Check syntax directly from a Verilog code string.
        """

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".v",
            mode="w",
            encoding="utf-8"
        )

        temp_file.write(verilog_code)
        temp_file.close()

        result = self.check(temp_file.name)

        try:
            os.remove(temp_file.name)
        except Exception:
            pass

        return result

    def print_report(self, result):

        print("\n========== Syntax Report ==========\n")

        if result["status"]:

            print("STATUS      : PASS")
            print("MESSAGE     :", result["message"])

        else:

            print("STATUS      : FAIL")
            print("ERROR TYPE  :", result["error_type"])
            print("LINE        :", result["line"])
            print("MESSAGE     :", result["message"])


if __name__ == "__main__":

    checker = SyntaxChecker()

    file_name = input("Enter Verilog file path : ")

    result = checker.check(file_name)

    checker.print_report(result)
