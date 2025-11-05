from pydantic import BaseModel, Field
from typing import List

    
class EmergencyAlertSchema(BaseModel):
    """Schema for emergency alerts."""
    alert_id: int = Field(..., description="Unique identifier for the alert")
    alert_type: str = Field(..., description="Type of emergency: fire, medical, or combined")
    priority: int = Field(..., description="Priority level of the alert (1-5)")
    location: str = Field(..., description="Location where the emergency occurred")
    severity: str = Field(..., description="Severity level of the emergency")

    @classmethod
    def get_schema(cls) -> str:
        schema = '\n'
        for field_name, field_instance in cls.__fields__.items():
            schema += f'{field_name}, described as: {field_instance.description}\n'
        return schema


class FireTaskSchema(BaseModel):
    """Schema for fire task details."""
    task_id: int = Field(..., description="Unique identifier for the fire suppression task")
    area: str = Field(..., description="Specific area or zone for fire suppression")
    status: str = Field(..., description="Current status: pending, in-progress, or completed")
    tools_required: List[str] = Field(..., description="List of tools needed for the task")
    assigned_units: List[str] = Field(..., description="List of firefighter units assigned")

    @classmethod
    def get_schema(cls) -> str:
        schema = '\n'
        for field_name, field_instance in cls.__fields__.items():
            schema += f'{field_name}, described as: {field_instance.description}\n'
        return schema


class MedicalTaskSchema(BaseModel):
    """Schema for medical task details."""
    patient_id: int = Field(..., description="Unique identifier for the patient")
    condition: str = Field(..., description="Severity of the patient's condition")
    stabilization_status: str = Field(..., description="Status of stabilization efforts")
    transport_required: bool = Field(..., description="Whether transport to a hospital is needed")
    destination_hospital: str = Field(..., description="Name of the assigned hospital")

    @classmethod
    def get_schema(cls) -> str:
        schema = '\n'
        for field_name, field_instance in cls.__fields__.items():
            schema += f'{field_name}, described as: {field_instance.description}\n'
        return schema
