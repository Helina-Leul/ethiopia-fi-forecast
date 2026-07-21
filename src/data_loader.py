import pandas as pd

def load_unified_data(path):
    return pd.read_csv(path)

def load_reference_codes(path):
    return pd.read_csv(path)
