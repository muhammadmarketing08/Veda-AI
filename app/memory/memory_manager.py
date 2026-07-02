import json
import os


class MemoryManager:

    def __init__(self):

        base_dir = os.path.dirname(
            os.path.dirname(
                os.path.dirname(__file__)
            )
        )

        self.memory_file = os.path.abspath(
            os.path.join(
                base_dir,
                "data",
                "memory.json"
            )
        )

        print("=" * 60)
        print("Memory file used:")
        print(self.memory_file)
        print("=" * 60)

        self.memory = self.load()

    def load(self):

        if not os.path.exists(self.memory_file):

            print("Memory file not found.")

            return {}

        try:

            with open(
                self.memory_file,
                "r",
                encoding="utf-8"
            ) as file:

                data = json.load(file)

                print("Loaded:", data)

                return data

        except Exception as e:

            print("LOAD ERROR:", e)

            return {}

    def save(self):

        try:

            os.makedirs(
                os.path.dirname(self.memory_file),
                exist_ok=True
            )

            with open(
                self.memory_file,
                "w",
                encoding="utf-8"
            ) as file:

                json.dump(
                    self.memory,
                    file,
                    ensure_ascii=False,
                    indent=4
                )

            print("Saved:", self.memory)
            print("Saved to:", self.memory_file)

            # للتأكد أن الملف كُتب فعلاً
            with open(
                self.memory_file,
                "r",
                encoding="utf-8"
            ) as file:

                print("File content after save:")
                print(file.read())

        except Exception as e:

            print("SAVE ERROR:", e)

    def remember(self, key, value):

        print(f"Remember -> {key} = {value}")

        self.memory[key] = value

        self.save()

    def recall(self, key):

        return self.memory.get(key)

    def has(self, key):

        return key in self.memory

    def forget(self, key):

        if key in self.memory:

            del self.memory[key]

            self.save()

    def all(self):

        return self.memory