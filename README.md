# Excel Engine

轻量级、插件化的 Excel/CSV 数据处理引擎。

## 功能特性

- 📊 支持 Excel (.xlsx) 和 CSV 文件读取
- 🔌 插件化架构，易于扩展
- 📈 内置金融数据分析插件（冲高回落信号识别）
- 🧩 支持通过 pip entry_points 机制加载第三方插件

## 安装

```bash
pip install -e .
```

## 快速开始

```python
from excel_engine import ExcelEngine, PLUGIN_FINANCE

# 创建引擎实例
engine = ExcelEngine()

# 加载数据文件
engine.load("data.csv")  # 或 "data.xlsx"

# 查看可用插件
print(engine.list_plugins())  # ['finance']

# 执行插件处理数据
result = engine.run(PLUGIN_FINANCE)

# 保存结果
from excel_engine.io.writer import to_excel
to_excel(result, "output/result.xlsx")
```

## 内置插件

### FinancePlugin（金融插件）

分析股票 K 线数据，识别「冲高回落」形态。

**输入列要求**：开盘、收盘、最高、最低

**输出**：新增 `冲高回落` 列（布尔值）

**判断逻辑**：

- 上影线占振幅比例 > 40%
- 收盘价位于振幅底部 40% 区域

```python
import pandas as pd
from excel_engine import ExcelEngine, PLUGIN_FINANCE

# 准备 K 线数据
df = pd.DataFrame({
    "开盘": [10, 20],
    "收盘": [12, 18],
    "最高": [13, 22],
    "最低": [9, 17]
})

engine = ExcelEngine()
engine.df = df
result = engine.run(PLUGIN_FINANCE)
print(result["冲高回落"])
```

## 自定义插件

继承 `BasePlugin` 即可创建自定义插件：

```python
import pandas as pd
from excel_engine.core.base import BasePlugin


class MyPlugin(BasePlugin):
    name = "my_plugin"

    def process(self, df: pd.DataFrame) -> pd.DataFrame:
        df = df.copy()
        # 你的数据处理逻辑
        return df
```

注册并使用：

```python
from excel_engine import ExcelEngine

engine = ExcelEngine(plugins=[MyPlugin])
engine.load("data.csv")
result = engine.run("my_plugin")
```

## 项目结构

```text
excel_engine/
├── __init__.py              # 公共 API
├── exceptions.py            # 自定义异常
├── core/
│   ├── base.py              # BasePlugin 抽象基类
│   ├── engine.py            # ExcelEngine 核心引擎
│   └── plugin_manager.py    # 插件管理器
├── io/
│   ├── reader.py            # 文件读取
│   └── writer.py            # 文件写入
├── plugins/
│   └── finance_plugin.py    # 内置金融插件
└── utils/
    ├── loader.py            # entry_points 插件加载器
    └── logger.py            # 日志工具
```

## 开发

运行测试：

```bash
python -m pytest tests/ -v
```

## 依赖

- pandas
- openpyxl
