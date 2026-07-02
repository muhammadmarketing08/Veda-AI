from app.memory.memory_manager import MemoryManager
from app.memory.knowledge_memory import KnowledgeMemory

from app.core.text_normalizer import TextNormalizer
from app.core.fuzzy_match import FuzzyMatcher

from app.knowledge.extractor import KnowledgeExtractor
from app.knowledge.query import KnowledgeQuery
from app.knowledge.formatter import KnowledgeFormatter


class ServiceContainer:

    def __init__(self):

        # ==========================
        # Memory Services
        # ==========================

        self.memory = MemoryManager()

        self.knowledge = KnowledgeMemory()

        # ==========================
        # Knowledge Engine
        # ==========================

        self.extractor = KnowledgeExtractor()

        self.query = KnowledgeQuery()

        self.formatter = KnowledgeFormatter()

        # ==========================
        # Core Services
        # ==========================

        self.normalizer = TextNormalizer()

        self.fuzzy = FuzzyMatcher()