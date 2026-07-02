from app.skills.base_skill import BaseSkill
from app.memory.memory_answers import MEMORY_ANSWERS


class MemorySkill(BaseSkill):

    NAME = "Memory"

    DESCRIPTION = "Stores and recalls user information."

    PRIORITY = 5

    ENABLED = True

    TRIGGERS = [
        "اسمي",
        "ما اسمي",
        "من انا",
        "كم عمري",
        "عمري",
        "لوني",
        "لوني المفضل",
        "بلدي",
        "من اي دولة",
        "اين اعيش"
    ]

    def can_handle(self, message, brain):

        text = brain.normalizer.normalize(message)

        for _, questions in MEMORY_ANSWERS.items():

            if brain.fuzzy.is_match(text, questions):

                return True

        if any(
            word in text
            for word in [
                "ادرس",
                "أدرس",
                "احب",
                "أحب",
                "اعمل",
                "أعمل",
                "استخدم",
                "أستخدم",
                "افضل",
                "أفضل"
            ]
        ):

            return True

        return False

    def handle(self, message, brain):

        text = brain.normalizer.normalize(message)

        # ==========================
        # Memory.json
        # ==========================

        for key, questions in MEMORY_ANSWERS.items():

            if brain.fuzzy.is_match(text, questions):

                if not brain.memory.has(key):
                    return "لا أعرف هذه المعلومة بعد."

                value = brain.memory.recall(key)

                if key == "owner_name":
                    return f"اسمك هو {value}."

                if key == "age":
                    return f"عمرك {value} سنة."

                if key == "favorite_color":
                    return f"لونك المفضل هو {value}."

                if key == "country":
                    return f"أنت من {value}."

                return str(value)

        # ==========================
        # Facts.json
        # ==========================

        for fact in brain.facts.all():

            fact_text = brain.normalizer.normalize(fact)

            words = fact_text.split()

            score = 0

            for word in words:

                if len(word) < 3:
                    continue

                if word in text:

                    score += 1

            if score >= 2:

                return fact

        return None