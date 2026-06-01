import pandas as pd
from excel_engine.core.engine import ExcelEngine
from excel_engine.plugins.finance_plugin import FinancePlugin


def test_engine_run_plugin():
    engine = ExcelEngine()

    engine.manager.register(FinancePlugin())

    df = pd.DataFrame({
        "开盘": [10, 20],
        "收盘": [12, 18],
        "最高": [13, 22],
        "最低": [9, 17]
    })

    result = engine.run("finance", df)

    assert "冲高回落" in result.columns