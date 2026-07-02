from app.skills.base_skill import BaseSkill
from app.plugins.plugin_manager import PluginManager


class PluginSkill(BaseSkill):

    NAME = "Plugin"

    DESCRIPTION = "Manage Veda plugins."

    PRIORITY = 1

    ENABLED = True

    TRIGGERS = [

        "اعرض الإضافات",
        "اعرض الاضافات",
        "الإضافات",
        "الاضافات",
        "plugins",
        "ثبت",
        "install",
        "عطل",
        "فعل",
        "احذف"

    ]

    def __init__(self):

        self.manager = PluginManager()

    def can_handle(self, message, brain):

        text = message.lower()

        return any(
            trigger.lower() in text
            for trigger in self.TRIGGERS
        )

    def handle(self, message, brain):

        text = message.lower()

        # ==========================
        # List
        # ==========================

        if (
            "الإضافات" in text
            or "الاضافات" in text
            or "plugins" in text
        ):

            plugins = self.manager.list_plugins()

            result = "📦 Plugins:\n\n"

            for plugin in plugins:

                state = "✅" if plugin.get(
                    "enabled",
                    True
                ) else "❌"

                result += (
                    f"{state} "
                    f"{plugin['name']} "
                    f" v{plugin['version']}\n"
                )

            return result

        # ==========================
        # Install ZIP
        # ==========================

        if text.startswith("ثبت"):

            path = message[3:].strip()

            ok, msg = self.manager.install_zip(path)

            if ok:

                return "✅ " + msg + "\nأعد تشغيل Veda لتحميل الإضافة."

            return "❌ " + msg

        # ==========================
        # Enable
        # ==========================

        if text.startswith("فعل"):

            name = message[3:].strip()

            if self.manager.enable(name):

                return "✅ تم تفعيل الإضافة."

            return "❌ لم أجد الإضافة."

        # ==========================
        # Disable
        # ==========================

        if text.startswith("عطل"):

            name = message[3:].strip()

            if self.manager.disable(name):

                return "✅ تم تعطيل الإضافة."

            return "❌ لم أجد الإضافة."

        # ==========================
        # Delete
        # ==========================

        if text.startswith("احذف"):

            name = message[4:].strip()

            if self.manager.uninstall(name):

                return "🗑 تم حذف الإضافة.\nأعد تشغيل Veda."

            return "❌ لم أجد الإضافة."

        return "لم أفهم الأمر."