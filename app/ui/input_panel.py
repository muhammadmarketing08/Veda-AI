import customtkinter as ctk


class InputPanel(ctk.CTkFrame):

    def __init__(self, master, send_callback):

        super().__init__(master)

        self.columnconfigure(0, weight=1)

        self.entry = ctk.CTkEntry(
            self,
            height=40,
            font=("Arial", 16),
            placeholder_text="اكتب رسالتك هنا..."
        )

        self.entry.grid(
            row=0,
            column=0,
            padx=(0, 10),
            pady=10,
            sticky="ew"
        )

        self.entry.bind("<Return>", send_callback)

        self.send_button = ctk.CTkButton(
            self,
            text="إرسال",
            width=100,
            command=send_callback
        )

        self.send_button.grid(
            row=0,
            column=1,
            padx=5
        )

        self.voice_button = ctk.CTkButton(
            self,
            text="🎤",
            width=50,
            state="disabled"
        )

        self.voice_button.grid(
            row=0,
            column=2,
            padx=(5, 0)
        )

    def get_message(self):

        return self.entry.get().strip()

    def clear(self):

        self.entry.delete(0, "end")

    def focus(self):

        self.entry.focus()