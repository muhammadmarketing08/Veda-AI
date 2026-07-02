import customtkinter as ctk

from app.ui.themes.colors import Colors


class Avatar(ctk.CTkFrame):

    def __init__(
        self,
        master,
        emoji="🤖",
        size=60
    ):

        super().__init__(
            master,
            width=size,
            height=size,
            corner_radius=size // 2,
            fg_color=Colors.ACCENT
        )

        self.pack_propagate(False)

        icon = ctk.CTkLabel(
            self,
            text=emoji,
            font=("Segoe UI Emoji", int(size / 2))
        )

        icon.pack(expand=True)