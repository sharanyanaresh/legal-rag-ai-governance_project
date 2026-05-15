class EntityExtractor:
    """
    Extract enterprise AI governance entities
    from EU AI Act documents.
    """

    def __init__(self):

        self.legal_entities = [

            "High-Risk AI Systems",

            "GPAI Models",

            "Providers",

            "Deployers",

            "Risk Management",

            "Cybersecurity",

            "Human Oversight",

            "Transparency",

            "Conformity Assessment",

            "Data Governance",

            "Accuracy",

            "Robustness",

            "AI Literacy",

            "Fundamental Rights",

            "Bias Monitoring",

            "Post-Market Monitoring"
        ]

    def extract_entities(
        self,
        documents
    ):

        extracted_entities = []

        for doc in documents:

            text = doc.page_content.lower()

            for entity in self.legal_entities:

                if entity.lower() in text:

                    extracted_entities.append({

                        "entity": entity,

                        "page": doc.metadata.get(
                            "page_number",
                            "Unknown"
                        )
                    })

        return extracted_entities