"""
=========================================================
graph_builder.py

Builds a signal dependency graph from PyVerilog AST.

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import networkx as nx

from pyverilog.vparser.ast import (
    Node,
    ModuleDef,
    Assign,
    Identifier,
    Lvalue,
    Rvalue,
    Always,
    BlockingSubstitution,
    NonblockingSubstitution,
)


class GraphBuilder:

    def __init__(self):
        self.graph = nx.DiGraph()
        self.module_name = ""

    # ---------------------------------------------------

    def build(self, ast):

        self.graph.clear()
        self.module_name = ""

        self._visit(ast)

        return self.graph

    # ---------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        if isinstance(node, ModuleDef):
            self.module_name = node.name

        elif isinstance(node, Assign):
            self._process_assign(node)

        elif isinstance(node, BlockingSubstitution):
            self._process_substitution(node)

        elif isinstance(node, NonblockingSubstitution):
            self._process_substitution(node)

        if isinstance(node, Node):
            for child in node.children():
                self._visit(child)

    # ---------------------------------------------------

    def _process_assign(self, node):

        left = self._extract_left(node.left)
        rights = self._extract_right(node.right)

        for signal in rights:
            self.graph.add_edge(signal, left)

    # ---------------------------------------------------

    def _process_substitution(self, node):

        left = self._extract_left(node.left)
        rights = self._extract_right(node.right)

        for signal in rights:
            self.graph.add_edge(signal, left)

    # ---------------------------------------------------

    def _extract_left(self, node):

        if isinstance(node, Lvalue):
            if len(node.children()) > 0:
                return self._extract_left(node.children()[0])

        if isinstance(node, Identifier):
            return node.name

        return "UNKNOWN"

    # ---------------------------------------------------

    def _extract_right(self, node):

        signals = []

        if node is None:
            return signals

        if isinstance(node, Identifier):
            signals.append(node.name)

        elif isinstance(node, Rvalue):

            for child in node.children():
                signals.extend(self._extract_right(child))

        elif isinstance(node, Node):

            for child in node.children():
                signals.extend(self._extract_right(child))

        return signals

    # ---------------------------------------------------

    def get_nodes(self):

        return list(self.graph.nodes())

    # ---------------------------------------------------

    def get_edges(self):

        return list(self.graph.edges())

    # ---------------------------------------------------

    def number_of_nodes(self):

        return self.graph.number_of_nodes()

    # ---------------------------------------------------

    def number_of_edges(self):

        return self.graph.number_of_edges()

    # ---------------------------------------------------

    def summary(self):

        print("\n========== Dependency Graph ==========\n")

        print("Module :", self.module_name)

        print("Nodes  :", self.number_of_nodes())

        print("Edges  :", self.number_of_edges())

        print()

        for edge in self.graph.edges():
            print(edge)
