"""
=========================================================
logic_checker.py

RTL Logic Checker

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    Input,
    Output,
    Wire,
    Reg,
    Assign,
    Identifier,
    Lvalue,
)


class LogicChecker:

    def __init__(self):

        self.reset()

    # --------------------------------------------------

    def reset(self):

        self.errors = []

        self.inputs = set()

        self.outputs = set()

        self.wires = set()

        self.regs = set()

        self.used_signals = set()

        self.assigned_signals = []

    # --------------------------------------------------

    def check(self, ast):

        self.reset()

        self._visit(ast)

        self._analyze()

        return self.errors

    # --------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ------------------------------
        # Signal declarations
        # ------------------------------

        if isinstance(node, Input):

            self.inputs.add(node.name)

        elif isinstance(node, Output):

            self.outputs.add(node.name)

        elif isinstance(node, Wire):

            self.wires.add(node.name)

        elif isinstance(node, Reg):

            self.regs.add(node.name)

        # ------------------------------
        # Assignment
        # ------------------------------

        elif isinstance(node, Assign):

            left = node.left

            if isinstance(left, Lvalue):

                children = left.children()

                if len(children) > 0:

                    target = children[0]

                    if isinstance(target, Identifier):

                        self.assigned_signals.append(
                            target.name
                        )

        # ------------------------------
        # Identifier Usage
        # ------------------------------

        elif isinstance(node, Identifier):

            self.used_signals.add(node.name)

        # ------------------------------
        # Recursive traversal
        # ------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # --------------------------------------------------

    def _analyze(self):

        # Unused wires

        for wire in self.wires:

            if wire not in self.used_signals:

                self.errors.append(

                    f"Unused wire : {wire}"

                )

        # Unused registers

        for reg in self.regs:

            if reg not in self.used_signals:

                self.errors.append(

                    f"Unused register : {reg}"

                )

        # Unused inputs

        for signal in self.inputs:

            if signal not in self.used_signals:

                self.errors.append(

                    f"Unused input : {signal}"

                )

        # Output never assigned

        for out in self.outputs:

            if out not in self.assigned_signals:

                self.errors.append(

                    f"Output not driven : {out}"

                )

        # Multiple drivers

        seen = set()

        for signal in self.assigned_signals:

            if signal in seen:

                self.errors.append(

                    f"Multiple drivers detected : {signal}"

                )

            seen.add(signal)

    # --------------------------------------------------

    def get_errors(self):

        return self.errors

    # --------------------------------------------------

    def print_report(self):

        print("\n===================================")

        print(" Logic Check Report")

        print("===================================")

        if len(self.errors) == 0:

            print("\nNo Logic Errors Found.")

        else:

            for i, error in enumerate(self.errors, start=1):

                print(f"{i}. {error}")

        print("\n===================================")


# ======================================================
# Example
# ======================================================

if __name__ == "__main__":

    from pyverilog.vparser.parser import parse

    ast, _ = parse(["example.v"])

    checker = LogicChecker()

    checker.check(ast)

    checker.print_report()
