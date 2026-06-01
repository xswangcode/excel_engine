from excel_engine.core.engine import ExcelEngine


def test_entry_points_loading():
    engine = ExcelEngine()

    engine.load_entry_points_plugins()

    plugins = engine.manager.list_plugins()

    # 只要系统没有报错即可
    assert isinstance(plugins, list)