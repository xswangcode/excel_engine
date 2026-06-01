import pandas as pd
from excel_engine.plugins.finance_plugin import FinancePlugin


def test_finance_plugin():
    plugin = FinancePlugin()

    df = pd.DataFrame({
        "开盘": [10],
        "收盘": [12],
        "最高": [15],
        "最低": [9]
    })

    result = plugin.process(df)

    assert isinstance(result, pd.DataFrame)
    assert "冲高回落" in result.columns