from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

@CrewBase
class SmartQuestionnaire():
    """SmartQuestionnaire crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

    @agent
    def context_extractor(self) -> Agent:
        return Agent(
            config=self.agents_config['context_extractor'],
            verbose=True,
        )

    @agent
    def question_drafter(self) -> Agent:
        return Agent(
            config=self.agents_config['question_drafter'], 
            verbose=True,
        )
    @agent
    def question_selector(self) -> Agent:
        return Agent(
            config=self.agents_config['question_selector'],
            reasoning=True,
            verbose=True
        )

    @task
    def extract_axes_task(self) -> Task:
        return Task(
            config=self.tasks_config['extract_axes_task'], 
            output_file='axes.json'  # This file will be used as input for the next task
        )

    @task
    def draft_questions_task(self) -> Task:
        return Task(
            config=self.tasks_config['draft_questions_task'],
            input_file='axes.json',  # This file is the output of the previous task
            output_file='drafted_questions.md'  # This file will be used as input for
        )
    @task
    def select_questions_task(self) -> Task:
        return Task(
            config=self.tasks_config['select_questions_task'],
            input_file='drafted_questions.json',  # This file is the output of the previous task
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the SmartQuestionnaire crew"""

        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
