import customtkinter as ctk


class ChatPanel(ctk.CTkTextbox):

    def __init__(self, master):

        super().__init__(
            master=master,
            font=("Arial", 16),
            wrap="word"
        )

        self.configure(state="disabled")

    def _write(self, text):

        self.configure(state="normal")
        self.insert("end", text)
        self.configure(state="disabled")
        self.see("end")

    def add_user_message(self, message):

        self._write(
            f"\n👤 Muhammad\n{message}\n\n"
        )

    # ⭐ هذه الدالة كانت ناقصة
    def add_veda_message(self, message):

        self._write(
            f"🤖 Veda\n{message}\n\n"
        )

    def show_thinking(self):

        self.add_veda_message("🧠 Thinking...")

    def replace_thinking(self, reply):

        self.configure(state="normal")

        content = self.get("1.0", "end")

        thinking = "🤖 Veda\n🧠 Thinking...\n\n"

        if thinking in content:

            content = content.replace(
                thinking,
                f"🤖 Veda\n{reply}\n\n",
                1
            )

            self.delete("1.0", "end")
            self.insert("1.0", content)

        else:

            self.insert(
                "end",
                f"🤖 Veda\n{reply}\n\n"
            )

        self.configure(state="disabled")
        self.see("end")

    def clear_chat(self):

        self.configure(state="normal")
        self.delete("1.0", "end")
        self.configure(state="disabled")