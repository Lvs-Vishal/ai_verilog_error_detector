"""
=========================================================
loop_checker.py

Detects possible combinational loops in Verilog RTL.

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    Assign,
    BlockingSubstitution,
    NonblockingSubstitution,
    Identifier,
)


class LoopChecker:

    def __init__(self):

        self.reset()

    # -------------------------------------------------

    def reset(self):

        self.errors = []

        self.assignments = {}

    # -------------------------------------------------

    def check(self, ast):

        """
        Check the AST for possible combinational loops.
        """

        self.reset()

        self._visit(ast)

        self._detect_loops()

        return self.errors

    # -------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ------------------------------------------
        # Continuous Assignment
        # assign a = b;
        # ------------------------------------------

        if isinstance(node, Assign):

            left = self._get_identifier(node.left)

            right = self._collect_identifiers(node.right)

            if left:

                self.assignments[left] = right

        # ------------------------------------------
        # Blocking Assignment
        # a = b;
        # ------------------------------------------

        elif isinstance(node, BlockingSubstitution):

            left = self._get_identifier(node.left)

            right = self._collect_identifiers(node.right)

            if left:

                self.assignments[left] = right

        # ------------------------------------------
        # Non Blocking Assignment
        # a <= b;
        # ------------------------------------------

        elif isinstance(node, NonblockingSubstitution):

            left = self._get_identifier(node.left)

            right = self._collect_identifiers(node.right)

            if left:

                self.assignments[left] = right

        # ------------------------------------------
        # Recursive Traversal
        # ------------------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # -------------------------------------------------

    def _get_identifier(self, node):

        if isinstance(node, Identifier):

            return node.name

        return None

    # -------------------------------------------------

    def _collect_identifiers(self, node):

        identifiers = []

        if node is None:

            return identifiers

        if isinstance(node, Identifier):

            identifiers.append(node.name)

        elif isinstance(node, Node):

            for child in node.children():

                identifiers.extend(
                    self._collect_identifiers(child)
                )

        return identifiers

    # -------------------------------------------------

    def _detect_loops(self):

        """
        Detect direct and indirect loops.
        """

        # ---------------------------------------
        # Direct Loop
        # assign a = a;
        # ---------------------------------------

        for signal, depends in self.assignments.items():

            if signal in depends:

                self.errors.append(

                    f"Direct Combinational Loop : {signal} depends on itself."

                )

        # ---------------------------------------
        # Indirect Loop
        # a=b
        # b=a
        # ---------------------------------------

        for signal, depends in self.assignments.items():

            for dep in depends:

                if dep in self.assignments:

                    if signal in self.assignments[dep]:

                        self.errors.append(

                            f"Indirect Combinational Loop : {signal} <-> {dep}"

                        )

    # -------------------------------------------------

    def has_loop(self):

        return len(self.errors) > 0

    # -------------------------------------------------

    def summary(self):

        print("\n========== Loop Checker ==========\n")

        if len(self.errors) == 0:

            print("No Combinational Loop Detected.")

        else:

            for i, err in enumerate(self.errors, 1):

                print(f"{i}. {err}")


# ==========================================================
# Test
# ==========================================================

if __name__ == "__main__":

    print("Loop Checker Loaded Successfully")
