import customtkinter as ctk

from app.ui.themes.colors import Colors


class Separator(ctk.CTkFrame):

    def __init__(
        self,
        master,
        height=1
    ):

        super().__init__(
            master,
            height=height,
            fg_color=Colors.CHAT,
            corner_radius=0
        )