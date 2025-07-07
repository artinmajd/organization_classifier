# name_based/crew_runner.py

from crewai import Crew
from agents.name_agent import get_name_based_agent
from tasks.base import ProjectTasks


class ScenarioCrew:
    """
    CrewAI-based classification pipeline for name-only organization classification.
    """

    def __init__(self, org_name, country):
        self.org_name = org_name
        self.country = country
        self.agent = get_name_based_agent()
        self.task = ProjectTasks().org_type_identification_by_name(
            agent=self.agent,
            org_name=self.org_name,
            country = self.country
        )

    def run(self):
        crew = Crew(
            agents=[self.agent],
            tasks=[self.task],
            verbose=False
        )
        crew.kickoff()
        return self.task.output.result
