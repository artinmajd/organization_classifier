from tasks.myTask import MyTask
from .url_prompt import url_prompt


def org_type_identification_by_url(agent, org_url, output_setter=None):
    return MyTask(
        description=url_prompt(org_url),
        agent=agent,
        setter_callback=output_setter,
        expected_output="YES or NO followed by certainty score and a concise explanation all separated with **Comma**."
    )
