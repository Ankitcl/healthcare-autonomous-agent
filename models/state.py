from typing import TypedDict, List, Dict


class PatientState(TypedDict):

    patient_id: str
    symptoms: List[str]
    oxygen: int
    temperature: float

    priority: str
    risk: str
    confidence: float

    recommendations: List[str]

    requires_human_review: bool

    memory: List[str]

    traces: List[Dict]

    metrics: Dict

    verified: bool