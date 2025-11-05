from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from pydantic import BaseModel, Field, ConfigDict, SkipValidation
from crewai.tools import BaseTool  
from pathlib import Path
from typing import ClassVar

@CrewBase  

class MasCrew:
    base_directory: ClassVar[Path] = Path('/Users/queraltbenito/Desktop/mas/src/mas')

    @agent
    def dispatch_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['dispatch_agent'],
            verbose=True,
            llm='ollama/llama3.1',
        )

    @task
    def dispatch_emergency_task(self) -> Task:
        return Task(
            config=self.tasks_config['dispatch_emergency_task']
        )

    @agent
    def fire_crew_leader(self) -> Agent:
        return Agent(
            config=self.agents_config['fire_crew_leader'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def fire_assessment_task(self) -> Task:
        return Task(
            config=self.tasks_config['fire_assessment_task'],
        )

    @agent
    def fire_suppression_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['fire_suppression_agent'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def fire_suppression_task(self) -> Task:
        return Task(
            config=self.tasks_config['fire_suppression_task'],
        )

    @agent
    def search_and_rescue_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['search_and_rescue_agent'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def rescue_task(self) -> Task:
        return Task(
            config=self.tasks_config['rescue_task'],
        )

    @agent
    def triage_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['triage_agent'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def triage_task(self) -> Task:
        return Task(
            config=self.tasks_config['triage_task'],
        )

    @agent
    def paramedic_unit_agent(self) -> Agent:
        return Agent(
            config=self.agents_config['paramedic_unit_agent'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def medical_stabilization_task(self) -> Task:
        return Task(
            config=self.tasks_config['medical_stabilization_task'],
        )

    @agent
    def medical_coordinator(self) -> Agent:
        return Agent(
            config=self.agents_config['medical_coordinator'],
            verbose=True,
            llm='ollama/llama3.1'
        )

    @task
    def medical_coordination_task(self) -> Task:
        return Task(
            config=self.tasks_config['medical_coordination_task'],
        )

    original_tasks = {
        "dispatch_emergency_task": dispatch_emergency_task,
        "fire_assessment_task": fire_assessment_task,
        "fire_suppression_task": fire_suppression_task,
        "rescue_task": rescue_task,
        "triage_task": triage_task,
        "medical_stabilization_task": medical_stabilization_task,
        "medical_coordination_task": medical_coordination_task,
    }

    @crew
    def crew(self) -> Crew:
        return Crew(
			agents=[agent for agent in self.agents if agent != self.dispatch_agent()],
			tasks=self.tasks,  
			process=Process.sequential,
			manager_agent=self.dispatch_agent(), 
			verbose=True,
			embedder={
				"provider": "ollama",
				"config": {
					"model": "mxbai-embed-large"
				}
			}
		)