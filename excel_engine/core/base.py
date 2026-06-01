from abc import ABC, abstractmethod
import pandas as pd


class BasePlugin(ABC):
    """
    所有插件必须继承的基类
    """

    name = "base"

    @abstractmethod
    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        pass