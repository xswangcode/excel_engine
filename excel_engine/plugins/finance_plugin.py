from excel_engine.core.base import BasePlugin
import pandas as pd


class FinancePlugin(BasePlugin):
    """
    示例：金融插件（冲高回落）
    """

    name = "finance"

    def process(self, df: pd.DataFrame) -> pd.DataFrame:

        df = df.copy()

        high = df["最高"]
        low = df["最低"]
        open_ = df["开盘"]
        close = df["收盘"]

        rng = (high - low).replace(0, 1e-9)

        upper = high - pd.concat([open_, close], axis=1).max(axis=1)

        df["冲高回落"] = (upper / rng > 0.4) & ((close - low) / rng < 0.4)

        return df
    
print("FinancePlugin 加载成功")