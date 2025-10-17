# 交通燈位置自訂指南

## 概述

交通模擬系統支持在水平和垂直方向上自訂交通燈的位置。您可以輕鬆調整燈的數量、位置和方向。

## 配置方式

### 方式 1: 修改 `main.py` 中的配置

最直接的方法是在 `main.py` 中建立自訂的 `SimulationConfig` 物件：

```python
from engine import TrafficSimulatorApp
from config import SimulationConfig

# 建立自訂配置
config = SimulationConfig(
    window_width=1200,
    window_height=600,
    # 水平交通燈位置 (x 座標)
    traffic_light_x_list=[200, 400, 600, 800, 1000],
    # 垂直交通燈位置 (y 座標)
    traffic_light_y_list=[100, 250, 400, 550],
    enable_vertical_road=True
)

# 啟動應用程式
app = TrafficSimulatorApp(config)
app.run()
```

### 方式 2: 在執行時修改配置

```python
from config import SimulationConfig

# 建立預設配置
config = SimulationConfig()

# 自訂水平交通燈位置
config.traffic_light_x_list = [150, 450, 750, 1050]

# 自訂垂直交通燈位置
config.traffic_light_y_list = [120, 300, 480]

# 啟用/禁用垂直道路
config.enable_vertical_road = True
```

## 預設位置

### 預設水平交通燈位置

預設情況下，水平交通燈位置為：

- **1/4 窗口寬度**: 300 (1200 * 1/4)
- **1/2 窗口寬度**: 600 (1200 * 1/2)
- **3/4 窗口寬度**: 900 (1200 * 3/4)

### 預設垂直交通燈位置

預設情況下，垂直交通燈位置為：

- **1/4 窗口高度**: 150 (600 * 1/4)
- **1/2 窗口高度**: 300 (600 * 1/2)
- **3/4 窗口高度**: 450 (600 * 3/4)

## 使用場景示例

### 場景 1: 只有水平交通燈

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    enable_vertical_road=False  # 禁用垂直道路
)
```

### 場景 2: 只有垂直交通燈

```python
config = SimulationConfig(
    traffic_light_x_list=[],  # 空列表，不建立水平燈
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)
```

### 場景 3: 多個交叉路口

```python
config = SimulationConfig(
    # 建立 4x3 的交叉路口網格
    traffic_light_x_list=[250, 500, 750, 1000],
    traffic_light_y_list=[150, 300, 450],
    enable_vertical_road=True
)
```

### 場景 4: 不均勻分佈

```python
config = SimulationConfig(
    # 水平燈集中在左側和右側
    traffic_light_x_list=[200, 400, 1000],
    # 垂直燈集中在中間
    traffic_light_y_list=[300],
    enable_vertical_road=True
)
```

## 座標系統說明

### X 軸 (水平方向)

- **範圍**: 0 到 `window_width` (預設: 1200)
- **方向**: 左 → 右
- **用途**: 控制水平交通燈的位置

### Y 軸 (垂直方向)

- **範圍**: 0 到 `window_height` (預設: 600)
- **方向**: 上 → 下
- **用途**: 控制垂直交通燈的位置

## 交通燈實際位置

### 水平交通燈

- **X 座標**: 由 `traffic_light_x_list` 指定
- **Y 座標**: 自動設為 `road_width + 20` (預設: 270)
  - 這將燈放置在所有水平車道的下方

### 垂直交通燈

- **X 座標**: 自動設為 `vertical_road_width + 20` (預設: 270)
  - 這將燈放置在所有垂直車道的右方
- **Y 座標**: 由 `traffic_light_y_list` 指定

## 完整示例: 建立自訂配置檔案

建立一個新檔案 `custom_config.py`:

```python
"""Custom traffic simulator configuration."""

from config import SimulationConfig

