from langchain_community.embeddings import HuggingFaceEmbeddings


class EmbeddingModel:
    """
    Enterprise embedding model manager.

    Uses sentence-transformers for semantic embeddings.
    """

    def __init__(
        self,
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    ):

        self.model = HuggingFaceEmbeddings(
            model_name=model_name
        )

    def get_embeddings(self):

        return self.model