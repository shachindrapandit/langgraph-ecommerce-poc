import json
from services.llm_service import extract_product_info

def extract_node(state):
    raw = extract_product_info(state["image_url"], state["text"])

    print("RAW LLM OUTPUT:", raw)  # DEBUG

    try:
        # Try to extract JSON safely
        start = raw.find("{")
        end = raw.rfind("}") + 1
        json_str = raw[start:end]

        parsed = json.loads(json_str)
    except Exception as e:
        print("Parsing Error:", e)

        parsed = {
            "color": None,
            "size": None,
            "attributes": [],
            "gst": None,
            "confidence_score": 50,
            "missing_fields": ["parsing_error"]
        }

    state["result"] = parsed
    return state