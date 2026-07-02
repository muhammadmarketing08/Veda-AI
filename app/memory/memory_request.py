class MemoryRequest:

    def __init__(
        self,
        key,
        value,
        question,
        memory_type="memory",
        relation=None
    ):

        self.key = key
        self.value = value
        self.question = question

        # نوع الذاكرة:
        # memory -> memory.json
        # knowledge -> knowledge.json
        self.memory_type = memory_type

        # للعلاقات مثل:
        # أحب، أدرس، أعمل...
        self.relation = relation

        self.accepted = False