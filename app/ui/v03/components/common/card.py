import customtkinter as ctk

from app.ui.themes.colors import Colors
from app.ui.themes.radius import Radius


class Card(ctk.CTkFrame):

    def __init__(
        self,
        master,
        width=200,
        height=100,
        corner_radius=Radius.LARGE,
        fg_color=None,
        border_width=1,
        border_color=None,
        **kwargs
    ):

        if fg_color is None:
            fg_color = Colors.SURFACE

        if border_color is None:
            border_color = Colors.BORDER

        super().__init__(
            master,
            width=width,
            height=height,
            fg_color=fg_color,
            corner_radius=corner_radius,
            border_width=border_width,
            border_color=border_color,
            **kwargs
        )

        self.pack_propagate(False)