import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.fonts import Fonts


class ChatBubble(ctk.CTkFrame):

    def __init__(
        self,
        master,
        message,
        is_user=False
    ):

        super().__init__(
            master,
            fg_color="transparent"
        )

        if is_user:

            bubble_color = Colors.USER_BUBBLE
            anchor = "e"

        else:

            bubble_color = Colors.VEDA_BUBBLE
            anchor = "w"

        bubble = ctk.CTkFrame(
            self,
            fg_color=bubble_color,
            corner_radius=18
        )

        bubble.pack(
            anchor=anchor,
            padx=15,
            pady=6
        )

        label = ctk.CTkLabel(
            bubble,
            text=message,
            font=Fonts.CHAT,
            text_color=Colors.PRIMARY_TEXT,
            justify="left",
            wraplength=500
        )

        label.pack(
            padx=16,
            pady=12
        )