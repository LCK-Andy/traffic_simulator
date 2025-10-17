# 模塊化架構指南

## 概述

流量模擬器已成功從單一 `main.py` 文件重構為模塊化設計，遵循 Python 最佳實踐。

## 項目結構

```
traffic_simulator/
├── main.py                 # 簡潔的入口點 (23 行)
├── config.py              # 配置類和常數
├── interfaces.py          # 抽象接口定義
├── traffic_light.py       # 交通燈實現
├── behaviors.py           # 駕駛行為策略
├── vehicle.py             # 汽車實現
├── rendering.py           # 渲染系統
├── managers.py            # 工廠和管理類
├── engine.py              # 模擬引擎和應用
├── __init__.py            # 包初始化
└── 文檔文件/
    ├── README.md
    ├── SOLID_REFACTORING.md
    ├── REFACTORING_SUMMARY.md
    └── ...

└── 備份文件/
    ├── main_old.py        # 原始單體架構
    └── main.py.bak        # 初始備份
```

## 模塊依賴圖

```
main.py
  └── engine.py
       ├── config.py
       ├── traffic_light.py
       │   ├── interfaces.py
       │   └── config.py
       ├── behaviors.py
       │   └── interfaces.py
       ├── managers.py
       │   └── vehicle.py
       ├── rendering.py
       │   ├── interfaces.py
       │   └── config.py
       └── interfaces.py

vehicle.py
  ├── config.py
  ├── interfaces.py
  └── behaviors.py

behaviors.py
  └── interfaces.py

traffic_light.py
  ├── interfaces.py
  └── config.py

rendering.py
  ├── config.py
  └── interfaces.py

managers.py
  └── vehicle.py (動態導入)
```

## 各模塊詳細說明

### 1. `config.py` - 配置層

**職責**：定義配置類和常數
**主要類**：

- `SimulationConfig`: 使用 `@dataclass` 的配置容器（14 個參數）
- `ColorScheme`: 顏色常數集合

**特點**：

- 無依賴，基礎模塊
- 使用 `Optional[float]` 處理 None 默認值
- 包含 `road_width` 屬性計算

### 2. `interfaces.py` - 接口層

**職責**：定義所有抽象接口
**主要類**：

- `IUpdatable`: 可更新對象
- `IDrawable`: 可繪製對象
- `IVehicle`: 車輛接口（繼承自 IUpdatable 和 IDrawable）
- `ITrafficLight`: 交通燈接口

**特點**：

- 使用 `TYPE_CHECKING` 條件導入避免運行時循環依賴
- 所有方法使用前向引用 `"ClassName"`
- 包含多個 `@property` 和 `@abstractmethod`

### 3. `traffic_light.py` - 交通燈模塊

**職責**：交通燈狀態管理和渲染
**主要類**：

- `TrafficLightState`: Enum（RED, YELLOW, GREEN）
- `TrafficLightStateMachine`: 狀態轉換機制
- `TrafficLight`: 實現 ITrafficLight 接口

**特點**：

- 實現狀態機模式
- 自動狀態轉換
- 綠燈時間可調整（30-300 幀）
- 包含輔助方法 `is_red()`, `is_green()`, `is_yellow()`

### 4. `behaviors.py` - 行為模塊

**職責**：定義駕駛行為策略
**主要類**：

- `DrivingBehavior`: 抽象基類
- `TrafficLightAwareBehavior`: 應對交通燈的行為
- `CollisionAvoidanceBehavior`: 碰撞避免行為
- `DrivingContext`: 行為計算的上下文數據

**特點**：

- 實現策略模式
- 支持行為組合
- 使用 `DrivingContext` 進行依賴注入
- `@dataclass` 用於 DrivingContext

### 5. `vehicle.py` - 汽車模塊

**職責**：汽車實現和物理模擬
**主要類**：

- `Car`: 實現 IVehicle 接口

**特點**：

- 組合多個行為（Strategy Pattern）
- 加速度和速度管理
- 物理更新和碰撞檢測
- 支持變道操作

### 6. `rendering.py` - 渲染模塊

**職責**：所有渲染相關功能
**主要類**：

- `RoadRenderer`: 道路和車道渲染
- `TrafficLightZoneRenderer`: 交通燈檢測區域
- `SceneRenderer`: 協調所有渲染（組合模式）
- `StatisticsCollector`: 統計數據收集
- `UIRenderer`: UI 元素渲染

