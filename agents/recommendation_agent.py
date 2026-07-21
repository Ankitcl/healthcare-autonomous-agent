from traces.logger import log_trace

from memory.short_memory import add_memory


def recommendation_agent(state):

    recommendations = []

    risk = state["risk"]

    if risk == "CRITICAL":

        recommendations.extend(

            [
                "Doctor Consultation",

                "Chest Xray",

                "Continuous Monitoring"
            ]
        )

        state[

            "requires_human_review"

        ] = True

    elif risk == "HIGH":

        recommendations.extend(

            [
                "Blood Test",

                "Doctor Consultation"
            ]
        )

    else:

        recommendations.append(

            "General Consultation"
        )

    state["recommendations"] = recommendations

    add_memory(

        state,

        "Recommendations Generated"
    )

    log_trace(

        state,

        "Recommendation Completed"
    )

    return state