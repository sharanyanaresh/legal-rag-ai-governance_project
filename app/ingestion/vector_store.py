from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document
from typing import List


class VectorStoreManager:
    """
    Enterprise Vector Database Manager.

    Responsibilities:
    - Store embeddings
    - Persist vector database
    - Enable semantic retrieval
    """

    def __init__(
        self,
        embedding_function,
        persist_directory: str = "data/vector_store"
    ):

        self.embedding_function = embedding_function

        self.persist_directory = persist_directory

    def create_vector_store(
        self,
        documents: List[Document]
    ):

        vector_store = Chroma.from_documents(
            documents=documents,
            embedding=self.embedding_function,
            persist_directory=self.persist_directory
        )

        print(
            f"Vector store created successfully "
            f"with {len(documents)} documents."
        )

        return vector_store