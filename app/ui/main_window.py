import customtkinter as ctk

from app.ui.chat_panel import ChatPanel
from app.ui.input_panel import InputPanel
from app.ui.memory_panel import MemoryPanel
from app.ui.status_bar import StatusBar


class MainWindow(ctk.CTk):

    def __init__(self, send_callback):

        super().__init__()

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("Veda AI v0.2 Alpha")
        self.geometry("1100x750")

        # ===== العنوان =====

        title = ctk.CTkLabel(
            self,
            text="🤖 Veda AI",
            font=("Arial", 30, "bold")
        )

        title.pack(pady=(20, 10))

        # ===== المحادثة =====

        self.chat = ChatPanel(self)
        self.chat.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 10)
        )

        # ===== الذاكرة =====

        self.memory = MemoryPanel(self)
        self.memory.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

        # نخفيه عند البداية
        self.memory.hide()

        # ===== الحالة =====

        self.status = StatusBar(self)
        self.status.pack(
            fill="x",
            padx=15,
            pady=(0, 10)
        )

        # ===== الإدخال =====

        self.input = InputPanel(
            self,
            send_callback
        )

        self.input.pack(
            fill="x",
            padx=15,
            pady=(0, 15)
        )

        self.input.focus()