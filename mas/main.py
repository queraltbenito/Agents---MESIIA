#!/usr/bin/env python
import sys
from random import choice
from pydantic import BaseModel
from crewai.flow.flow import Flow, router, listen, start
from mas.crew import MasCrew
from mas.schemas.schemas import EmergencyAlertSchema, FireTaskSchema, MedicalTaskSchema


class EmergencyState(BaseModel):
    """
    State to track the flow of tasks.
    """
    patient_condition: str = ""
    result: str = ""


class EmergencyFlow(Flow[EmergencyState]):
    """
    Flow to delegate tasks based on the condition of the patients.
    """

    @start()
    def initialize_task(self):
        """
        Initialize the flow by randomly selecting the condition of patients.
        """
        self.state.patient_condition = choice(["critical", "non_critical"])

    @router(initialize_task)
    def route_task(self):
        """
        Route the task to the appropriate flow based on the patient's condition.
        """
        print(f"[Router] Routing task: {self.state.patient_condition}")
        if self.state.patient_condition == "critical":
            return "critical_flow"
        elif self.state.patient_condition == "non_critical":
            return "non_critical_flow"
        else:
            raise ValueError("Unknown patient condition")

    @listen("critical_flow")
    def handle_critical_flow(self):
        """
        Handle the Critical Flow by delegating tasks to all relevant crews.
        """
        crew = MasCrew().crew()
        try:
            critical_result = crew.kickoff(inputs={"task": "Handle critical patients"})
            self.state.result = (
                f"Critical Flow Result: {getattr(critical_result, 'raw', 'No result')}\n"
            )
        except Exception as e:
            self.state.result = f"Error in Critical Flow: {e}"

    @listen("non_critical_flow")
    def handle_non_critical_flow(self):
        """
        Handle the Non-Critical Flow by delegating the task to appropriate agents.
        """
        crew = MasCrew().crew()
        try:
            result = crew.kickoff(inputs={"task": "Handle non-critical patients"})
            self.state.result = (
                f"Non-Critical Flow Result: {getattr(result, 'raw', 'No result')}\n"
            )
        except Exception as e:
            self.state.result = f"Error in Non-Critical Flow: {e}"

    @listen("critical_flow")
    def save_critical_result(self):
        """
        Save the result of the critical flow.
        """
        with open("emergency_result_critical.txt", "w") as f:
            f.write(self.state.result or "No result generated.")
        print("[Flow] Critical result saved to 'emergency_result_critical.txt'")

    @listen("non_critical_flow")
    def save_non_critical_result(self):
        """
        Save the result of the non-critical flow.
        """
        with open("emergency_result_non_critical.txt", "w") as f:
            f.write(self.state.result or "No result generated.")
        print("[Flow] Non-Critical result saved to 'emergency_result_non_critical.txt'")


def plot():
    """
    Plot the flow diagram.
    """
    emergency_flow = EmergencyFlow()
    emergency_flow.plot()


def run():
    """
    Run the crew and execute the flow.
    """
    plot()
    # Execute the flow
    emergency_flow = EmergencyFlow()
    emergency_flow.kickoff()

    # Execute the crew logic
    inputs = {
        'topic': 'Emergency Response Coordination',
        'EmergencyAlertSchema': EmergencyAlertSchema.get_schema(),
        'FireTaskSchema': FireTaskSchema.get_schema(),
        'MedicalTaskSchema': MedicalTaskSchema.get_schema()
    }
    # Uncomment to run the full crew logic
    # MasCrew().crew().kickoff(inputs=inputs)


if __name__ == "__main__":
    # Run both the flow and the crew logic
    run()
