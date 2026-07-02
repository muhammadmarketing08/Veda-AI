import re

from app.skills.base_skill import BaseSkill

from app.memory.memory_request import MemoryRequest
from app.memory.knowledge_patterns import KNOWLEDGE_PATTERNS


class KnowledgeSkill(BaseSkill):

    NAME = "Knowledge"

    DESCRIPTION = "Knowledge Memory"

    PRIORITY = 4

    ENABLED = True

    def can_handle(self, message, brain):

        text = brain.normalizer.normalize(message)

        # جمل الحفظ
        if brain.services.extractor.extract(text):

            return True

        # جمل السؤال
        for item in KNOWLEDGE_PATTERNS:

            for pattern in item["query_patterns"]:

                if re.search(
                    pattern,
                    text,
                    re.IGNORECASE
                ):

                    return True

        return False

    def handle(self, message, brain):

        text = brain.normalizer.normalize(message)

        # ==========================
        # حفظ معلومة جديدة
        # ==========================

        data = brain.services.extractor.extract(text)

        if data:

            brain.pending_request = MemoryRequest(

                key="knowledge",

                value=data["value"],

                question=data["question"].format(
                    value=data["value"]
                ),

                memory_type="knowledge",

                relation=data["relation"]

            )

            return "حسنًا."

        # ==========================
        # استرجاع المعرفة
        # ==========================

        for item in KNOWLEDGE_PATTERNS:

            for pattern in item["query_patterns"]:

                if re.search(
                    pattern,
                    text,
                    re.IGNORECASE
                ):

                    values = brain.services.query.find(
                        item["relation"]
                    )

                    return brain.services.formatter.format(
                        item["answer"],
                        values
                    )

        return None