import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing


class InputBar(ctk.CTkFrame):

    def __init__(self, master, send_callback):

        super().__init__(
            master,
            height=80,
            fg_color=Colors.SIDEBAR
        )

        self.send_callback = send_callback

        self.pack_propagate(False)

        self.build()

    def build(self):

        self.entry = ctk.CTkEntry(
            self,
            placeholder_text="اكتب رسالة إلى Veda...",
            height=42
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(Spacing.LARGE, 10),
            pady=20
        )

        self.entry.bind("<Return>", self.on_enter)

        self.send = ctk.CTkButton(
            self,
            text="➤",
            width=50,
            height=42,
            command=self.on_send
        )

        self.send.pack(
            side="right",
            padx=(0, Spacing.LARGE),
            pady=20
        )

    def on_enter(self, event):

        self.on_send()

    def on_send(self):

        text = self.entry.get().strip()

        if not text:
            return

        self.entry.delete(0, "end")

        self.send_callback(text)