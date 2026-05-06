from utils.csv_writer import write_csv

def csv_node(state):
    write_csv(state["result"])
    return state

def human_review_node(state):
    print("Needs review:", state["result"])
    return state