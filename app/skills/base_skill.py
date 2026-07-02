class BaseSkill:

    NAME = "Base Skill"

    DESCRIPTION = ""

    PRIORITY = 100

    ENABLED = True

    TRIGGERS = []

    def can_handle(self, message, brain):

        text = message.lower()

        for trigger in self.TRIGGERS:

            if trigger.lower() in text:

                return True

        return False

    def handle(self, message, brain):

        raise NotImplementedError()