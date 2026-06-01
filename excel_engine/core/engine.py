import pandas as pd
from excel_engine.core.plugin_manager import PluginManager
from excel_engine.plugins.finance_plugin import FinancePlugin

class ExcelEngine:
    """
    核心执行引擎（封装版）
    """

    def __init__(self, plugins=None):
        self.manager = PluginManager()
        self.df = None

        # ⭐ 自动注册插件
        if plugins:
            for plugin in plugins:
                self.register(plugin)
                
        self.register(FinancePlugin)  # 默认注册金融插件
        

    # =========================
    # 封装 register
    # =========================
    def register(self, plugin_cls):
        """
        支持直接传 class，不用手动实例化
        """
        self.manager.register(plugin_cls())

    # =========================
    # 数据加载
    # =========================
    def load(self, path: str) -> pd.DataFrame:
        if path.endswith(".csv"):
            self.df = pd.read_csv(path)
        else:
            self.df = pd.read_excel(path)
        return self.df

    # =========================
    # 执行插件
    # =========================
    def run(self, plugin_name: str):
        self.df =  self.manager.run(plugin_name,  self.df)
        return self.df

    # =========================
    # 工具方法
    # =========================
    def list_plugins(self):
        return self.manager.list_plugins()
    
    
    