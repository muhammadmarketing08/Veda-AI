import customtkinter as ctk


class MemoryPanel(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(master)

        self.on_yes = None
        self.on_no = None

        self.title = ctk.CTkLabel(
            self,
            text="🧠 Veda Memory",
            font=("Arial", 18, "bold")
        )

        self.title.pack(pady=(10, 5))

        self.message = ctk.CTkLabel(
            self,
            text="",
            wraplength=800,
            justify="center",
            font=("Arial", 15)
        )

        self.message.pack(pady=5)

        self.buttons = ctk.CTkFrame(self)
        self.buttons.pack(pady=10)

        self.yes_button = ctk.CTkButton(
            self.buttons,
            text="✔ Yes",
            width=120,
            command=self._yes_pressed
        )

        self.yes_button.pack(side="left", padx=10)

        self.no_button = ctk.CTkButton(
            self.buttons,
            text="✖ No",
            width=120,
            command=self._no_pressed
        )

        self.no_button.pack(side="left", padx=10)

    def show_request(self, text):

        self.message.configure(text=text)

        self.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

    def hide(self):

        self.pack_forget()

    def set_callbacks(self, yes_callback, no_callback):

        self.on_yes = yes_callback
        self.on_no = no_callback

    def _yes_pressed(self):

        if self.on_yes:
            self.on_yes()

    def _no_pressed(self):

        if self.on_no:
            self.on_no()