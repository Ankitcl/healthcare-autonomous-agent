import json

from llm.llm_service import llm

from llm.guardrails import validate_risk

from config import (

    MAX_RETRIES,

    CONFIDENCE_THRESHOLD
)

from traces.logger import log_trace
from memory.short_memory import add_memory


def risk_agent(state):

    prompt = f"""
    Symptoms:

    {state['symptoms']}

    Oxygen:

    {state['oxygen']}

    Return JSON:

    {{
      "risk":"LOW|MEDIUM|HIGH|CRITICAL",
      "confidence":0.0
    }}
    """

    for retry in range(MAX_RETRIES):

        try:

            response = llm.invoke(prompt)

            result = json.loads(

                response.content
            )

            risk = validate_risk(

                result["risk"]
            )

            confidence = float(

                result["confidence"]
            )

            state["risk"] = risk

            state["confidence"] = confidence

            break

        except Exception:

            if retry == MAX_RETRIES - 1:

                state["risk"] = "MEDIUM"

                state["confidence"] = 0.5

    if (

        state["confidence"]

        < CONFIDENCE_THRESHOLD
    ):

        state[

            "requires_human_review"

        ] = True

    add_memory(

        state,

        f"Risk={state['risk']}"
    )

    log_trace(

        state,

        "Risk Analysis Completed"
    )

    return state