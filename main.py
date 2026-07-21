import json
import time

from graph.workflow import agent


start = time.time()

result = agent.invoke(

    {

        "patient_id": "P1001",

        "symptoms": [

            "fever",

            "cough",

            "shortness of breath"
        ],

        "oxygen": 88,

        "temperature": 101,

        "memory": [],

        "traces": [],

        "metrics": {},

        "requires_human_review": False
    }
)

latency = (

    time.time()

    - start
)

result["metrics"] = {

    "latency_seconds":

        round(latency, 2),

    "memory_size":

        len(result["memory"]),

    "trace_count":

        len(result["traces"]),

    "human_review":

        result["requires_human_review"]
}

print("the output:",

    json.dumps(

        result,

        indent=2
    )
)