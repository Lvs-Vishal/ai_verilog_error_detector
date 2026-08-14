"""
=========================================================
dependency_graph.py

Builds a Signal Dependency Graph from Verilog AST

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import networkx as nx

from pyverilog.vparser.ast import (
    Node,
    Assign,
    Lvalue,
    Rvalue,
    Identifier,
    Always,
    BlockingSubstitution,
    NonblockingSubstitution
)


class DependencyGraph:

    def __init__(self):

        self.graph = nx.DiGraph()

    # ---------------------------------------------------

    def build(self, ast):

        """
        Build dependency graph from AST
        """

        self.graph.clear()

        self._visit(ast)

        return self.graph

    # ---------------------------------------------------

    def _visit(self, node):

        if node is None:
            return

        # Continuous assignment
        if isinstance(node, Assign):

            left = self._get_signal(node.left)

            right = self._get_identifiers(node.right)

            if left:

                self.graph.add_node(left)

                for sig in right:
                    self.graph.add_node(sig)
                    self.graph.add_edge(sig, left)

        # Procedural assignments
        elif isinstance(node, (BlockingSubstitution,
                               NonblockingSubstitution)):

            left = self._get_signal(node.left)

            right = self._get_identifiers(node.right)

            if left:

                self.graph.add_node(left)

                for sig in right:
                    self.graph.add_node(sig)
                    self.graph.add_edge(sig, left)

        # Recursive traversal
        if isinstance(node, Node):

            for child in node.children():
                self._visit(child)

    # ---------------------------------------------------

    def _get_signal(self, node):

        """
        Returns left-hand signal
        """

        if isinstance(node, Lvalue):

            return self._get_signal(node.var)

        if isinstance(node, Identifier):

            return node.name

        return None

    # ---------------------------------------------------

    def _get_identifiers(self, node):

        """
        Returns all identifiers inside expression
        """

        ids = []

        if node is None:
            return ids

        if isinstance(node, Identifier):

            ids.append(node.name)

        if isinstance(node, Node):

            for child in node.children():

                ids.extend(self._get_identifiers(child))

        return ids

    # ---------------------------------------------------

    def number_of_nodes(self):

        return self.graph.number_of_nodes()

    # ---------------------------------------------------

    def number_of_edges(self):

        return self.graph.number_of_edges()

    # ---------------------------------------------------

    def get_graph(self):

        return self.graph

    # ---------------------------------------------------

    def print_summary(self):

        print("\n========== Dependency Graph ==========")

        print("Nodes :", self.number_of_nodes())

        print("Edges :", self.number_of_edges())

        print()

        for src, dst in self.graph.edges():

            print(f"{src}  --->  {dst}")

    # ---------------------------------------------------

    def export_edges(self):

        """
        Returns dependency list
        """

        return list(self.graph.edges())

    # ---------------------------------------------------

    def save_graph(self, filename):

        """
        Save graph as GML
        """

        nx.write_gml(self.graph, filename)

        print(f"Dependency graph saved to {filename}")
