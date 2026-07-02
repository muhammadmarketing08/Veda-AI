import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.fonts import Fonts


class VedaLabel(ctk.CTkLabel):

    def __init__(
        self,
        master,
        text,
        size="normal"
    ):

        font = Fonts.NORMAL

        if size == "title":
            font = Fonts.HEADER

        elif size == "small":
            font = Fonts.SMALL

        super().__init__(
            master,
            text=text,
            font=font,
            text_color=Colors.PRIMARY_TEXT
        )