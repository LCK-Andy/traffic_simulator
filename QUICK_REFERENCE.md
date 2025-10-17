# 交通燈位置自訂快速參考

## 快速開始

### 基本配置模板

```python
from config import SimulationConfig
from engine import TrafficSimulatorApp

# 建立配置
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],      # 水平交通燈 X 座標
    traffic_light_y_list=[150, 300, 450],      # 垂直交通燈 Y 座標
    enable_vertical_road=True                   # 啟用垂直道路
)

# 啟動應用
app = TrafficSimulatorApp(config)
app.run()
```

---

## 常用配置

### 1️⃣ 只有水平交通燈

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    enable_vertical_road=False
)
```

### 2️⃣ 只有垂直交通燈

```python
config = SimulationConfig(
    traffic_light_x_list=[],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)
```

### 3️⃣ 2x2 十字路口

```python
config = SimulationConfig(
    traffic_light_x_list=[400, 800],
    traffic_light_y_list=[200, 400],
    enable_vertical_road=True
)
```

### 4️⃣ 3x3 網格交叉口

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 300, 450],
    enable_vertical_road=True
)
```

### 5️⃣ 高速公路 (只有水平)

```python
config = SimulationConfig(
    window_width=1500,
    window_height=300,
    num_lanes=2,
    traffic_light_x_list=[250, 550, 850, 1150],
    enable_vertical_road=False
)
```

---

## 位置計算

### 均勻分佈公式

```python
# 對於 N 個燈均勻分佈在窗口中
num_lights = 4
spacing = window_width // (num_lights + 1)
positions = [spacing * i for i in range(1, num_lights + 1)]
# 結果: [240, 480, 720, 960] (假設窗口寬度 1200)
```

### 自訂函數

```python
def create_traffic_lights(num_lights, axis_size):
    """生成均勻分佈的交通燈位置。
    
    Args:
        num_lights: 交通燈數量
        axis_size: 軸的大小 (窗口寬度或高度)
    
    Returns:
        位置列表
    """
    spacing = axis_size // (num_lights + 1)
    return [spacing * i for i in range(1, num_lights + 1)]

# 使用
config = SimulationConfig(
    traffic_light_x_list=create_traffic_lights(4, 1200),
    traffic_light_y_list=create_traffic_lights(3, 600)
)
```

---

## 實際座標對應

```
窗口: 1200×600

水平交通燈:
├─ 位置 (300, 270) - 四分之一處
├─ 位置 (600, 270) - 中間
└─ 位置 (900, 270) - 四分之三處

垂直交通燈:
├─ 位置 (270, 150) - 上方
├─ 位置 (270, 300) - 中間
└─ 位置 (270, 450) - 下方

注: 水平燈的 Y=270 (road_width+20)
   垂直燈的 X=270 (vertical_road_width+20)
```

---

## 修改配置屬性

```python
config = SimulationConfig()

# 修改後初始化前更改
config.traffic_light_x_list = [200, 400, 600, 800, 1000]
config.traffic_light_y_list = [100, 300, 500]
config.enable_vertical_road = True

# 創建應用
app = TrafficSimulatorApp(config)
app.run()
```

---

## 窗口大小對應

### 小窗口 (800×400)

```python
traffic_light_x_list=[200, 400, 600]
traffic_light_y_list=[100, 300]
```

### 中等窗口 (1200×600) ⭐ 預設

```python
traffic_light_x_list=[300, 600, 900]
traffic_light_y_list=[150, 300, 450]
```

### 大窗口 (1600×800)

```python
traffic_light_x_list=[400, 800, 1200]
traffic_light_y_list=[200, 400, 600]
```

---

## 實用技巧

### 💡 避免重疊

```python
# ❌ 錯誤
positions = [300, 300, 600]  # 前兩個重疊!

# ✅ 正確
positions = [300, 500, 700]  # 每個位置唯一
```

### 💡 最小間距 (推薦 200+ 像素)

```python
# ❌ 太擁擠
positions = [100, 150, 200, 250]

# ✅ 合理間距
positions = [250, 500, 750, 1000]
```

### 💡 邊距設置 (建議保留 50+ 像素邊距)

```python
# 對於 1200 寬度的窗口
positions = [150, 450, 750, 1050]  # 邊距: 150 和 150
```

### 💡 對稱配置 (最美觀)

```python
# 3x3 對稱網格
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 300, 450]
)
```

---

## 進階配置

### 控制交通流量

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 450],
    spawn_rate=5,         # 更頻繁的生成
    spawn_chance=0.9,     # 更高的生成概率
    enable_vertical_road=True
)
```

### 調整交通燈時序

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    red_duration=150,     # 紅燈持續 150 幀
    yellow_duration=30,   # 黃燈持續 30 幀
    green_duration=100    # 綠燈持續 100 幀
)
```

---

## 驗證配置

運行此檢查來驗證配置:

```python
from config import SimulationConfig

config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 450]
)

# 驗證
print(f"✅ 水平燈: {config.traffic_light_x_list}")
print(f"✅ 垂直燈: {config.traffic_light_y_list}")
print(f"✅ 垂直道路啟用: {config.enable_vertical_road}")
print(f"✅ 總燈數: {len(config.traffic_light_x_list) + len(config.traffic_light_y_list)}")
```

---

## 保存和加載自訂配置

### 保存為 JSON

```python
import json

config_dict = {
    "traffic_light_x_list": [300, 600, 900],
    "traffic_light_y_list": [150, 450],
    "enable_vertical_road": True,
    "spawn_rate": 10,
    "spawn_chance": 0.7
}

with open("my_config.json", "w") as f:
    json.dump(config_dict, f, indent=2)
```

### 從 JSON 加載

```python
import json
from config import SimulationConfig

with open("my_config.json", "r") as f:
    config_dict = json.load(f)

config = SimulationConfig(**config_dict)
```

---

## 常見場景預設

| 場景 | X 位置 | Y 位置 | 啟用垂直 |
|------|--------|--------|---------|
| **簡單直線道路** | [600] | [] | No |
| **雙向單車道** | [600] | [300] | Yes |
| **標準十字路口** | [300, 900] | [150, 450] | Yes |
| **繁忙交叉口** | [250, 600, 950] | [150, 300, 450] | Yes |
| **高速公路** | [200, 400, 600, 800, 1000] | [] | No |

---

## 最常用的配置

```python
# 推薦: 預設配置 (3x3 網格)
config = SimulationConfig()

# 推薦: 簡單十字路口
config = SimulationConfig(
    traffic_light_x_list=[300, 900],
    traffic_light_y_list=[150, 450]
)

# 推薦: 繁忙交叉口
config = SimulationConfig(
    traffic_light_x_list=[250, 600, 950],
    traffic_light_y_list=[150, 300, 450]
)
```
