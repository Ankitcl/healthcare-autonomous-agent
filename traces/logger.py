import datetime


def log_trace(state, event):

    traces = state.get("traces", [])

    traces.append(

        {
            "timestamp":
            str(datetime.datetime.utcnow()),

            "event":
            event
        }
    )

    state["traces"] = traces