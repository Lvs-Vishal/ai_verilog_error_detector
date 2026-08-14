"""
=========================================================
latch_checker.py

Detects possible latch inference in Verilog RTL.

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    Always,
    IfStatement,
    CaseStatement,
    Block
)


class LatchChecker:

    def __init__(self):

        self.reset()

    # -------------------------------------------------

    def reset(self):

        self.errors = []

        self.always_count = 0

    # -------------------------------------------------

    def check(self, ast):

        """
        Returns a list of possible latch inference warnings.
        """

        self.reset()

        self._visit(ast)

        return self.errors

    # -------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # -----------------------------------------
        # Always Block
        # -----------------------------------------

        if isinstance(node, Always):

            self.always_count += 1

        # -----------------------------------------
        # IF without ELSE
        # -----------------------------------------

        elif isinstance(node, IfStatement):

            if node.false_statement is None:

                self.errors.append(
                    "Possible Latch : IF statement has no ELSE branch."
                )

        # -----------------------------------------
        # CASE statement without DEFAULT
        # -----------------------------------------

        elif isinstance(node, CaseStatement):

            has_default = False

            for case in node.caselist:

                if case.cond is None:

                    has_default = True
                    break

            if not has_default:

                self.errors.append(
                    "Possible Latch : CASE statement has no DEFAULT."
                )

        # -----------------------------------------
        # Recursive Traversal
        # -----------------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # -------------------------------------------------

    def has_latch(self):

        return len(self.errors) > 0

    # -------------------------------------------------

    def summary(self):

        print("\n========== Latch Checker ==========\n")

        if not self.errors:

            print("No latch inference detected.")

        else:

            for i, err in enumerate(self.errors, 1):

                print(f"{i}. {err}")


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    print("Latch Checker Loaded Successfully")
