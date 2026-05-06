def decide_node(state):
    result = state["result"]

    if result["confidence_score"] < 80 or result["missing_fields"]:
        state["route"] = "human_review"
    else:
        state["route"] = "csv_output"

    return state

def router(state):
    return state["route"]