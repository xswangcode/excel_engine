import pandas as pd
from excel_engine.constants import PLUGIN_FINANCE
from excel_engine.core.engine import ExcelEngine


def test_engine_run_plugin():
    engine = ExcelEngine()

    df = pd.DataFrame({
        "开盘": [10, 20],
        "收盘": [12, 18],
        "最高": [13, 22],
        "最低": [9, 17]
    })

    engine.df = df
    result = engine.run(PLUGIN_FINANCE)

    assert "冲高回落" in result.columns