class IntersectionConfig(SimulationConfig):
    """Configuration for an intersection with multiple traffic lights."""
    
    def __init__(self):
        super().__init__(
            window_width=1200,
            window_height=600,
            num_lanes=5,
            
            # 建立 3x2 的交叉路口
            # 水平方向: 4 個交通燈
            traffic_light_x_list=[250, 500, 750, 1000],
            
            # 垂直方向: 2 個交通燈
            traffic_light_y_list=[200, 400],
            
            enable_vertical_road=True,
            
            # 交通燈時序
            red_duration=150,
            yellow_duration=30,
            green_duration=100,
            
            # 車輛生成
            spawn_rate=8,
            spawn_chance=0.8
        )


class SimpleRoadConfig(SimulationConfig):
    """Configuration for a simple horizontal road."""
    
    def __init__(self):
        super().__init__(
            window_width=1200,
            window_height=300,  # 只需要 1-2 條車道
            num_lanes=2,
            
            # 只有水平交通燈
            traffic_light_x_list=[300, 700],
            traffic_light_y_list=[],
            
            enable_vertical_road=False
        )
```

在 `main.py` 中使用:

```python
from engine import TrafficSimulatorApp
from custom_config import IntersectionConfig

config = IntersectionConfig()
app = TrafficSimulatorApp(config)
app.run()
```

## 提示和最佳實踐

### 1. 避免重疊

確保交通燈不會重疊。如果 X 座標相同且 Y 座標相同，燈會顯示在同一位置。

```python
# ❌ 不好 - 重疊的位置
traffic_light_x_list=[300, 300, 600]  # 前兩個重疊

# ✅ 好 - 唯一的位置
traffic_light_x_list=[300, 500, 700]
```

### 2. 合理的間距

為了獲得最佳視覺效果，保持交通燈之間有足夠的間距。

```python
# 推薦: 燈之間至少間隔 200-300 像素
traffic_light_x_list=[200, 500, 800, 1100]
```

### 3. 考慮窗口大小

調整交通燈位置時，考慮窗口大小。

```python
# 對於 1200x600 窗口
traffic_light_x_list=[300, 600, 900]  # 均勻分佈

# 對於 800x400 窗口
traffic_light_x_list=[200, 400, 600]  # 調整以適應較小窗口
```

### 4. 創建對稱的交叉路口

為了創建對稱的交叉路口，使用相同數量的燈。

```python
# 對稱 3x3 交叉路口
traffic_light_x_list=[300, 600, 900]
traffic_light_y_list=[150, 300, 450]
```

### 5. 禁用不需要的方向

如果只需要一個方向的道路，禁用另一個方向。

```python
# 只有垂直道路
config = SimulationConfig(
    traffic_light_x_list=[],
    enable_vertical_road=True
)

# 只有水平道路
config = SimulationConfig(
    enable_vertical_road=False
)
```

## 配置驗證

運行以下命令驗證您的配置:

```python
from config import SimulationConfig

config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 450]
)

print(f"水平交通燈位置: {config.traffic_light_x_list}")
print(f"垂直交通燈位置: {config.traffic_light_y_list}")
print(f"總交通燈數: {len(config.traffic_light_x_list) + len(config.traffic_light_y_list)}")
```

## 常見問題

### Q: 如何新增更多交通燈?

**A**: 簡單地在列表中新增更多座標:

```python
traffic_light_x_list=[100, 300, 500, 700, 900, 1100]
```

### Q: 交通燈在哪裡繪製?

**A**:

- 水平燈在 Y = `road_width + 20` (通常是 270)
- 垂直燈在 X = `vertical_road_width + 20` (通常是 270)

### Q: 可以改變交通燈的大小嗎?

**A**: 交通燈大小在 `traffic_light.py` 中的 `draw()` 方法中定義。編輯該檔案以改變大小:

```python
def draw(self, screen: pygame.Surface) -> None:
    color = self._get_state_color()
    pygame.draw.circle(screen, color, (int(self._x), int(self._y)), 15)  # 半徑 = 15
```

### Q: 如何動態改變交通燈位置?

**A**: 在 `engine.py` 中修改 `initialize()` 方法或添加新方法來重新初始化燈。

## 更多資源

- [主要文檔](README.md)
- [配置檔案](config.py)
- [引擎檔案](engine.py)
