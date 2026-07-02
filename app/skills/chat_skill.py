from app.skills.base_skill import BaseSkill
from app.ai.chat import ask_veda


class ChatSkill(BaseSkill):

    NAME = "Chat"

    DESCRIPTION = "General AI conversation."

    PRIORITY = 999

    ENABLED = True

    TRIGGERS = []

    def can_handle(self, message, brain):

        return True

    def handle(self, message, brain):

        return ask_veda(message)