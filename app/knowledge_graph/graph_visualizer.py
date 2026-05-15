import plotly.graph_objects as go
import networkx as nx
import os


class GraphVisualizer:
    """
    Plotly-based enterprise graph visualization.
    """

    def visualize_graph(
        self,
        graph,
        output_path="diagrams/knowledge_graph.html"
    ):

        pos = nx.spring_layout(
            graph,
            seed=42,
            k=1.5
        )

        edge_x = []
        edge_y = []

        for edge in graph.edges():

            x0, y0 = pos[edge[0]]

            x1, y1 = pos[edge[1]]

            edge_x.extend(
                [x0, x1, None]
            )

            edge_y.extend(
                [y0, y1, None]
            )

        edge_trace = go.Scatter(

            x=edge_x,

            y=edge_y,

            line=dict(width=1),

            hoverinfo='none',

            mode='lines'
        )

        node_x = []
        node_y = []
        node_text = []

        for node in graph.nodes():

            x, y = pos[node]

            node_x.append(x)

            node_y.append(y)

            node_text.append(node)

        node_trace = go.Scatter(

            x=node_x,

            y=node_y,

            mode='markers+text',

            text=node_text,

            textposition="top center",

            hoverinfo='text',

            marker=dict(
                size=30
            )
        )

        fig = go.Figure(

            data=[
                edge_trace,
                node_trace
            ],

            layout=go.Layout(

                title="Enterprise AI Governance Knowledge Graph",

                showlegend=False,

                hovermode='closest',

                margin=dict(
                    b=20,
                    l=20,
                    r=20,
                    t=40
                )
            )
        )

        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        fig.write_html(output_path)

        print(
            f"\nKnowledge graph saved to: "
            f"{output_path}"
        )