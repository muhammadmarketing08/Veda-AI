import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.spacing import Spacing

from app.ui.v03.components.sidebar.header import SidebarHeader
from app.ui.v03.components.sidebar.menu import SidebarMenu
from app.ui.v03.components.sidebar.stats import SidebarStats


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            width=280,
            fg_color=Colors.SIDEBAR,
            corner_radius=0
        )

        self.pack_propagate(False)

        self.build()

    def build(self):

        # ==========================
        # Header
        # ==========================

        self.header = SidebarHeader(self)

        self.header.pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=(Spacing.LARGE, Spacing.MEDIUM)
        )

        # ==========================
        # Menu
        # ==========================

        self.menu = SidebarMenu(self)

        self.menu.pack(
            fill="x",
            padx=Spacing.MEDIUM,
            pady=(0, Spacing.LARGE)
        )

        # ==========================
        # Stats
        # ==========================

        self.stats = SidebarStats(self)

        self.stats.pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=(0, Spacing.LARGE)
        )

        # ==========================
        # Spacer
        # ==========================

        spacer = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        spacer.pack(
            expand=True,
            fill="both"
        )