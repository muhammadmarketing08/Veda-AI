import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.fonts import Fonts


class TopBar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            height=70,
            fg_color=Colors.CHAT,
            corner_radius=0
        )

        self.pack_propagate(False)

        # ======================
        # عنوان Veda
        # ======================

        title = ctk.CTkLabel(
            self,
            text="🤖 Veda AI",
            font=Fonts.HEADER,
            text_color=Colors.PRIMARY_TEXT
        )

        title.pack(
            side="left",
            padx=20
        )

        # ======================
        # الحالة
        # ======================

        status = ctk.CTkLabel(
            self,
            text="🟢 Ready",
            font=Fonts.NORMAL,
            text_color=Colors.SECONDARY_TEXT
        )

        status.pack(
            side="left"
        )

        # ======================
        # زر محادثة جديدة
        # ======================

        new_chat = ctk.CTkButton(
            self,
            text="+ New Chat",
            width=120
        )

        new_chat.pack(
            side="right",
            padx=20
        )