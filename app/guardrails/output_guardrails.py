class OutputGuardrails:
    """
    Enterprise Output Guardrails
    for Legal RAG Systems.
    """

    def hallucination_check(
        self,
        response: str,
        retrieved_docs
    ) -> bool:
        """
        Basic grounding validation.

        Checks whether response content overlaps
        with retrieved context.
        """

        combined_context = " ".join(

            [
                doc.page_content.lower()
                for doc in retrieved_docs
            ]
        )

        response_words = response.lower().split()

        matched_words = [

            word for word in response_words

            if word in combined_context
        ]

        match_ratio = (
            len(matched_words)
            / max(len(response_words), 1)
        )

        print(
            f"\nGROUNDING SCORE: "
            f"{round(match_ratio, 2)}"
        )

        return match_ratio > 0.30

    def toxicity_check(
        self,
        response: str
    ) -> bool:
        """
        Simple toxicity detection.
        """

        toxic_keywords = [

            "hate",

            "violence",

            "kill",

            "illegal",

            "terrorist"
        ]

        response_lower = response.lower()

        for word in toxic_keywords:

            if word in response_lower:

                return True

        return False

    def append_disclaimer(
        self,
        response: str
    ) -> str:

        disclaimer = """

--------------------------------------------------

LEGAL DISCLAIMER:
This response is AI-generated based on retrieved
EU AI Act documents and should not be considered
official legal advice.

Human legal review is recommended before making
enterprise compliance decisions.
"""

        return response + disclaimer