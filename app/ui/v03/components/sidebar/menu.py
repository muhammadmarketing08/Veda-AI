import customtkinter as ctk

from app.ui.themes.icons import Icons
from app.ui.themes.spacing import Spacing

from app.ui.v03.components.common.icon_button import IconButton


class SidebarMenu(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="transparent"
        )

        self.buttons = {}

        self.build()

    def build(self):

        items = [

            ("chat", f"{Icons.CHAT}  Chat"),

            ("memory", f"{Icons.MEMORY}  Memory"),

            ("knowledge", f"{Icons.KNOWLEDGE}  Knowledge"),

            ("profile", f"{Icons.PROFILE}  Profile"),

            ("plugins", f"{Icons.PLUGINS}  Plugins"),

            ("settings", f"{Icons.SETTINGS}  Settings")

        ]

        for key, text in items:

            button = IconButton(

                self,

                text=text,

                command=lambda k=key: self.select(k)

            )

            button.pack(

                fill="x",

                padx=Spacing.MEDIUM,

                pady=4

            )

            self.buttons[key] = button

        self.select("chat")

    def select(self, key):

        for name, button in self.buttons.items():

            if name == key:

                button.select()

            else:

                button.unselect()