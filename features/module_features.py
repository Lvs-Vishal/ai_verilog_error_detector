"""
=========================================================
module_features.py

Extracts module-level information from Verilog AST

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

from pyverilog.vparser.ast import (
    Node,
    ModuleDef,
    Input,
    Output,
    Inout,
    Wire,
    Reg,
    Assign,
    Always,
    InstanceList
)


class ModuleFeatures:

    def __init__(self):
        self.reset()

    # -------------------------------------------------

    def reset(self):

        self.features = {

            "MODULE_NAME": "",

            "INPUTS": 0,
            "OUTPUTS": 0,
            "INOUTS": 0,

            "WIRES": 0,
            "REGISTERS": 0,

            "ASSIGN_STATEMENTS": 0,
            "ALWAYS_BLOCKS": 0,

            "MODULE_INSTANCES": 0,

            "TOTAL_SIGNALS": 0

        }

    # -------------------------------------------------

    def extract(self, ast):

        self.reset()

        self._visit(ast)

        self.features["TOTAL_SIGNALS"] = (

            self.features["INPUTS"] +
            self.features["OUTPUTS"] +
            self.features["INOUTS"] +
            self.features["WIRES"] +
            self.features["REGISTERS"]

        )

        return self.features

    # -------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # ---------------------------------------------
        # Module Name
        # ---------------------------------------------

        if isinstance(node, ModuleDef):

            self.features["MODULE_NAME"] = node.name

        # ---------------------------------------------
        # Ports
        # ---------------------------------------------

        elif isinstance(node, Input):

            self.features["INPUTS"] += 1

        elif isinstance(node, Output):

            self.features["OUTPUTS"] += 1

        elif isinstance(node, Inout):

            self.features["INOUTS"] += 1

        # ---------------------------------------------
        # Signals
        # ---------------------------------------------

        elif isinstance(node, Wire):

            self.features["WIRES"] += 1

        elif isinstance(node, Reg):

            self.features["REGISTERS"] += 1

        # ---------------------------------------------
        # RTL Statements
        # ---------------------------------------------

        elif isinstance(node, Assign):

            self.features["ASSIGN_STATEMENTS"] += 1

        elif isinstance(node, Always):

            self.features["ALWAYS_BLOCKS"] += 1

        # ---------------------------------------------
        # Module Instantiation
        # ---------------------------------------------

        elif isinstance(node, InstanceList):

            self.features["MODULE_INSTANCES"] += len(node.instances)

        # ---------------------------------------------
        # Recursive Traversal
        # ---------------------------------------------

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # -------------------------------------------------

    def get_features(self):

        return self.features

    # -------------------------------------------------

    def summary(self):

        print("\n========== MODULE FEATURES ==========\n")

        for key, value in self.features.items():

            print(f"{key:25}: {value}")


# =====================================================
# Standalone Testing
# =====================================================

if __name__ == "__main__":

    from parser.ast_builder import ASTBuilder

    FILE = "dataset/correct/Gates/and_gate.v"

    try:

        builder = ASTBuilder()
        ast = builder.build(FILE)

        ast = builder.build()

        module = ModuleFeatures()

        module.extract(ast)

        module.summary()

    except Exception as error:

        print("\nERROR")

        print(error)
