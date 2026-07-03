import customtkinter as ctk

from app.ui.themes.colors import Colors

from app.ui.v03.components.chat.top_bar import TopBar
from app.ui.v03.components.chat.message_area import MessageArea
from app.ui.v03.components.chat.input_bar import InputBar


class ChatView(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color=Colors.WINDOW
        )

        self.build()

    def build(self):

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)

        self.topbar = TopBar(self)

        self.topbar.grid(
            row=0,
            column=0,
            sticky="ew"
        )

        self.messages = MessageArea(self)

        self.messages.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        self.input = InputBar(
            self,
            self.send_message
        )

        self.input.grid(
            row=2,
            column=0,
            sticky="ew"
        )

        # رسالة البداية

        self.messages.add_ai_message(
            "👋 مرحباً محمد!\nأنا Veda AI.\nكيف أستطيع مساعدتك اليوم؟"
        )

    def send_message(self, text):

        # رسالة المستخدم

        self.messages.add_user_message(text)

        # رد مؤقت

        self.after(
            500,
            lambda: self.messages.add_ai_message(
                "استلمت رسالتك:\n\n" + text
            )
        )