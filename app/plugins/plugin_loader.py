import importlib.util
import json
import os


class PluginLoader:

    def __init__(self):

        self.plugins = []

    def load_plugins(self):

        base_dir = os.path.dirname(
            os.path.dirname(
                os.path.dirname(__file__)
            )
        )

        plugins_dir = os.path.join(
            base_dir,
            "plugins"
        )

        if not os.path.exists(plugins_dir):
            return []

        loaded = []

        for folder in os.listdir(plugins_dir):

            plugin_folder = os.path.join(
                plugins_dir,
                folder
            )

            if not os.path.isdir(plugin_folder):
                continue

            manifest_path = os.path.join(
                plugin_folder,
                "manifest.json"
            )

            if not os.path.exists(manifest_path):
                continue

            with open(
                manifest_path,
                "r",
                encoding="utf-8"
            ) as f:

                manifest = json.load(f)

            if not manifest.get("enabled", True):
                continue

            entry = manifest.get(
                "entry",
                "plugin.py"
            )

            plugin_path = os.path.join(
                plugin_folder,
                entry
            )

            spec = importlib.util.spec_from_file_location(
                folder,
                plugin_path
            )

            module = importlib.util.module_from_spec(spec)

            spec.loader.exec_module(module)

            loaded.append(module.load())

        return loaded