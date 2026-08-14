"""
=========================================================
dataflow_graph.py

Builds a Data Flow Graph (DFG) from a Verilog AST.

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import networkx as nx

from pyverilog.vparser.ast import (
    Node,
    Assign,
    BlockingSubstitution,
    NonblockingSubstitution,
    Identifier,
    Lvalue,
    Rvalue
)


class DataflowGraph:
    """
    Creates a directed graph representing
    signal data flow inside a Verilog design.
    """

    def __init__(self):
        self.graph = nx.DiGraph()

    # ----------------------------------------------------

    def build(self, ast):
        """
        Build graph from AST.
        """

        self.graph.clear()

        self._visit(ast)

        return self.graph

    # ----------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # Continuous assignment
        if isinstance(node, Assign):

            left = self._get_name(node.left)

            right_signals = self._extract_identifiers(node.right)

            self.graph.add_node(left)

            for signal in right_signals:

                self.graph.add_node(signal)

                self.graph.add_edge(signal, left)

        # Blocking assignment
        elif isinstance(node, BlockingSubstitution):

            left = self._get_name(node.left)

            right_signals = self._extract_identifiers(node.right)

            self.graph.add_node(left)

            for signal in right_signals:

                self.graph.add_node(signal)

                self.graph.add_edge(signal, left)

        # Non Blocking assignment
        elif isinstance(node, NonblockingSubstitution):

            left = self._get_name(node.left)

            right_signals = self._extract_identifiers(node.right)

            self.graph.add_node(left)

            for signal in right_signals:

                self.graph.add_node(signal)

                self.graph.add_edge(signal, left)

        if isinstance(node, Node):

            for child in node.children():

                self._visit(child)

    # ----------------------------------------------------

    def _get_name(self, node):

        if node is None:
            return "UNKNOWN"

        if isinstance(node, Identifier):
            return node.name

        if isinstance(node, Lvalue):
            return self._get_name(node.var)

        if isinstance(node, Rvalue):
            return self._get_name(node.var)

        if hasattr(node, "name"):
            return node.name

        if hasattr(node, "var"):
            return self._get_name(node.var)

        return str(type(node).__name__)

    # ----------------------------------------------------

    def _extract_identifiers(self, node):

        signals = []

        if node is None:
            return signals

        if isinstance(node, Identifier):

            signals.append(node.name)

            return signals

        if isinstance(node, Node):

            for child in node.children():

                signals.extend(self._extract_identifiers(child))

        return signals

    # ----------------------------------------------------

    def number_of_nodes(self):

        return self.graph.number_of_nodes()

    # ----------------------------------------------------

    def number_of_edges(self):

        return self.graph.number_of_edges()

    # ----------------------------------------------------

    def get_graph(self):

        return self.graph

    # ----------------------------------------------------

    def print_graph(self):

        print("\n========== DATAFLOW GRAPH ==========\n")

        for source, destination in self.graph.edges():

            print(f"{source} ---> {destination}")

    # ----------------------------------------------------

    def adjacency(self):

        return dict(self.graph.adjacency())

    # ----------------------------------------------------

    def summary(self):

        print("\n========== DATAFLOW SUMMARY ==========\n")

        print("Nodes :", self.number_of_nodes())

        print("Edges :", self.number_of_edges())
