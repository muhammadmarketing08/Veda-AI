import re


class TextNormalizer:

    def normalize(self, text: str) -> str:

        text = text.lower()

        # إزالة التشكيل
        text = re.sub(r'[\u064B-\u065F]', '', text)

        # توحيد الحروف
        text = text.replace("أ", "ا")
        text = text.replace("إ", "ا")
        text = text.replace("آ", "ا")
        text = text.replace("ى", "ي")
        text = text.replace("ة", "ه")
        text = text.replace("ؤ", "و")
        text = text.replace("ئ", "ي")

        # إزالة الرموز
        text = re.sub(r"[^\w\s]", "", text)

        # إزالة المسافات الزائدة
        text = re.sub(r"\s+", " ", text).strip()

        return text