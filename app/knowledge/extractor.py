import re

from app.memory.knowledge_patterns import KNOWLEDGE_PATTERNS


class KnowledgeExtractor:

    def extract(self, text):

        text = text.strip()

        for item in KNOWLEDGE_PATTERNS:

            for pattern in item["save_patterns"]:

                match = re.search(
                    pattern,
                    text,
                    re.IGNORECASE
                )

                if match:

                    return {

                        "relation": item["relation"],
                        "value": match.group(1).strip(),
                        "question": item["question"]

                    }

        return None