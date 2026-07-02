import json
import os


class KnowledgeMemory:

    def __init__(self):

        base_dir = os.path.dirname(
            os.path.dirname(
                os.path.dirname(__file__)
            )
        )

        self.file = os.path.join(
            base_dir,
            "data",
            "knowledge.json"
        )

        self.data = self.load()

    def load(self):

        if not os.path.exists(self.file):
            return []

        try:

            with open(
                self.file,
                "r",
                encoding="utf-8"
            ) as f:

                return json.load(f)

        except:

            return []

    def save(self):

        os.makedirs(
            os.path.dirname(self.file),
            exist_ok=True
        )

        with open(
            self.file,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                self.data,
                f,
                ensure_ascii=False,
                indent=4
            )

    def add(self, subject, relation, value):

        item = {
            "subject": subject,
            "relation": relation,
            "value": value
        }

        if item not in self.data:

            self.data.append(item)

            self.save()

    def find(self, relation):

        results = []

        for item in self.data:

            if item["relation"] == relation:

                results.append(item)

        return results

    def remove(self, relation, value):

        self.data = [

            item for item in self.data

            if not (
                item["relation"] == relation
                and item["value"] == value
            )

        ]

        self.save()

    def all(self):

        return self.data