from traces.logger import log_trace


def verification_agent(state):

    verified = True

    recommendations = state.get(

        "recommendations",

        []
    )

    risk = state["risk"]

    if (

        risk == "CRITICAL"

        and

        "Doctor Consultation"

        not in recommendations
    ):

        verified = False

    state["verified"] = verified

    log_trace(

        state,

        "Verification Completed"
    )

    return state