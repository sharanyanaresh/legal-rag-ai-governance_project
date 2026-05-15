from app.knowledge_graph.entity_extractor import EntityExtractor
from app.knowledge_graph.graph_builder import KnowledgeGraphBuilder
from app.knowledge_graph.graph_visualizer import GraphVisualizer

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


def main():

    pdf_path = "data/raw/eu_ai_act.pdf"

    # STEP 1 — Load PDF
    loader = PDFLoader(pdf_path)

    documents = loader.load_pdf()

    # STEP 2 — Chunk Documents
    chunker = DocumentChunker()

    chunked_documents = chunker.chunk_documents(documents)

    # STEP 3 — Embeddings
    embedding_model = EmbeddingModel()

    embeddings = embedding_model.get_embeddings()

    # STEP 4 — Vector Store
    vector_store_manager = VectorStoreManager(
        embedding_function=embeddings
    )

    vector_store = vector_store_manager.create_vector_store(
        chunked_documents
    )

    # STEP 5 — Retriever
    retriever = LegalRetriever(
        embedding_function=embeddings
    )

    # USER QUERY
    query = (
        "What are the obligations "
        "for high-risk AI systems?"
    )

    print(f"\nUSER QUERY:\n{query}\n")

    # INPUT GUARDRAILS
    guardrails = InputGuardrails()

    injection_detected = (
        guardrails.detect_prompt_injection(query)
    )

    if injection_detected:

        print(
            "BLOCKED: Potential prompt injection detected."
        )

        return

    sanitized_query = guardrails.sanitize_input(query)

    # PII DETECTION
    pii_detector = PIIDetector()

    pii_findings = pii_detector.detect_pii(
        sanitized_query
    )

    if pii_findings:

        print("\nPII DETECTED:\n")

        print(pii_findings)

    else:

        print("\nNO PII DETECTED\n")

    # RETRIEVAL
    retrieved_docs = retriever.retrieve_documents(
        sanitized_query
    )

    print(
        f"Retrieved {len(retrieved_docs)} chunks.\n"
    )

    # PROMPT BUILDING
    prompt = ResponseGenerator.build_prompt(
        query=sanitized_query,
        retrieved_docs=retrieved_docs
    )

    # LLM GENERATION
    groq_client = GroqClient()

    response = groq_client.generate_response(prompt)

    # OUTPUT GUARDRAILS
    output_guardrails = OutputGuardrails()

    grounded = output_guardrails.hallucination_check(
        response=response,
        retrieved_docs=retrieved_docs
    )

    if grounded:

        print("\nRESPONSE IS GROUNDED\n")

    else:

        print(
            "\nWARNING: Potential hallucination detected.\n"
        )

    toxic = output_guardrails.toxicity_check(
        response
    )

    if toxic:

        print(
            "\nWARNING: Toxic content detected.\n"
        )

    else:

        print("\nNO TOXICITY DETECTED\n")

    # FINAL SAFE RESPONSE
    final_response = (
        output_guardrails.append_disclaimer(
            response
        )
    )

    print("=" * 80)

    print("\nFINAL SAFE LEGAL RESPONSE:\n")

    print(final_response)

    print("\n" + "=" * 80)
        # STEP 11 — KNOWLEDGE GRAPH

    print("\nGENERATING KNOWLEDGE GRAPH...\n")

    entity_extractor = EntityExtractor()

    entities = entity_extractor.extract_entities(
        documents
    )

    print(
        f"Extracted {len(entities)} entities."
    )

    graph_builder = KnowledgeGraphBuilder()

    graph = graph_builder.build_graph(
        entities[:100]
    )

    visualizer = GraphVisualizer()

    visualizer.visualize_graph(graph)

    print("\nKNOWLEDGE GRAPH COMPLETE\n")

    # STEP 10 — LLM-AS-A-JUDGE
    print("\nRUNNING LLM EVALUATION...\n")

    judge = LLMJudge()

    evaluation = judge.evaluate_response(
        query=sanitized_query,
        response=response,
        retrieved_docs=retrieved_docs
    )

    print("=" * 80)

    print("\nLLM JUDGE EVALUATION:\n")

    print(evaluation)

    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()