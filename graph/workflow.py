from langgraph.graph import StateGraph, END
from typing import TypedDict, Optional

from nodes.extract import extract_node
from nodes.validate import validate_node
from nodes.decide import decide_node, router
from nodes.output import csv_node, human_review_node

class ProductState(TypedDict):
    image_url: str
    text: str
    result: Optional[dict]
    route: Optional[str]

def build_graph():
    graph = StateGraph(ProductState)

    graph.add_node("extract", extract_node)
    graph.add_node("validate", validate_node)
    graph.add_node("decide", decide_node)
    graph.add_node("csv_output", csv_node)
    graph.add_node("human_review", human_review_node)

    graph.set_entry_point("extract")

    graph.add_edge("extract", "validate")
    graph.add_edge("validate", "decide")

    graph.add_conditional_edges("decide", router, {
        "csv_output": "csv_output",
        "human_review": "human_review"
    })

    graph.add_edge("csv_output", END)
    graph.add_edge("human_review", END)

    return graph.compile()