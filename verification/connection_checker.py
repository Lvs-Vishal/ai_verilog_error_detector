"""
=========================================================
Connection Checker

Checks Verilog connection-related errors.

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    Input,
    Output,
    Inout,
    Wire,
    Reg,
    Identifier,
    PortArg
)


class ConnectionChecker:

    def __init__(self):
        self.reset()

    # -----------------------------------------------------

    def reset(self):

        self.declared_signals = set()

        self.used_signals = set()

        self.errors = []

    # -----------------------------------------------------

    def check(self, ast):

        self.reset()

        self._visit(ast)

        # Undeclared signal detection
        for signal in sorted(self.used_signals):

            if signal not in self.declared_signals:

                self.errors.append(
                    f"Undeclared signal : {signal}"
                )

        return self.errors

    # -----------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ----------------------------
        # Signal Declarations
        # ----------------------------

        if isinstance(node, (Input, Output, Inout, Wire, Reg)):

            if hasattr(node, "name"):

                if node.name in self.declared_signals:

                    self.errors.append(
                        f"Duplicate declaration : {node.name}"
                    )

                else:

                    self.declared_signals.add(node.name)

        # ----------------------------
        # Signal Usage
        # ----------------------------

        elif isinstance(node, Identifier):

            self.used_signals.add(node.name)

        # ----------------------------
        # Module Port Connections
        # ----------------------------

        elif isinstance(node, PortArg):

            if node.argname is None:

                self.errors.append(
                    f"Unconnected Port : {node.portname}"
                )

        # ----------------------------
        # Recursive Traversal
        # ----------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # -----------------------------------------------------

    def summary(self):

        print("\n========== Connection Checker ==========\n")

        if len(self.errors) == 0:

            print("No Connection Errors Found")

        else:

            for error in self.errors:

                print(error)


# =========================================================
# Test
# =========================================================

if __name__ == "__main__":

    print("Connection Checker Module Loaded Successfully")
