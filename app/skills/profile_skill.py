from app.skills.base_skill import BaseSkill

from app.memory.memory_manager import MemoryManager
from app.memory.knowledge_memory import KnowledgeMemory


class ProfileSkill(BaseSkill):

    NAME = "Profile"

    DESCRIPTION = "Shows everything known about the user."

    PRIORITY = 3

    ENABLED = True

    TRIGGERS = [

        "ماذا تعرف عني",
        "ماذا تعرف",
        "ما الذي تعرفه عني",
        "اعرض معلوماتي",
        "اعرض ما تعرفه عني"

    ]

    def __init__(self):

        self.memory = MemoryManager()

        self.knowledge = KnowledgeMemory()

    def can_handle(self, message, brain):

        text = brain.normalizer.normalize(message)

        return any(trigger in text for trigger in self.TRIGGERS)

    def handle(self, message, brain):

        lines = []

        if self.memory.has("owner_name"):
            lines.append(f"• اسمك: {self.memory.recall('owner_name')}")

        if self.memory.has("age"):
            lines.append(f"• عمرك: {self.memory.recall('age')}")

        if self.memory.has("country"):
            lines.append(f"• بلدك: {self.memory.recall('country')}")

        if self.memory.has("favorite_color"):
            lines.append(f"• لونك المفضل: {self.memory.recall('favorite_color')}")

        knowledge = self.knowledge.all()

        if knowledge:

            lines.append("")
            lines.append("📚 كما أعرف:")

            for item in knowledge:

                relation = item["relation"]
                value = item["value"]

                if relation == "احب":
                    lines.append(f"• تحب {value}")

                elif relation == "ادرس":
                    lines.append(f"• تدرس {value}")

                elif relation == "اعمل":
                    lines.append(f"• تعمل في {value}")

                elif relation == "استخدم":
                    lines.append(f"• تستخدم {value}")

                elif relation == "افضل":
                    lines.append(f"• تفضل {value}")

        if not lines:

            return "لا أعرف أي معلومات عنك بعد."

        return "👤 هذا ما أعرفه عنك:\n\n" + "\n".join(lines)