"""
=========================================================
vizuvalize_graph.py

Graph Visualization Module

Author : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import networkx as nx
import matplotlib.pyplot as plt


class GraphVisualizer:
    """
    Visualizes NetworkX graphs and saves them as PNG images.
    """

    def __init__(self, output_dir="reports/output"):

        self.output_dir = output_dir

        os.makedirs(self.output_dir, exist_ok=True)

    # ---------------------------------------------------------

    def draw(self, graph, title="Graph", filename="graph.png"):

        if graph is None:
            print("No graph available.")
            return

        if len(graph.nodes) == 0:
            print("Graph contains no nodes.")
            return

        plt.figure(figsize=(14, 10))

        pos = nx.spring_layout(graph, seed=42)

        nx.draw_networkx_nodes(
            graph,
            pos,
            node_size=1800,
            node_color="lightblue",
            edgecolors="black"
        )

        nx.draw_networkx_edges(
            graph,
            pos,
            arrows=True,
            arrowstyle="->",
            arrowsize=20
        )

        nx.draw_networkx_labels(
            graph,
            pos,
            font_size=9,
            font_weight="bold"
        )

        edge_labels = nx.get_edge_attributes(graph, "label")

        if edge_labels:
            nx.draw_networkx_edge_labels(
                graph,
                pos,
                edge_labels=edge_labels,
                font_size=8
            )

        plt.title(title)

        plt.axis("off")

        save_path = os.path.join(self.output_dir, filename)

        plt.savefig(save_path, dpi=300, bbox_inches="tight")

        plt.close()

        print(f"Graph saved to : {save_path}")

    # ---------------------------------------------------------

    def show(self, graph, title="Graph"):

        if graph is None:
            print("No graph available.")
            return

        if len(graph.nodes) == 0:
            print("Graph contains no nodes.")
            return

        plt.figure(figsize=(14, 10))

        pos = nx.spring_layout(graph, seed=42)

        nx.draw_networkx_nodes(
            graph,
            pos,
            node_size=1800,
            node_color="lightgreen",
            edgecolors="black"
        )

        nx.draw_networkx_edges(
            graph,
            pos,
            arrows=True,
            arrowstyle="->",
            arrowsize=20
        )

        nx.draw_networkx_labels(
            graph,
            pos,
            font_size=9,
            font_weight="bold"
        )

        edge_labels = nx.get_edge_attributes(graph, "label")

        if edge_labels:
            nx.draw_networkx_edge_labels(
                graph,
                pos,
                edge_labels=edge_labels,
                font_size=8
            )

        plt.title(title)

        plt.axis("off")

        plt.show()

    # ---------------------------------------------------------

    def visualize_and_save(
        self,
        graph,
        title="Graph",
        filename="graph.png"
    ):

        self.draw(
            graph,
            title=title,
            filename=filename
        )
