import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.fonts import Fonts
from app.ui.themes.radius import Radius


class Badge(ctk.CTkFrame):

    def __init__(
        self,
        master,
        text,
        color=Colors.SUCCESS,
        width=110,
        height=34
    ):

        super().__init__(
            master,
            width=width,
            height=height,
            fg_color=color,
            corner_radius=Radius.ROUND
        )

        self.pack_propagate(False)

        self.label = ctk.CTkLabel(
            self,
            text=text,
            font=Fonts.SMALL,
            text_color="white"
        )

        self.label.pack(expand=True)

    def set_text(self, text):

        self.label.configure(text=text)

    def set_color(self, color):

        self.configure(fg_color=color)