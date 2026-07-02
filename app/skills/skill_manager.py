from app.plugins.plugin_loader import PluginLoader


class SkillManager:

    def __init__(self):

        self.skills = PluginLoader().load_plugins()

        self.skills.sort(
            key=lambda skill: getattr(
                skill,
                "PRIORITY",
                100
            )
        )

        print("\n========== Loaded Plugins ==========")

        for skill in self.skills:

            print(
                f"{skill.NAME} "
                f"(Priority={skill.PRIORITY})"
            )

        print("====================================\n")

    def process(self, message, brain):

        for skill in self.skills:

            if not getattr(skill, "ENABLED", True):
                continue

            if skill.can_handle(message, brain):

                return skill.handle(message, brain)

        return "لم أجد Skill مناسبة."