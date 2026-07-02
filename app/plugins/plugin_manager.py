import json
import os
import shutil
import zipfile


class PluginManager:

    def __init__(self):

        self.base_dir = os.path.dirname(
            os.path.dirname(
                os.path.dirname(__file__)
            )
        )

        self.plugins_dir = os.path.join(
            self.base_dir,
            "plugins"
        )

    def list_plugins(self):

        plugins = []

        if not os.path.exists(self.plugins_dir):
            return plugins

        for folder in os.listdir(self.plugins_dir):

            manifest = os.path.join(
                self.plugins_dir,
                folder,
                "manifest.json"
            )

            if not os.path.exists(manifest):
                continue

            try:

                with open(
                    manifest,
                    "r",
                    encoding="utf-8"
                ) as f:

                    plugins.append(json.load(f))

            except:

                pass

        return plugins

    def enable(self, name):

        return self._change(name, True)

    def disable(self, name):

        return self._change(name, False)

    def install_zip(self, zip_path):

        if not os.path.exists(zip_path):

            return False, "الملف غير موجود."

        try:

            with zipfile.ZipFile(zip_path, "r") as zip_ref:

                zip_ref.extractall(self.plugins_dir)

            return True, "تم تثبيت الإضافة."

        except Exception as e:

            return False, str(e)

    def uninstall(self, name):

        folder = os.path.join(
            self.plugins_dir,
            name.lower()
        )

        if not os.path.exists(folder):

            return False

        shutil.rmtree(folder)

        return True

    def _change(self, name, state):

        for folder in os.listdir(self.plugins_dir):

            manifest = os.path.join(
                self.plugins_dir,
                folder,
                "manifest.json"
            )

            if not os.path.exists(manifest):
                continue

            with open(
                manifest,
                "r",
                encoding="utf-8"
            ) as f:

                data = json.load(f)

            if data["name"].lower() != name.lower():
                continue

            data["enabled"] = state

            with open(
                manifest,
                "w",
                encoding="utf-8"
            ) as f:

                json.dump(
                    data,
                    f,
                    ensure_ascii=False,
                    indent=4
                )

            return True

        return False