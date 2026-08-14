"""
=========================================================
gate_counter.py

Counts logic gates and logical operators
from a PyVerilog AST.

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    InstanceList,
    And,
    Or,
    Xor,
    Xnor,
    Land,
    Lor,
    Ulnot,
    Unot
)


class GateCounter:

    def __init__(self):
        self.reset()

    # --------------------------------------------------

    def reset(self):

        self.gates = {

            "AND": 0,
            "OR": 0,
            "XOR": 0,
            "XNOR": 0,
            "NAND": 0,
            "NOR": 0,
            "NOT": 0,
            "BUF": 0,

            "LOGICAL_AND": 0,
            "LOGICAL_OR": 0,

            "TOTAL_GATES": 0

        }

    # --------------------------------------------------

    def count(self, ast):

        self.reset()

        self._visit(ast)

        self.gates["TOTAL_GATES"] = (

            self.gates["AND"] +
            self.gates["OR"] +
            self.gates["XOR"] +
            self.gates["XNOR"] +
            self.gates["NAND"] +
            self.gates["NOR"] +
            self.gates["NOT"] +
            self.gates["BUF"]

        )

        return self.gates

    # --------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ---------------------------------------------
        # Primitive Gate Instantiations
        # ---------------------------------------------

        if isinstance(node, InstanceList):

            gate = node.module.lower()

            if gate == "and":
                self.gates["AND"] += len(node.instances)

            elif gate == "or":
                self.gates["OR"] += len(node.instances)

            elif gate == "xor":
                self.gates["XOR"] += len(node.instances)

            elif gate == "xnor":
                self.gates["XNOR"] += len(node.instances)

            elif gate == "nand":
                self.gates["NAND"] += len(node.instances)

            elif gate == "nor":
                self.gates["NOR"] += len(node.instances)

            elif gate == "not":
                self.gates["NOT"] += len(node.instances)

            elif gate == "buf":
                self.gates["BUF"] += len(node.instances)

        # ---------------------------------------------
        # Bitwise Operators
        # ---------------------------------------------

        elif isinstance(node, And):

            self.gates["AND"] += 1

        elif isinstance(node, Or):

            self.gates["OR"] += 1

        elif isinstance(node, Xor):

            self.gates["XOR"] += 1

        elif isinstance(node, Xnor):

            self.gates["XNOR"] += 1

        # ---------------------------------------------
        # Logical Operators
        # ---------------------------------------------

        elif isinstance(node, Land):

            self.gates["LOGICAL_AND"] += 1

        elif isinstance(node, Lor):

            self.gates["LOGICAL_OR"] += 1

        elif isinstance(node, (Ulnot, Unot)):

            self.gates["NOT"] += 1

        # ---------------------------------------------
        # Recursive Traversal
        # ---------------------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # --------------------------------------------------

    def get_counts(self):

        return self.gates

    # --------------------------------------------------

    def summary(self):

        print("\n========== Gate Counter ==========\n")

        for key, value in self.gates.items():

            print(f"{key:20}: {value}")


# ==========================================================
# Standalone Test
# ==========================================================

if __name__ == "__main__":

    from parser.ast_builder import ASTBuilder

    FILE = "dataset/correct/Gates/and_gate.v"

    try:

        builder = ASTBuilder()
        ast = builder.build(FILE)

        ast = builder.build()

        counter = GateCounter()

        counter.count(ast)

        counter.summary()

    except Exception as error:

        print("\nERROR")

        print(error)
