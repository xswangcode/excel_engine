from excel_engine.core.engine import ExcelEngine
from excel_engine.utils.loader import load_entry_points_plugins


def test_entry_points_loading():
    engine = ExcelEngine()

    load_entry_points_plugins(engine.manager)

    plugins = engine.list_plugins()

    assert isinstance(plugins, list)