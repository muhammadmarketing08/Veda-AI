from app.skills.base_skill import BaseSkill
from app.services.web_search import WebSearch


class InternetSkill(BaseSkill):

    NAME = "Internet"

    DESCRIPTION = "Search the Internet."

    PRIORITY = 20

    ENABLED = True

    TRIGGERS = [

        "ابحث",
        "ابحث عن",
        "ابحث في الانترنت",
        "ابحث في الإنترنت",
        "بحث",
        "search",
        "look up",
        "find"

    ]

    def __init__(self):

        self.web = WebSearch()

    def can_handle(self, message, brain):

        text = message.lower()

        return any(trigger.lower() in text for trigger in self.TRIGGERS)

    def handle(self, message, brain):

        query = message

        for trigger in self.TRIGGERS:

            query = query.replace(trigger, "")

        query = query.strip()

        if not query:

            return "ماذا تريد أن أبحث عنه؟"

        return self.web.search(query)