import pandas as pd

def write_csv(data, path="data/output.csv"):
    df = pd.DataFrame([data])
    df.to_csv(path, index=False)