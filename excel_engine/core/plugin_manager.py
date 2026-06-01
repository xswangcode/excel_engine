from excel_engine.exceptions import PluginNotFoundError


class PluginManager:
    """
    插件注册与执行中心
    """

    def __init__(self):
        self.plugins = {}

    def register(self, plugin):
        """
        注册插件
        """
        self.plugins[plugin.name] = plugin

    def run(self, name, df):
        """
        执行插件
        """
        if name not in self.plugins:
            raise PluginNotFoundError(f"插件不存在: {name}")

        return self.plugins[name].process(df)

    def list_plugins(self):
        return list(self.plugins.keys())