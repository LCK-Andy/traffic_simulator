# 🚦 交通燈自訂化完整指南

歡迎！本指南將幫助您輕鬆自訂交通燈的位置。

---

## 📚 可用文檔

### 🚀 快速開始 (選一個最適合您的)

| 文件 | 描述 | 最佳用於 |
|------|------|---------|
| **README_CUSTOMIZATION.txt** | 快速參考和一行命令 | 🔥 首先閱讀 |
| **QUICK_REFERENCE.md** | 常用配置模板 | ⚡ 快速查找 |
| **examples_custom_config.py** | 12 個實際示例 | 📖 學習範例 |
| **TRAFFIC_LIGHT_CUSTOMIZATION.md** | 完整詳細指南 | 📘 深入學習 |
| **config_generator.py** | 互動式配置工具 | 🎮 互動配置 |

---

## 🎯 快速開始 (3 步)

### 步驟 1️⃣: 選擇您的場景

```python
# 只有水平燈
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    enable_vertical_road=False
)

# 只有垂直燈
config = SimulationConfig(
    traffic_light_x_list=[],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)

# 十字路口
config = SimulationConfig(
    traffic_light_x_list=[300, 900],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)
```

### 步驟 2️⃣: 複製到 main.py

```python
from config import SimulationConfig
from engine import TrafficSimulatorApp

# 複製上面選擇的配置代碼

app = TrafficSimulatorApp(config)
app.run()
```

### 步驟 3️⃣: 運行

```bash
python main.py
```

---

## 🔧 三種配置方式

### 方式 A: 直接修改 main.py

**難度**: ⭐☆☆  
**時間**: 1 分鐘

最簡單的方法 - 直接編輯 main.py 中的數值。

### 方式 B: 使用配置生成器 (互動式)

**難度**: ⭐☆☆  
**時間**: 2 分鐘

```bash
python config_generator.py
```

有五顏六色的菜單，逐步引導您。

### 方式 C: 執行 Python 代碼

**難度**: ⭐⭐☆  
**時間**: 3 分鐘

建立自訂 Python 腳本，更靈活的配置。

---

## 📍 常見場景

### 🛣️ 場景 1: 簡單直線道路

```python
config = SimulationConfig(
    traffic_light_x_list=[600],              # 中間一個燈
    enable_vertical_road=False
)
```

### 🔀 場景 2: 簡單十字路口

```python
config = SimulationConfig(
    traffic_light_x_list=[300, 900],         # 左右各一個
    traffic_light_y_list=[150, 450],         # 上下各一個
    enable_vertical_road=True
)
```

### 🌐 場景 3: 繁忙交叉口

```python
config = SimulationConfig(
    traffic_light_x_list=[250, 600, 950],    # 3 個水平
    traffic_light_y_list=[150, 300, 450],    # 3 個垂直
    enable_vertical_road=True
)
```

### 🛣️🛣️ 場景 4: 高速公路

```python
config = SimulationConfig(
    window_height=300,                        # 更窄
    traffic_light_x_list=[200, 500, 800, 1100],  # 多個順序燈
    enable_vertical_road=False
)
```

---

## 💡 關鍵概念

### X 軸 (水平)

- **範圍**: 0 到 1200 (窗口寬度)
- **用途**: 控制水平交通燈的位置
- **例**: `traffic_light_x_list=[300, 600, 900]`

### Y 軸 (垂直)

- **範圍**: 0 到 600 (窗口高度)
- **用途**: 控制垂直交通燈的位置
- **例**: `traffic_light_y_list=[150, 300, 450]`

### 實際燈位置

- **水平燈**: X 由您指定，Y 自動 = 270
- **垂直燈**: Y 由您指定，X 自動 = 270

---

## 📊 預設值

```
窗口: 1200×600

預設水平燈:
  - X = [300, 600, 900]  (四分之一、中間、四分之三)
  - Y = 270 (固定)

預設垂直燈:
  - Y = [150, 300, 450]  (四分之一、中間、四分之三)
  - X = 270 (固定)
```

---

## 🎨 位置計算方法

### 方法 1: 手動輸入

