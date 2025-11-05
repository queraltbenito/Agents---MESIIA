# Emergency Response Coordination Project 🏥🔥🧑🏼‍🚒

## Overview

The MAS (Multi-Agent System) Emergency Response System is a simulation-based project designed to manage and coordinate emergency scenarios involving fires, medical crises, or both. It employs a structured, agent-based architecture to ensure efficient resource allocation, dynamic task management, and seamless collaboration between specialized crews, including fire and medical units.

This project is particularly tailored for scenarios with varying levels of severity, differentiating between critical and non-critical incidents while maintaining readiness for evolving emergencies.

---

## **Features**

1. **Dynamic Task Routing:**  
   The system uses dynamic flows and routing mechanisms to differentiate between critical and non-critical incidents, ensuring optimal allocation of resources and tasks.

2. **Agent-Based Collaboration:**  
   Specialized agents represent different roles, such as:
   - Dispatch Agent
   - Fire Crew Leader
   - Fire Suppression Agent
   - Search and Rescue Agent
   - Medical Agents (Triage, Paramedic Unit, Medical Coordinator)

3. **Critical and Non-Critical Flow Management:**  
   - Critical Flow: Prioritizes life-threatening situations, ensuring rapid deployment and life-saving interventions.
   - Non-Critical Flow: Manages non-urgent cases systematically while conserving resources for potential high-priority emergencies.

4. **Resource Allocation:**  
   Tracks the availability of personnel, equipment, and vehicles, dynamically reallocating them based on real-time needs.

5. **Comprehensive Reporting:**  
   Outputs detailed reports for all operations, including:
   - Dispatch Reports
   - Fire Assessment and Suppression Reports
   - Medical Stabilization Reports
   - Resource Allocation Reports

---

## **Technologies Used**

- **Python:** Core programming language.
- **Pydantic:** For schema validation and data modeling.
- **CrewAI Framework:** Manages agents, tasks, and workflows.

---


## Running the Project

To kickstart the crew of AI agents and begin task execution, run this from the root folder of ytheour project:

```bash
$ crewai run
```

This command initializes the MAS Crew, assembling the agents and assigning them tasks as defined in your configuration.

Randomly, the project will either follow the Critical flow or the Non-critical flow, and it will execute accordingly.

## **Project Dependencies**

This project requires the following Python version and dependencies to be installed:

### **Python Version**
- Requires Python `=3.10` 

### **Dependencies**
Below are the required Python packages and their versions:
- `crewai[tools]>=0.80.0,<1.0.0`  
  A framework for managing multi-agent systems with built-in tools.
- `onnxruntime==1.15.0`  
  Runtime for running ONNX (Open Neural Network Exchange) models.
- `socksio>=1.0.0`  
  Library for SOCKS protocol handling.
- `pyarrow==17.0.0`  
  Apache Arrow Python bindings for working with Arrow data.



## Author

Queralt Benito Martín
