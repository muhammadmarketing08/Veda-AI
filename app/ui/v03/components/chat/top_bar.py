import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.fonts import Fonts
from app.ui.themes.spacing import Spacing


class TopBar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            height=70,
            fg_color=Colors.SIDEBAR
        )

        self.pack_propagate(False)

        self.build()

    def build(self):

        left = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        left.pack(
            side="left",
            fill="y",
            padx=Spacing.LARGE
        )

        title = ctk.CTkLabel(
            left,
            text="🤖 Veda AI",
            font=Fonts.HEADER,
            text_color=Colors.PRIMARY_TEXT
        )

        title.pack(anchor="w", pady=(12, 0))

        status = ctk.CTkLabel(
            left,
            text="Ready",
            font=Fonts.SMALL,
            text_color=Colors.SUCCESS
        )

        status.pack(anchor="w")

        settings = ctk.CTkButton(
            self,
            text="⚙",
            width=40,
            height=40
        )

        settings.pack(
            side="right",
            padx=Spacing.LARGE,
            pady=15
        )