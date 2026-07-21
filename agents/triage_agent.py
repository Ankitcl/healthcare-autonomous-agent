from memory.short_memory import add_memory
from traces.logger import log_trace


def triage_agent(state):

    oxygen = state["oxygen"]

    if oxygen < 90:

        priority = "HIGH"

    else:

        priority = "NORMAL"

    state["priority"] = priority

    add_memory(

        state,

        f"Triage={priority}"
    )

    log_trace(

        state,

        "Triage Completed"
    )

    return state