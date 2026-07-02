import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing

from app.ui.v03.components.sidebar.header import SidebarHeader
from app.ui.v03.components.sidebar.menu import SidebarMenu


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            width=280,
            fg_color=Colors.SIDEBAR,
            corner_radius=0
        )

        self.grid_propagate(False)

        self.build()

    def build(self):

        # -----------------------
        # Header
        # -----------------------

        header = SidebarHeader(self)

        header.pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=(Spacing.LARGE, Spacing.MEDIUM)
        )

        # -----------------------
        # Menu
        # -----------------------

        menu = SidebarMenu(self)

        menu.pack(
            fill="x",
            pady=(0, Spacing.LARGE)
        )

        # -----------------------
        # مساحة فارغة مؤقتاً
        # -----------------------

        filler = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        filler.pack(
            expand=True,
            fill="both"
        )