直接指定位置:

```python
traffic_light_x_list=[200, 400, 600, 800, 1000]
```

### 方法 2: 均勻分佈

讓它們自動均勻分佈:

```python
def calculate(count, max_val):
    spacing = max_val // (count + 1)
    return [spacing * i for i in range(1, count + 1)]

positions = calculate(4, 1200)  # [240, 480, 720, 960]
```

### 方法 3: 自訂邏輯

根據特定需求計算:

```python
# 左+中+右
traffic_light_x_list = [200, 600, 1000]
```

---

## ✅ 實用建議

### 建議 1: 避免重疊

```python
# ❌ 不好 - 重疊
positions = [300, 300, 600]

# ✅ 好 - 唯一
positions = [300, 500, 700]
```

### 建議 2: 保持合理間距

```python
# ❌ 太近
positions = [200, 210, 220]

# ✅ 合理
positions = [200, 500, 800]
```

### 建議 3: 保留邊距

```python
# ❌ 超出邊界
positions = [0, 600, 1200]

# ✅ 保留邊距
positions = [150, 600, 1050]
```

---

## 🚀 開始使用

### 快速命令

```bash
# 1. 使用互動式生成器
python config_generator.py

# 2. 查看範例
python -m examples_custom_config

# 3. 查看指南
cat TRAFFIC_LIGHT_CUSTOMIZATION.md

# 4. 查看快速參考
cat QUICK_REFERENCE.md
```

### 快速代碼

```python
from config import SimulationConfig
from engine import TrafficSimulatorApp

# 建立配置
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)

# 啟動
app = TrafficSimulatorApp(config)
app.run()
```

---

## 📖 深入學習

想深入了解? 查看這些文件:

1. **詳細指南**: `TRAFFIC_LIGHT_CUSTOMIZATION.md`
   - 完整的配置選項說明
   - 高級場景
   - 常見問題

2. **快速參考**: `QUICK_REFERENCE.md`
   - 速查表
   - 常用配置
   - 公式和計算

3. **實際範例**: `examples_custom_config.py`
   - 12 個真實示例
   - 複製即用的代碼
   - 自訂配置類

4. **互動工具**: `config_generator.py`
   - 逐步引導
   - 視覺化菜單
   - 即時驗證

---

## 🆘 常見問題

### Q: 交通燈位置在哪裡?

**A**:

- 水平燈: X 由您指定，Y 自動 = 270
- 垂直燈: Y 由您指定，X 自動 = 270

### Q: 怎樣添加更多燈?

**A**: 在列表中添加更多數字:

```python
traffic_light_x_list=[100, 300, 500, 700, 900, 1100]
```

### Q: 能改變窗口大小嗎?

**A**: 是的，修改這些值:

```python
config = SimulationConfig(
    window_width=1600,
    window_height=800
)
```

### Q: 燈不顯示?

**A**: 檢查:

1. X 座標在 0-1200 之間
2. Y 座標在 0-600 之間
3. `enable_vertical_road=True` (如果使用垂直燈)

---

## 📊 配置驗證

驗證您的配置是否正確:

```python
from config import SimulationConfig

config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 450]
)

# 打印信息
print(f"水平燈: {config.traffic_light_x_list}")
print(f"垂直燈: {config.traffic_light_y_list}")
print(f"總數: {len(config.traffic_light_x_list) + len(config.traffic_light_y_list)}")
```

---

## 🎓 總結

要自訂交通燈位置，您只需要:

1. ✏️ 修改 `traffic_light_x_list` 和 `traffic_light_y_list`
2. 🎯 選擇一個場景或創建自訂配置
3. 🚀 運行應用程序

就這麼簡單! 祝您使用愉快! 🎉

---

## 📞 需要幫助?

- 📖 閱讀詳細指南: `TRAFFIC_LIGHT_CUSTOMIZATION.md`
- ⚡ 查看快速參考: `QUICK_REFERENCE.md`
- 🎮 使用生成器: `python config_generator.py`
- 💻 查看範例: `examples_custom_config.py`

**祝配置順利!** 🚦✨
