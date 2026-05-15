from langchain_community.vectorstores import Chroma


class LegalRetriever:
    """
    Enterprise Legal Retriever.

    Responsibilities:
    - Query vector database
    - Retrieve relevant legal chunks
    - Preserve metadata/citations
    """

    def __init__(
        self,
        embedding_function,
        persist_directory="data/vector_store"
    ):

        self.vector_store = Chroma(
            persist_directory=persist_directory,
            embedding_function=embedding_function
        )

    def retrieve_documents(
        self,
        query: str,
        k: int = 8
    ):

        retrieved_docs = self.vector_store.similarity_search(
            query=query,
            k=k
        )

        return retrieved_docs