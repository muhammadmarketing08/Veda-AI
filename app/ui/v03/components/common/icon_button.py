import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.radius import Radius
from app.ui.themes.fonts import Fonts


class IconButton(ctk.CTkButton):

    def __init__(
        self,
        master,
        text,
        command=None
    ):

        super().__init__(

            master,

            text=text,

            command=command,

            height=44,

            anchor="w",

            corner_radius=Radius.MEDIUM,

            fg_color="transparent",

            hover_color=Colors.CHAT,

            text_color=Colors.PRIMARY_TEXT,

            font=Fonts.NORMAL
        )

        self.selected = False

    def select(self):

        self.selected = True

        self.configure(

            fg_color=Colors.ACCENT

        )

    def unselect(self):

        self.selected = False

        self.configure(

            fg_color="transparent"

        )