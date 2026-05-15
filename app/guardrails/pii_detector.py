import re


class PIIDetector:
    """
    Detects potentially sensitive information.
    """

    def __init__(self):

        self.patterns = {

            "email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",

            "phone": r"\b\d{10}\b",

            "credit_card": r"\b\d{16}\b"
        }

    def detect_pii(
        self,
        text: str
    ):

        findings = []

        for pii_type, pattern in self.patterns.items():

            matches = re.findall(pattern, text)

            if matches:

                findings.append({

                    "type": pii_type,
                    "matches": matches
                })

        return findings