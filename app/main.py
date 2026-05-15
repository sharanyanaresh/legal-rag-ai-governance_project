import streamlit as st

from app.ingestion.pdf_loader import PDFLoader
from app.ingestion.chunker import DocumentChunker
from app.ingestion.embeddings import EmbeddingModel
from app.ingestion.vector_store import VectorStoreManager

from app.retrieval.retriever import LegalRetriever

from app.llm.groq_client import GroqClient
from app.llm.response_generator import ResponseGenerator
from app.llm.judge import LLMJudge

from app.guardrails.input_guardrails import InputGuardrails
from app.guardrails.pii_detector import PIIDetector
from app.guardrails.output_guardrails import OutputGuardrails

from app.knowledge_graph.entity_extractor import EntityExtractor
from app.knowledge_graph.graph_builder import KnowledgeGraphBuilder
from app.knowledge_graph.graph_visualizer import GraphVisualizer


# PAGE CONFIG
st.set_page_config(
    page_title="Legal RAG AI Governance",
    layout="wide"
)

# TITLE
st.title("⚖️ Legal RAG AI Governance System")

st.subheader(
    "Enterprise EU AI Act Compliance Copilot"
)

# PDF PATH
pdf_path = "data/raw/eu_ai_act.pdf"


# CACHE SYSTEM INITIALIZATION
@st.cache_resource
def initialize_system():

    # Load PDF
    loader = PDFLoader(pdf_path)

    documents = loader.load_pdf()

    # Chunk Documents
    chunker = DocumentChunker()

    chunked_documents = chunker.chunk_documents(
        documents
    )

    # Embeddings
    embedding_model = EmbeddingModel()

    embeddings = embedding_model.get_embeddings()

    # Vector Store
    vector_store_manager = VectorStoreManager(
        embedding_function=embeddings
    )

    vector_store_manager.create_vector_store(
        chunked_documents
    )

    # Retriever
    retriever = LegalRetriever(
        embedding_function=embeddings
    )

    return documents, retriever


# INITIALIZE SYSTEM
documents, retriever = initialize_system()

# USER INPUT
query = st.text_area(
    "Enter your AI governance/compliance query:"
)

# BUTTON
if st.button("Run Legal RAG Analysis"):

    if not query.strip():

        st.warning("Please enter a query.")

    else:

        # INPUT GUARDRAILS
        guardrails = InputGuardrails()

        injection_detected = (
            guardrails.detect_prompt_injection(
                query
            )
        )

        if injection_detected:

            st.error(
                "Potential prompt injection detected."
            )

            st.stop()

        # SANITIZE QUERY
        sanitized_query = (
            guardrails.sanitize_input(query)
        )

        # PII DETECTION
        pii_detector = PIIDetector()

        pii_findings = pii_detector.detect_pii(
            sanitized_query
        )

        # RETRIEVAL
        retrieved_docs = (
            retriever.retrieve_documents(
                sanitized_query
            )
        )

        # PROMPT BUILDING
        prompt = ResponseGenerator.build_prompt(
            query=sanitized_query,
            retrieved_docs=retrieved_docs
        )

        # RESPONSE GENERATION
        groq_client = GroqClient()

        response = groq_client.generate_response(
            prompt
        )

        # OUTPUT GUARDRAILS
        output_guardrails = OutputGuardrails()

        grounded = (
            output_guardrails.hallucination_check(
                response=response,
                retrieved_docs=retrieved_docs
            )
        )

        toxic = output_guardrails.toxicity_check(
            response
        )

        final_response = (
            output_guardrails.append_disclaimer(
                response
            )
        )

        # LEGAL RESPONSE
        st.markdown("---")

        st.header("📘 Legal Response")

        st.write(final_response)

        # SECURITY STATUS
        st.markdown("---")

        st.header("🛡️ Security Status")

        st.write(
            f"Grounded Response: {grounded}"
        )

        st.write(
            f"Toxicity Detected: {toxic}"
        )

        # PII DISPLAY
        if pii_findings:

            st.error(
                "⚠️ Sensitive Information Detected"
            )

            for finding in pii_findings:

                st.write(
                    f"Detected {finding['type']} → "
                    f"{finding['matches']}"
                )

        else:

            st.success(
                "✅ No Personally Identifiable Information (PII) detected."
            )

        # LLM JUDGE
        st.markdown("---")

        st.header("⚖️ LLM Judge Evaluation")

        judge = LLMJudge()

        evaluation = judge.evaluate_response(
            query=sanitized_query,
            response=response,
            retrieved_docs=retrieved_docs
        )

        st.write(evaluation)

        # KNOWLEDGE GRAPH
        st.markdown("---")

        st.header("🕸️ Knowledge Graph")

        st.write(
            """
            This graph visualizes legal entities and relationships
            extracted from the EU AI Act using NLP-based
            entity extraction and graph intelligence.
            """
        )

        # Extract Entities
        entity_extractor = EntityExtractor()

        entities = entity_extractor.extract_entities(
            documents
        )

        st.write(
            f"Extracted {len(entities)} legal entities."
        )

        # Build Graph
        graph_builder = KnowledgeGraphBuilder()

        graph = graph_builder.build_graph(
            entities[:100]
        )

        # Visualize Graph
        visualizer = GraphVisualizer()

        visualizer.visualize_graph(graph)

        st.success(
            "Interactive knowledge graph generated successfully."
        )

        # Graph Explanation
        st.info(
            """
            The graph represents relationships between legal entities,
            organizations, laws, dates, and governance concepts
            extracted from the EU AI Act.

            Nodes = legal entities  
            Edges = relationships/co-occurrences between entities
            """
        )

        # Graph File Info
        st.info(
            "Knowledge graph saved to: diagrams/knowledge_graph.html"
        )

        st.write(
            """
            Open the HTML file from the diagrams folder
            to explore the interactive knowledge graph.
            """
        )