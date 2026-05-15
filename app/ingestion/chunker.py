from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from typing import List


class DocumentChunker:
    """
    Enterprise-grade document chunker for Legal RAG.

    Responsibilities:
    - Split documents into semantic chunks
    - Preserve metadata
    - Generate chunk IDs
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200
    ):

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            separators=["\n\n", "\n", ".", " ", ""]
        )

    def chunk_documents(
        self,
        documents: List[Document]
    ) -> List[Document]:

        chunked_documents = []

        chunk_id = 0

        for document in documents:

            chunks = self.text_splitter.split_text(
                document.page_content
            )

            for chunk in chunks:

                chunked_doc = Document(
                    page_content=chunk,
                    metadata={
                        "chunk_id": chunk_id,
                        "page_number": document.metadata["page_number"],
                        "source": document.metadata["source"]
                    }
                )

                chunked_documents.append(chunked_doc)

                chunk_id += 1

        print(
            f"Successfully created "
            f"{len(chunked_documents)} chunks."
        )

        return chunked_documents