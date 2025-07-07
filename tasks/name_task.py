from tasks.myTask import MyTask
from .name_prompt import name_prompt


def org_type_identification_by_name(agent, org_name,country, output_setter=None):
    return MyTask(
        description=name_prompt(org_name,country),
        agent=agent,
        setter_callback=output_setter,
        expected_output="YES or NO followed by certainty score and a concise explanation all separated with **Comma**."
    )
