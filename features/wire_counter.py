"""
=========================================================
wire_counter.py

Counts signal declarations from a Verilog AST.

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    Input,
    Output,
    Inout,
    Wire,
    Reg
)


class WireCounter:
    """
    Counts signal declarations in a Verilog design.
    """

    def __init__(self):
        self.reset()

    def reset(self):
        self.features = {
            "inputs": 0,
            "outputs": 0,
            "inouts": 0,
            "wires": 0,
            "registers": 0,
            "total_signals": 0
        }

    def count(self, ast):
        """
        Extract signal counts from AST.
        """
        self.reset()

        if ast is not None:
            self._visit(ast)

        self.features["total_signals"] = (
            self.features["inputs"] +
            self.features["outputs"] +
            self.features["inouts"] +
            self.features["wires"] +
            self.features["registers"]
        )

        return self.features

    def _visit(self, node):
        """
        Recursive AST traversal.
        """

        if node is None:
            return

        # -----------------------------
        # Signal Declarations
        # -----------------------------

        if isinstance(node, Input):
            self.features["inputs"] += 1

        elif isinstance(node, Output):
            self.features["outputs"] += 1

        elif isinstance(node, Inout):
            self.features["inouts"] += 1

        elif isinstance(node, Wire):
            self.features["wires"] += 1

        elif isinstance(node, Reg):
            self.features["registers"] += 1

        # -----------------------------
        # Visit Child Nodes
        # -----------------------------

        if isinstance(node, Node):
            for child in node.children():
                self._visit(child)

    def summary(self):
        """
        Prints extracted signal statistics.
        """

        print("\n========== Wire Counter ==========\n")

        for key, value in self.features.items():
            print(f"{key:20}: {value}")

    def get_features(self):
        """
        Returns extracted features.
        """
        return self.features
