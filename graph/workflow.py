from langgraph.graph import (

    StateGraph,

    END
)

from models.state import PatientState

from agents.triage_agent import (
    triage_agent
)

from agents.risk_agent import (
    risk_agent
)

from agents.recommendation_agent import (
    recommendation_agent
)

from agents.verification_agent import (
    verification_agent
)


builder = StateGraph(

    PatientState
)

builder.add_node(

    "triage",

    triage_agent
)

builder.add_node(

    "risk",

    risk_agent
)

builder.add_node(

    "recommendation",

    recommendation_agent
)

builder.add_node(

    "verification",

    verification_agent
)

builder.set_entry_point(

    "triage"
)

builder.add_edge(

    "triage",

    "risk"
)

builder.add_edge(

    "risk",

    "recommendation"
)

builder.add_edge(

    "recommendation",

    "verification"
)

builder.add_edge(

    "verification",

    END
)

agent = builder.compile()