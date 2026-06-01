import pandas as pd


def read_file(path: str) -> pd.DataFrame:
    """
    统一读取入口
    """
    if path.endswith(".csv"):
        return pd.read_csv(path)
    return pd.read_excel(path)