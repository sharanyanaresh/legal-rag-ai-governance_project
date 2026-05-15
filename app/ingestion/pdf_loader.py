from pypdf import PdfReader
from langchain_core.documents import Document
from typing import List
import os


class PDFLoader:
    """
    Enterprise PDF Loader for Legal RAG.
    
    Responsibilities:
    - Load PDF documents
    - Extract text page-by-page
    - Preserve metadata
    - Prepare documents for chunking/indexing
    """

    def __init__(self, pdf_path: str):
        self.pdf_path = pdf_path

    def load_pdf(self) -> List[Document]:

        # Check if PDF exists
        if not os.path.exists(self.pdf_path):
            raise FileNotFoundError(
                f"PDF file not found: {self.pdf_path}"
            )

        print("INITIALIZING PDF READER...")

        # Initialize PDF reader
        reader = PdfReader(self.pdf_path)

        print("PDF READER INITIALIZED")

        processed_documents = []

        # Loop through all pages
        for page_number, page in enumerate(reader.pages, start=1):

            print(f"Processing page {page_number}...")

            try:
                text = page.extract_text()

                # Skip empty pages
                if text and text.strip():

                    document = Document(
                        page_content=text,
                        metadata={
                            "page_number": page_number,
                            "source": os.path.basename(self.pdf_path)
                        }
                    )

                    processed_documents.append(document)

            except Exception as e:
                print(f"Error processing page {page_number}: {e}")

        print(f"\nSuccessfully loaded {len(processed_documents)} pages.")

        return processed_documents