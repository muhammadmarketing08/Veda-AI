MEMORY_PATTERNS = [

    {
        "key": "owner_name",
        "save": [
            r"اسمي\s+(.+)",
            r"my name is\s+(.+)"
        ],
        "question_ar": "هل تريد أن أتذكر أن اسمك {value}؟",
        "question_en": "Would you like me to remember that your name is {value}?"
    },

    {
        "key": "age",
        "save": [
            r"عمري\s+(\d+)",
            r"i am\s+(\d+)"
        ],
        "question_ar": "هل تريد أن أتذكر أن عمرك {value}؟",
        "question_en": "Would you like me to remember that your age is {value}?"
    },

    {
        "key": "favorite_color",
        "save": [
            r"لوني المفضل\s+(.+)",
            r"my favorite color is\s+(.+)"
        ],
        "question_ar": "هل تريد أن أتذكر أن لونك المفضل هو {value}؟",
        "question_en": "Would you like me to remember that your favorite color is {value}?"
    },

    {
        "key": "country",
        "save": [
            r"انا من\s+(.+)",
            r"i am from\s+(.+)"
        ],
        "question_ar": "هل تريد أن أتذكر أنك من {value}؟",
        "question_en": "Would you like me to remember that you are from {value}?"
    }

]