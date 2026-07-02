import os

from app.skills.base_skill import BaseSkill
from app.file.text_reader import TextReader


class FileSkill(BaseSkill):

    NAME = "File"

    DESCRIPTION = "Read text files."

    PRIORITY = 30

    ENABLED = True

    TRIGGERS = [

        "اقرأ",
        "افتح الملف",
        "read",
        "open file"

    ]

    def __init__(self):

        self.reader = TextReader()

    def can_handle(self, message, brain):

        text = message.lower()

        return any(trigger.lower() in text for trigger in self.TRIGGERS)

    def handle(self, message, brain):

        path = message

        for trigger in self.TRIGGERS:

            path = path.replace(trigger, "")

        path = path.strip()

        if not os.path.exists(path):

            return "❌ الملف غير موجود."

        try:

            content = self.reader.read(path)

            if len(content) > 3000:

                content = content[:3000] + "\n\n..."

            return content

        except Exception as e:

            return f"❌ {e}"