import customtkinter as ctk

from app.ui.themes.spacing import Spacing
from app.ui.themes.icons import Icons

from app.ui.v03.components.common.card import Card
from app.ui.v03.components.common.avatar import Avatar
from app.ui.v03.components.common.badge import Badge
from app.ui.v03.components.common.label import VedaLabel


class SidebarHeader(Card):

    def __init__(self, master):

        super().__init__(
            master,
            height=185
        )

        self.pack_propagate(False)

        self.build()

    def build(self):

        avatar = Avatar(
            self,
            emoji=Icons.LOGO,
            size=70
        )

        avatar.pack(
            pady=(Spacing.LARGE, 8)
        )

        title = VedaLabel(
            self,
            "Veda AI",
            size="title"
        )

        title.pack()

        version = VedaLabel(
            self,
            "0.3 Alpha • Nova",
            size="small"
        )

        version.pack(
            pady=(4, 10)
        )

        badge = Badge(
            self,
            "🟢 Ready"
        )

        badge.pack()