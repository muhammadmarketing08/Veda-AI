from difflib import SequenceMatcher


class FuzzyMatcher:

    def similarity(self, a, b):

        return SequenceMatcher(
            None,
            a.lower(),
            b.lower()
        ).ratio()

    def is_match(self, text, candidates, threshold=0.75):

        best = 0

        for candidate in candidates:

            score = self.similarity(
                text,
                candidate
            )

            if score > best:
                best = score

        return best >= threshold