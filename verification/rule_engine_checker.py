"""
=========================================================
rule_engine_checker.py

Master Rule Engine for AI Verilog Error Detector

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from verification.syntax_checker import SyntaxChecker
from verification.connection_checker import ConnectionChecker
from verification.logic_checker import LogicChecker
from verification.latch_checker import LatchChecker
from verification.loop_checker import LoopChecker
from parser.parser import Parser


class RuleEngine:

    def __init__(self):

        self.syntax = SyntaxChecker()
        self.connection = ConnectionChecker()
        self.logic = LogicChecker()
        self.latch = LatchChecker()
        self.loop = LoopChecker()

    # --------------------------------------------------

    def verify(self, verilog_file):

        report = {}

        # ----------------------------------------------
        # Syntax Checking
        # ----------------------------------------------

        syntax_result = self.syntax.check(verilog_file)

        report["syntax"] = syntax_result

        # Stop if syntax error exists
        if not syntax_result["status"]:

            report["overall_status"] = "FAILED"

            report["reason"] = "Syntax Error"

            return report

        # ----------------------------------------------
        # Parse AST
        # ----------------------------------------------

        parser = Parser()

        ast = parser.parse_file(verilog_file)

        # ----------------------------------------------
        # Connection
        # ----------------------------------------------

        connection_errors = self.connection.check(ast)

        report["connection_errors"] = connection_errors

        # ----------------------------------------------
        # Logic
        # ----------------------------------------------

        logic_errors = self.logic.check(ast)

        report["logic_errors"] = logic_errors

        # ----------------------------------------------
        # Latch
        # ----------------------------------------------

        latch_errors = self.latch.check(ast)

        report["latch_errors"] = latch_errors

        # ----------------------------------------------
        # Loop
        # ----------------------------------------------

        loop_errors = self.loop.check(ast)

        report["loop_errors"] = loop_errors

        # ----------------------------------------------
        # Final Status
        # ----------------------------------------------

        total_errors = (
            len(connection_errors)
            + len(logic_errors)
            + len(latch_errors)
            + len(loop_errors)
        )

        report["total_errors"] = total_errors

        if total_errors == 0:

            report["overall_status"] = "PASS"

        else:

            report["overall_status"] = "FAIL"

        return report

    # --------------------------------------------------

    def print_report(self, report):

        print("\n")
        print("=" * 60)
        print(" VERILOG VERIFICATION REPORT ")
        print("=" * 60)

        print("Overall Status :", report["overall_status"])

        if "reason" in report:

            print("Reason :", report["reason"])

            return

        print()

        print("Connection Errors :", len(report["connection_errors"]))

        for err in report["connection_errors"]:

            print("  -", err)

        print()

        print("Logic Errors :", len(report["logic_errors"]))

        for err in report["logic_errors"]:

            print("  -", err)

        print()

        print("Latch Errors :", len(report["latch_errors"]))

        for err in report["latch_errors"]:

            print("  -", err)

        print()

        print("Loop Errors :", len(report["loop_errors"]))

        for err in report["loop_errors"]:

            print("  -", err)

        print()

        print("Total Errors :", report["total_errors"])

        print("=" * 60)


# =====================================================
# Test
# =====================================================

if __name__ == "__main__":

    filename = input("Enter Verilog file : ")

    engine = RuleEngine()

    result = engine.verify(filename)

    engine.print_report(result)
