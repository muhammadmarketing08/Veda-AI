import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing
from app.ui.themes.fonts import Fonts

from app.ui.v03.components.common.card import Card


class AIBubble(Card):

    def __init__(self, master, message):

        super().__init__(
            master,
            width=500,
            height=90,
            fg_color=Colors.VEDA_BUBBLE
        )

        self.pack_propagate(False)

        container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        container.pack(
            fill="both",
            expand=True,
            padx=Spacing.LARGE,
            pady=Spacing.MEDIUM
        )

        icon = ctk.CTkLabel(
            container,
            text="🤖",
            font=("Segoe UI Emoji", 24)
        )

        icon.pack(
            anchor="w"
        )

        label = ctk.CTkLabel(
            container,
            text=message,
            justify="left",
            wraplength=420,
            anchor="w",
            font=Fonts.NORMAL,
            text_color=Colors.VEDA_TEXT
        )

        label.pack(
            anchor="w",
            pady=(6, 0)
        )