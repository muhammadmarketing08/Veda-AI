KNOWLEDGE_PATTERNS = [

    {
        "relation": "احب",
        "save_patterns": [
            r"انا احب\s+(.+)",
            r"أحب\s+(.+)"
        ],
        "query_patterns": [
            r"ماذا احب",
            r"ماذا أحب",
            r"ما الذي احب",
            r"ما الذي أحب"
        ],
        "question": "هل تريد أن أتذكر أنك تحب {value}؟",
        "answer": "أنت تحب:"
    },

    {
        "relation": "ادرس",
        "save_patterns": [
            r"انا ادرس\s+(.+)",
            r"أدرس\s+(.+)"
        ],
        "query_patterns": [
            r"ماذا ادرس",
            r"ماذا أدرس",
            r"ما الذي ادرس",
            r"ما الذي أدرس"
        ],
        "question": "هل تريد أن أتذكر أنك تدرس {value}؟",
        "answer": "أنت تدرس:"
    },

    {
        "relation": "اعمل",
        "save_patterns": [
            r"انا اعمل\s+(.+)",
            r"أعمل\s+(.+)"
        ],
        "query_patterns": [
            r"اين اعمل",
            r"أين أعمل",
            r"في ماذا اعمل"
        ],
        "question": "هل تريد أن أتذكر أنك تعمل في {value}؟",
        "answer": "أنت تعمل في:"
    },

    {
        "relation": "استخدم",
        "save_patterns": [
            r"انا استخدم\s+(.+)",
            r"أستخدم\s+(.+)"
        ],
        "query_patterns": [
            r"ماذا استخدم",
            r"ماذا أستخدم"
        ],
        "question": "هل تريد أن أتذكر أنك تستخدم {value}؟",
        "answer": "أنت تستخدم:"
    },

    {
        "relation": "افضل",
        "save_patterns": [
            r"انا افضل\s+(.+)",
            r"أفضل\s+(.+)"
        ],
        "query_patterns": [
            r"ماذا افضل",
            r"ماذا أفضل"
        ],
        "question": "هل تريد أن أتذكر أنك تفضل {value}؟",
        "answer": "أنت تفضل:"
    }

]