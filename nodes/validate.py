from utils.scoring import calculate_score

def validate_node(state):
    result = state["result"]

    score, missing = calculate_score(result)

    llm_score = result.get("confidence_score", 50)
    final_score = min(score, llm_score)

    result["confidence_score"] = final_score
    result["missing_fields"] = missing

    state["result"] = result
    return state