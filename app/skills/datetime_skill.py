from app.skills.base_skill import BaseSkill
from datetime import datetime


class DateTimeSkill(BaseSkill):

    NAME = "DateTime"

    DESCRIPTION = "Returns the current date and time."

    PRIORITY = 15

    ENABLED = True

    TRIGGERS = [

        "كم الساعة",
        "الساعة كم",
        "الوقت",
        "ما الوقت",
        "الساعة",
        "ما تاريخ اليوم",
        "تاريخ اليوم",
        "اليوم كم",
        "today",
        "date",
        "what time",
        "time"

    ]

    TIME_KEYWORDS = [

        "كم الساعة",
        "الساعة كم",
        "الوقت",
        "ما الوقت",
        "الساعة",
        "what time",
        "time"

    ]

    DATE_KEYWORDS = [

        "ما تاريخ اليوم",
        "تاريخ اليوم",
        "اليوم كم",
        "today",
        "date"

    ]

    def can_handle(self, message, brain):

        text = message.lower()

        return any(trigger.lower() in text for trigger in self.TRIGGERS)

    def handle(self, message, brain):

        text = message.lower()

        now = datetime.now()

        if any(word.lower() in text for word in self.TIME_KEYWORDS):

            return f"🕒 الوقت الآن: {now.strftime('%H:%M:%S')}"

        if any(word.lower() in text for word in self.DATE_KEYWORDS):

            return f"📅 تاريخ اليوم: {now.strftime('%Y-%m-%d')}"

        return "لم أفهم طلب الوقت أو التاريخ."