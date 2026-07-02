import customtkinter as ctk

from app.ui.themes.colors import Colors


class Avatar(ctk.CTkFrame):

    def __init__(
        self,
        master,
        is_user=False
    ):

        super().__init__(
            master,
            width=42,
            height=42,
            fg_color="transparent"
        )

        self.pack_propagate(False)

        icon = "👤" if is_user else "🤖"

        color = (
            Colors.USER_BUBBLE
            if is_user
            else Colors.ACCENT
        )

        circle = ctk.CTkFrame(
            self,
            width=42,
            height=42,
            corner_radius=21,
            fg_color=color
        )

        circle.pack(fill="both", expand=True)

        label = ctk.CTkLabel(
            circle,
            text=icon,
            text_color="white",
            font=("Segoe UI Emoji", 18)
        )

        label.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )