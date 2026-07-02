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
            master=master,
            width=width,
            height=height,
            corner_radius=corner_radius,
            fg_color=fg_color,
            border_width=border_width,
            border_color=border_color,
            **kwargs
        )

        self.grid_propagate(False)