from app.memory.knowledge_memory import KnowledgeMemory


class KnowledgeQuery:

    def find(self, relation):

        # نقرأ الملف من جديد في كل عملية بحث
        memory = KnowledgeMemory()

        items = memory.find(relation)

        if not items:
            return []

        return [item["value"] for item in items]