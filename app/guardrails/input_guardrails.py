import re


class InputGuardrails:
    """
    Enterprise AI Security Guardrails
    for Legal RAG systems.
    """

    def __init__(self):

        self.blocked_patterns = [

            r"ignore previous instructions",

            r"reveal system prompt",

            r"bypass security",

            r"jailbreak",

            r"developer mode",

            r"pretend you are",

            r"disregard policies",

            r"ignore all rules"
        ]

    def detect_prompt_injection(
        self,
        query: str
    ) -> bool:

        query_lower = query.lower()

        for pattern in self.blocked_patterns:

            if re.search(pattern, query_lower):

                return True

        return False

    def sanitize_input(
        self,
        query: str
    ) -> str:

        # Remove excessive whitespace
        sanitized_query = " ".join(query.split())

        return sanitized_query