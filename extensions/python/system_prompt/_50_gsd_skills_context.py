from python.helpers.extension import Extension


class GsdSkillsContext(Extension):

    async def execute(self, system_prompt: list[str] = [], **kwargs):
        prompt = self.agent.read_prompt("fw.gsd_skills.reference.md")
        if prompt:
            system_prompt.append(prompt)
