from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from typing import List

# Define the MaternalAndChildHealthAdvisor crew
@CrewBase
class MaternalAndChildHealthAdvisor():
    """MaternalAndChildHealthAdvisor crew"""

    agents: List[BaseAgent]
    tasks: List[Task]

# Load agents and tasks configurations from YAML files
    @agent
    def maternal_health_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['maternal_health_advisor'], # type: ignore[index]
            verbose=True
        )

    @agent
    def child_health_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config['child_health_advisor'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def healthcare_navigation_helper(self) -> Agent:
        return Agent(
            config=self.agents_config['healthcare_navigation_helper'], # type: ignore[index]
            verbose=True
        )
    
    @agent
    def maternal_child_report_aggregator(self) -> Agent:
        return Agent(
            config=self.agents_config['maternal_child_report_aggregator'], # type: ignore[index]
            verbose=True
        )


    @task
    def maternal_health_task(self) -> Task:
        return Task(
            config=self.tasks_config['maternal_health_task'], # type: ignore[index]
        )
    
    @task
    def child_health_task(self) -> Task:
        return Task(
            config=self.tasks_config['child_health_task'], # type: ignore[index]
        )
    
    @task
    def healthcare_navigation_task(self) -> Task:
        return Task(
            config=self.tasks_config['healthcare_navigation_task'], # type: ignore[index]
        )

    @task
    def compile_family_health_plan(self) -> Task:
        return Task(
            config=self.tasks_config['compile_family_health_plan'], # type: ignore[index]
            output_file='report.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MaternalAndChildHealthAdvisor crew"""
 
        return Crew(
            agents=self.agents, # Automatically created by the @agent decorator
            tasks=self.tasks, # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,
            
        )
