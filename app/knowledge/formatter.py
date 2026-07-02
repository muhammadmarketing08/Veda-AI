class KnowledgeFormatter:

    def format(self, title, values):

        if not values:

            return "لا أعرف."

        if len(values) == 1:

            return f"{title} {values[0]}."

        text = title + "\n\n"

        for value in values:

            text += f"• {value}\n"

        return text.strip()