import customtkinter as ctk

from app.ui.themes.spacing import Spacing
from app.ui.themes.icons import Icons

from app.ui.v03.components.common.card import Card
from app.ui.v03.components.common.label import VedaLabel
from app.ui.v03.components.common.separator import Separator


class SidebarStats(Card):

    def __init__(self, master):

        super().__init__(
            master,
            height=190
        )

        self.pack_propagate(False)

        self.build()

    def build(self):

        title = VedaLabel(
            self,
            "System",
            size="title"
        )

        title.pack(
            anchor="w",
            padx=Spacing.LARGE,
            pady=(15, 10)
        )

        self.add_item(Icons.MEMORY, "Memory", "128 Items")

        Separator(self).pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=6
        )

        self.add_item(Icons.KNOWLEDGE, "Knowledge", "41 Facts")

        Separator(self).pack(
            fill="x",
            padx=Spacing.LARGE,
            pady=6
        )

        self.add_item(Icons.PLUGINS, "Plugins", "8 Loaded")

    def add_item(self, icon, title, value):

        row = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=Spacing.LARGE
        )

        left = VedaLabel(
            row,
            f"{icon} {title}"
        )

        left.pack(
            side="left"
        )

        right = VedaLabel(
            row,
            value,
            size="small"
        )

        right.pack(
            side="right"
        )