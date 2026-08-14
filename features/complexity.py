"""
=========================================================
complexity.py

RTL Complexity Analyzer

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    ModuleDef,
    Always,
    Assign,
    IfStatement,
    CaseStatement,
    ForStatement,
    WhileStatement,
    InstanceList,
    Plus,
    Minus,
    Times,
    Divide,
    Mod,
    And,
    Or,
    Xor,
    Xnor,
    Land,
    Lor,
    Ulnot,
    Unot
)


class ComplexityAnalyzer:

    def __init__(self):
        self.reset()

    # -----------------------------------------------------

    def reset(self):

        self.metrics = {

            "MODULE_NAME": "",

            "ALWAYS_BLOCKS": 0,
            "ASSIGN_STATEMENTS": 0,

            "IF_STATEMENTS": 0,
            "CASE_STATEMENTS": 0,

            "FOR_LOOPS": 0,
            "WHILE_LOOPS": 0,

            "MODULE_INSTANCES": 0,

            "ARITHMETIC_OPERATIONS": 0,
            "LOGIC_OPERATIONS": 0,

            "ESTIMATED_COMPLEXITY": 0

        }

    # -----------------------------------------------------

    def analyze(self, ast):

        self.reset()

        self._visit(ast)

        self.metrics["ESTIMATED_COMPLEXITY"] = (

            self.metrics["ALWAYS_BLOCKS"]

            + self.metrics["ASSIGN_STATEMENTS"]

            + self.metrics["IF_STATEMENTS"] * 2

            + self.metrics["CASE_STATEMENTS"] * 3

            + self.metrics["FOR_LOOPS"] * 3

            + self.metrics["WHILE_LOOPS"] * 4

            + self.metrics["ARITHMETIC_OPERATIONS"]

            + self.metrics["LOGIC_OPERATIONS"]

            + self.metrics["MODULE_INSTANCES"]

        )

        return self.metrics

    # -----------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ---------------------------------------------
        # Module
        # ---------------------------------------------

        if isinstance(node, ModuleDef):

            self.metrics["MODULE_NAME"] = node.name

        # ---------------------------------------------
        # RTL Blocks
        # ---------------------------------------------

        elif isinstance(node, Always):

            self.metrics["ALWAYS_BLOCKS"] += 1

        elif isinstance(node, Assign):

            self.metrics["ASSIGN_STATEMENTS"] += 1

        elif isinstance(node, IfStatement):

            self.metrics["IF_STATEMENTS"] += 1

        elif isinstance(node, CaseStatement):

            self.metrics["CASE_STATEMENTS"] += 1

        elif isinstance(node, ForStatement):

            self.metrics["FOR_LOOPS"] += 1

        elif isinstance(node, WhileStatement):

            self.metrics["WHILE_LOOPS"] += 1

        elif isinstance(node, InstanceList):

            self.metrics["MODULE_INSTANCES"] += len(node.instances)

        # ---------------------------------------------
        # Arithmetic Operations
        # ---------------------------------------------

        elif isinstance(node, (Plus, Minus, Times, Divide, Mod)):

            self.metrics["ARITHMETIC_OPERATIONS"] += 1

        # ---------------------------------------------
        # Logic Operations
        # ---------------------------------------------

        elif isinstance(node, (

            And,
            Or,
            Xor,
            Xnor,
            Land,
            Lor,
            Ulnot,
            Unot

        )):

            self.metrics["LOGIC_OPERATIONS"] += 1

        # ---------------------------------------------
        # Recursive Traversal
        # ---------------------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # -----------------------------------------------------

    def get_metrics(self):

        return self.metrics

    # -----------------------------------------------------

    def summary(self):

        print("\n========== RTL Complexity ==========\n")

        for key, value in self.metrics.items():

            print(f"{key:25}: {value}")


# ==========================================================
# Standalone Test
# ==========================================================

if __name__ == "__main__":

    from parser.ast_builder import ASTBuilder

    FILE = "dataset/correct/Gates/and_gate.v"

    builder = ASTBuilder()
    ast = builder.build(FILE)

    ast = builder.build()

    analyzer = ComplexityAnalyzer()

    analyzer.analyze(ast)

    analyzer.summary()
