import re

from app.core.text_normalizer import TextNormalizer


class IntentDetector:

    def __init__(self):

        self.normalizer = TextNormalizer()

    def detect(self, message: str):

        text = self.normalizer.normalize(message)

        intents = {

            "GET_OWNER_NAME": [

                r"ما اسمي",
                r"ما هو اسمي",
                r"من انا",
                r"تعرف اسمي",
                r"هل تعرف اسمي",
                r"هل تتذكر اسمي",
                r"شو اسمي",
                r"اسمي ايش",
                r"مين انا",

                r"what is my name",
                r"whats my name",
                r"who am i",
                r"do you know my name",
                r"do you remember my name"
            ]

        }

        for intent, patterns in intents.items():

            for pattern in patterns:

                if re.search(pattern, text):
                    return intent

        return None