**特點**：

- 分離關注點
- 組合 Composite Pattern
- 統計信息集中管理

### 7. `managers.py` - 管理模塊

**職責**：工廠、生成和輸入管理
**主要類**：

- `CarFactory`: 創建汽車實例（工廠模式）
- `CarSpawner`: 管理汽車生成邏輯
- `InputHandler`: 處理用戶輸入

**特點**：

- 工廠模式用於汽車創建
- 生成邏輯解耦
- 集中的輸入處理
- 動態導入 `Car` 避免循環依賴

### 8. `engine.py` - 核心引擎模塊

**職責**：模擬邏輯和應用協調
**主要類**：

- `SimulationEngine`: 核心模擬邏輯
- `TrafficSimulatorApp`: 主應用協調器

**特點**：

- 集中模擬狀態管理
- 應用生命週期管理
- 輸入、更新、渲染循環
- 暫停/恢復功能

### 9. `__init__.py` - 包初始化

**職責**：包級別的導入和導出
**功能**：

- 定義 `__all__` 導出公共 API
- 簡化從包的導入

### 10. `main.py` - 入口點

**職責**：應用啟動
**代碼行數**：23 行（對比原始 694 行）

```python
"""Main entry point for the Traffic Simulator."""
import pygame
from config import SimulationConfig
from engine import TrafficSimulatorApp

pygame.init()

def main():
    """Main entry point."""
    config = SimulationConfig()
    app = TrafficSimulatorApp(config)
    app.run()

if __name__ == "__main__":
    main()
```

## 設計模式應用

| 模式 | 應用位置 | 目的 |
|------|--------|------|
| **Strategy** | `behaviors.py` | 動態駕駛行為 |
| **Factory** | `managers.py` | 汽車創建 |
| **State Machine** | `traffic_light.py` | 交通燈狀態 |
| **Composite** | `rendering.py` | 場景渲染 |
| **Dependency Injection** | `behaviors.py` | 行為計算上下文 |

## SOLID 原則應用

### Single Responsibility

- 每個模塊只有一個職責
- 類名清晰表達職責（e.g., `TrafficLightZoneRenderer`）

### Open/Closed

- 易於擴展新行為（創建 `DrivingBehavior` 子類）
- 新渲染器可通過繼承 `IDrawable` 添加

### Liskov Substitution

- `IVehicle` 子類可互換
- `DrivingBehavior` 子類可互換使用

### Interface Segregation

- 細粒度接口（`IUpdatable`, `IDrawable`）
- 客戶端只依賴需要的方法

### Dependency Inversion

- 依賴抽象接口而非具體類
- `DrivingContext` 注入依賴

## 導入和使用示例

### 基本使用

```python
from main import main
main()  # 運行應用
```

### 自定義配置

```python
from config import SimulationConfig
from engine import TrafficSimulatorApp

config = SimulationConfig(
    num_lanes=4,
    spawn_rate=3,
    green_duration=150
)
app = TrafficSimulatorApp(config)
app.run()
```

### 創建自定義行為

```python
from behaviors import DrivingBehavior

class CustomBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context):
        # 自定義邏輯
        return context.config.max_speed * 0.8
```

### 添加新渲染器

```python
from interfaces import IDrawable

class CustomRenderer(IDrawable):
    def draw(self, surface):
        # 自定義渲染邏輯
        pass
```

## 優勢

1. **可維護性**：代碼分散在邏輯模塊中
2. **可測試性**：每個模塊可單獨測試
3. **可擴展性**：新功能易於添加
4. **可讀性**：模塊化代碼更易理解
5. **重用性**：模塊可在其他項目中重用
6. **協作**：多人可在不同模塊上工作

## 依賴安裝

確保已安裝 Pygame：

```bash
pip install pygame
```

## 運行應用

```bash
python3 main.py
```

## 版本歷史

- **v1.0** (原始): 單一 main.py (694 行)
- **v2.0** (SOLID 重構): 單一 main.py (694 行，已重構)
- **v3.0** (模塊化): 10 個獨立模塊 + 清潔入口點

## 未來改進

1. 添加配置文件支持（JSON/YAML）
2. 實現日誌記錄系統
3. 添加性能分析工具
4. 創建單元測試套件
5. 實現保存/加載功能
6. 添加高級算法（路逕規劃、自適應控制）
