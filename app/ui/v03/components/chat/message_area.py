import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing

from app.ui.v03.components.chat.bubble_ai import AIBubble
from app.ui.v03.components.chat.bubble_user import UserBubble


class MessageArea(ctk.CTkScrollableFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color=Colors.WINDOW
        )

        self.pack_propagate(False)

    def add_ai_message(self, text):

        row = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=8
        )

        bubble = AIBubble(row, text)

        bubble.pack(
            anchor="w"
        )

        self._scroll_bottom()

    def add_user_message(self, text):

        row = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=8
        )

        bubble = UserBubble(row, text)

        bubble.pack(
            anchor="e"
        )

        self._scroll_bottom()

    def _scroll_bottom(self):

        self.update_idletasks()

        self._parent_canvas.yview_moveto(1.0)