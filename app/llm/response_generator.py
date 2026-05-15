class ResponseGenerator:
    """
    Builds grounded RAG prompts
    for enterprise legal generation.
    """

    @staticmethod
    def build_prompt(
        query: str,
        retrieved_docs
    ) -> str:

        context = "\n\n".join(

            [
                f"""
                SOURCE: {doc.metadata['source']}
                PAGE: {doc.metadata['page_number']}

                CONTENT:
                {doc.page_content}
                """

                for doc in retrieved_docs
            ]
        )

        prompt = f"""
You are an EU AI Act legal compliance assistant.

Use ONLY the retrieved legal context below
to answer the user question.

If the answer is not found in the context,
say:
"I could not find sufficient legal grounding
in the retrieved documents."

USER QUESTION:
{query}

RETRIEVED LEGAL CONTEXT:
{context}

INSTRUCTIONS:
- Be precise
- Be legally grounded
- Mention page references
- Focus on enterprise AI governance
- Focus on AI security and compliance
- Do not hallucinate

FINAL ANSWER:
"""

        return prompt