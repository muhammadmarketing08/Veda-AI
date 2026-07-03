import customtkinter as ctk

from app.ui.themes.colors import Colors

from app.ui.v03.components.sidebar.sidebar import Sidebar
from app.ui.v03.components.chat.chat_view import ChatView


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Veda AI 0.3 Alpha")

        self.geometry("1400x850")

        self.configure(
            fg_color=Colors.WINDOW
        )

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)

        self.grid_rowconfigure(0, weight=1)

        self.build()

    def build(self):

        self.sidebar = Sidebar(self)

        self.sidebar.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.chat = ChatView(self)

        self.chat.grid(
            row=0,
            column=1,
            sticky="nsew"
        )


if __name__ == "__main__":

    app = MainWindow()

    app.mainloop()