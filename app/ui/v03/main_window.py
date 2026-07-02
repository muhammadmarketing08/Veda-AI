import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.brand import Brand

from app.ui.v03.components.sidebar.sidebar import Sidebar


class MainWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(
            f"{Brand.NAME} {Brand.VERSION}"
        )

        self.geometry("1400x900")

        self.minsize(
            1100,
            700
        )

        self.configure(
            fg_color=Colors.WINDOW
        )

        self.create_layout()

    def create_layout(self):

        self.grid_rowconfigure(
            0,
            weight=1
        )

        self.grid_columnconfigure(
            0,
            weight=1
        )

        container = ctk.CTkFrame(
            self,
            fg_color=Colors.WINDOW
        )

        container.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        container.grid_columnconfigure(
            1,
            weight=1
        )

        container.grid_rowconfigure(
            0,
            weight=1
        )

        sidebar = Sidebar(container)

        sidebar.grid(
            row=0,
            column=0,
            sticky="nsw"
        )

        self.container = container