import networkx as nx


class KnowledgeGraphBuilder:
    """
    Builds enterprise AI governance graph.
    """

    def __init__(self):

        self.graph = nx.DiGraph()

        self.relationships = [

            (
                "High-Risk AI Systems",
                "requires",
                "Human Oversight"
            ),

            (
                "High-Risk AI Systems",
                "requires",
                "Risk Management"
            ),

            (
                "High-Risk AI Systems",
                "requires",
                "Cybersecurity"
            ),

            (
                "Providers",
                "responsible_for",
                "Conformity Assessment"
            ),

            (
                "Providers",
                "must_ensure",
                "Transparency"
            ),

            (
                "Deployers",
                "must_monitor",
                "Fundamental Rights"
            ),

            (
                "GPAI Models",
                "must_comply_with",
                "AI Literacy"
            ),

            (
                "Data Governance",
                "improves",
                "Accuracy"
            ),

            (
                "Robustness",
                "supports",
                "Cybersecurity"
            ),

            (
                "Post-Market Monitoring",
                "detects",
                "Bias Monitoring"
            )
        ]

    def build_graph(
        self,
        entities
    ):

        # Add nodes
        unique_entities = set()

        for entity_data in entities:

            entity = entity_data["entity"]

            unique_entities.add(entity)

        for entity in unique_entities:

            self.graph.add_node(entity)

        # Add relationships
        for source, relation, target in self.relationships:

            if (
                source in unique_entities
                and target in unique_entities
            ):

                self.graph.add_edge(
                    source,
                    target,
                    label=relation
                )

        return self.graph