from importlib.metadata import entry_points


def load_entry_points_plugins(manager):
    """
    自动加载 pip 插件（entry_points机制）
    """

    eps = entry_points(group="excel_engine.plugins")

    for ep in eps:
        plugin_factory = ep.load()
        plugin = plugin_factory()

        manager.register(plugin)