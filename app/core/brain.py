import re

from app.memory.memory_request import MemoryRequest
from app.memory.memory_patterns import MEMORY_PATTERNS

from app.services.service_container import ServiceContainer

from app.skills.skill_manager import SkillManager


class VedaBrain:

    def __init__(self):

        self.version = "1.0 Alpha"

        # ==========================
        # Services
        # ==========================

        self.services = ServiceContainer()

        # للتوافق مع الكود القديم
        self.memory = self.services.memory

        self.normalizer = self.services.normalizer

        self.fuzzy = self.services.fuzzy

        # ==========================
        # Skills
        # ==========================

        self.skills = SkillManager()

        self.pending_request = None

    def process(self, message: str):

        self.pending_request = None

        text = self.normalizer.normalize(message)

        # ==========================
        # اكتشاف معلومات للحفظ
        # ==========================

        for item in MEMORY_PATTERNS:

            for pattern in item["save"]:

                match = re.search(
                    pattern,
                    text,
                    re.IGNORECASE
                )

                if match:

                    value = match.group(1).strip()

                    question = item["question_ar"]

                    if re.search(r"[a-zA-Z]", message):

                        question = item["question_en"]

                    self.pending_request = MemoryRequest(
                        key=item["key"],
                        value=value,
                        question=question.format(value=value)
                    )

                    return "حسنًا."

        # ==========================
        # تشغيل المهارات
        # ==========================

        return self.skills.process(
            message,
            self
        )