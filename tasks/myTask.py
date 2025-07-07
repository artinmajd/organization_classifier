from typing import Optional, Any, List, Callable
from crewai import Task
from crewai.tasks.task_output import TaskOutput
from pydantic import BaseModel, Field, UUID4


class MyTask(Task):
    """Extended Task class with additional attributes and methods."""
    setter_callback: Optional[Any] = Field(
        default=None, description="Optional callback to execute with the task result after task execution."
    )
    callback: Optional[Any] = Field(
        default=None, description="Optional callback to execute after task execution."
    )
    update_other_tasks: Optional[Callable[[Any], None]] = Field(default=None, description="Optional callback to update "
                                                                                          "other tasks.")

    def execute(self, context: str = None) -> str:

        """Execute the task and potentially run some callbacks.

        Returns:
            Output of the task.
        """
        if self.agent:
            result = self.agent.execute_task(
                task=self.description, context=context, tools=self.tools
            )
            # Run callback if it's set

            if self.setter_callback:
                self.setter_callback(result)
            if self.callback:
                self.callback()
            if self.update_other_tasks:
                self.update_other_tasks()

            self.output = TaskOutput(description=self.description, result=result)
            return result
        else:
            raise Exception(
                f"The task '{self.description}' has no agent assigned, therefore it can't be executed directly and should be executed in a Crew using a specific process that support that, either consensual or hierarchical."
            )



