import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing
from app.ui.themes.fonts import Fonts

from app.ui.v03.components.common.card import Card


class UserBubble(Card):

    def __init__(self, master, message):

        super().__init__(
            master,
            width=500,
            height=90,
            fg_color=Colors.USER_BUBBLE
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

        label = ctk.CTkLabel(
            container,
            text=message,
            justify="right",
            wraplength=420,
            anchor="e",
            font=Fonts.NORMAL,
            text_color=Colors.USER_TEXT
        )

        label.pack(
            anchor="e"
        )