import pandas as pd
import os


def to_excel(df: pd.DataFrame, path: str):
    """
    输出 Excel
    """

    if df is None or df.empty:
        raise ValueError("数据为空")

    os.makedirs(os.path.dirname(path), exist_ok=True)

    df.to_excel(path, index=False)