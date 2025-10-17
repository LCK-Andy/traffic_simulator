# 快速參考指南

## 📁 文件結構

```
traffic_simulator/
├── main.py                      # ⭐ 重構後的程式碼（主要工作）
├── main.py.bak                  # 原始代碼備份
├── SOLID_REFACTORING.md         # 📖 詳細的 SOLID 原則應用
├── REFACTORING_SUMMARY.md       # 📖 重構總結
└── REFACTORING_GUIDE.md         # 📖 重構概述
```

---

## 🎯 SOLID 原則對應

| 原則 | 中文名稱 | 應用 | 主要改進 |
|------|---------|------|---------|
| **S** | 單一責任 | 每個類只做一件事 | 代碼清晰易維護 |
| **O** | 開放封閉 | 對擴展開放，對修改封閉 | 策略模式 + 行為插件 |
| **L** | 里氏替換 | 子類可替換父類 | 統一接口設計 |
| **I** | 介面隔離 | 細化接口，最小化依賴 | 減少耦合度 |
| **D** | 依賴反轉 | 依賴抽象不依賴具體 | 易於測試和擴展 |

---

## 🏗️ 核心類速查

### 配置層

| 類 | 職責 | 用法 |
|----|------|------|
| `SimulationConfig` | 集中配置管理 | `config = SimulationConfig(num_lanes=4)` |
| `ColorScheme` | 顏色常數 | `ColorScheme.RED` |

### 核心邏輯層

| 類 | 職責 | 用法 |
|----|------|------|
| `SimulationEngine` | 核心模擬邏輯 | `engine.update(spawner)` |
| `TrafficLightStateMachine` | 交通燈狀態管理 | 自動處理狀態轉換 |
| `CarFactory` | 創建汽車 | `factory.create_car()` |
| `CarSpawner` | 管理生成 | `spawner.update(vehicles)` |

### 行為層（策略模式）

| 類 | 職責 | 特點 |
|----|------|------|
| `DrivingBehavior` | 駕駛行為基類 | 抽象基類 |
| `TrafficLightAwareBehavior` | 交通燈感知 | 自動調整速度 |
| `CollisionAvoidanceBehavior` | 碰撞迴避 | 保持安全距離 |

### 渲染層

| 類 | 職責 | 用法 |
|----|------|------|
| `SceneRenderer` | 渲染協調 | `renderer.render(light, vehicles)` |
| `RoadRenderer` | 繪製道路 | 自動調用 |
| `TrafficLightZoneRenderer` | 繪製區域 | 自動調用 |
| `UIRenderer` | 繪製 UI | `ui.render_stats(screen, stats)` |

### 输入和统计

| 類 | 職責 | 用法 |
|----|------|------|
| `InputHandler` | 处理用户输入 | `handler.process_events()` |
| `StatisticsCollector` | 收集统计数据 | `collector.get_statistics(...)` |

---

## 🚀 快速擴展

### 添加新行為（最常見）

```python
# 1. 定義行為類
class MyBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context):
        # 你的邏輯
        return desired_speed

# 2. 在 Car.__init__ 中添加
self._behaviors.append(MyBehavior())
```

### 添加新渲染器

```python
# 1. 創建渲染類
class MyRenderer(IDrawable):
    def draw(self, screen):
        # 你的繪製邏輯
        pass

# 2. 在 SceneRenderer.render 中調用
my_renderer = MyRenderer()
my_renderer.draw(self._screen)
```

### 添加新車輛類型

```python
# 1. 實現 IVehicle
class Truck(IVehicle):
    def update(self, context): pass
    def draw(self, screen): pass
    # 其他屬性

# 2. 在 CarFactory 中使用
def create_truck(self) -> Truck:
    return Truck(...)
```

---

## 🧪 測試模板

### 測試行為

```python
def test_my_behavior():
    # 設置
    config = SimulationConfig()
    car = Car(0, 0, 0, config)
    
    context = DrivingContext(
        config=config,
        traffic_light=mock_light,
        nearby_vehicles=[]
    )
    
    # 執行
    behavior = MyBehavior()
    speed = behavior.calculate_desired_speed(car, context)
    
    # 驗證
    assert speed == expected_speed
```

### 測試引擎

```python
def test_engine_update():
    config = SimulationConfig()
    engine = SimulationEngine(config)
    engine.initialize()
    
    spawner = CarSpawner(CarFactory(config), config)
    initial_count = len(engine.vehicles)
    
    engine.update(spawner)
    
    assert len(engine.vehicles) >= initial_count
```

---

## ⌨️ 快捷鍵

| 鍵 | 功能 |
|----|------|
| SPACE | 暫停/恢復 |
| S | 顯示/隱藏統計 |
| UP | 增加綠燈時長（+10ms） |
| DOWN | 減少綠燈時長（-10ms） |
| R | 重置模擬 |
| ESC/X | 退出程式 |

---

## 📊 設計模式總覽

### 使用的設計模式

| 模式 | 位置 | 目的 |
|------|------|------|
| 🎯 **策略模式** | `DrivingBehavior` | 靈活的行為組合 |
| 🔄 **狀態機** | `TrafficLightStateMachine` | 清晰的狀態轉換 |
| 🏭 **工廠模式** | `CarFactory` | 統一的對象創建 |
| 🧩 **組合模式** | `SceneRenderer` | 渲染器協調 |
| 💉 **依賴注入** | 构造函数+DrivingContext | 減少耦合 |
| 🎨 **模板方法** | `IUpdatable`/`IDrawable` | 統一接口 |

---

## 📈 性能建議

### 優化方向

1. **對象池** - 重用汽車對象

```python
class CarPool:
    def acquire(self): ...
    def release(self, car): ...
```

2. **空間分割** - 加速碰撞檢測

```python
class QuadTree:
    def insert(self, car): ...
    def query(self, rect): ...
```

3. **批量渲染** - 減少 draw call

```python
# 收集所有頂點後一次性繪製
```

---

## 🔍 代碼定位速查

### 找不同的代碼位置？

| 功能 | 位置 | 代碼行 |
|------|------|--------|
| 交通燈狀態轉換 | `TrafficLightStateMachine.transition()` | ~125 |
| 汽車速度更新 | `Car.update()` | ~275 |
| 駕駛行為計算 | `DrivingBehavior.calculate_desired_speed()` | ~185 |
| 場景渲染 | `SceneRenderer.render()` | ~340 |
| 輸入處理 | `InputHandler.process_events()` | ~405 |
| 模擬主循環 | `TrafficSimulatorApp.run()` | ~575 |

---

## 💡 常見問題

### Q1: 如何改變汽車的最大速度？

**A:** 修改 `SimulationConfig.max_speed`

```python
config = SimulationConfig(max_speed=12)
```

### Q2: 如何添加新的駕駛行為？

**A:** 繼承 `DrivingBehavior` 並在 `Car.__init__` 中添加

### Q3: 如何修改交通燈時長？

**A:** 在遊戲中按 UP/DOWN，或修改配置

```python
config = SimulationConfig(green_duration=180)
```

### Q4: 如何添加新的車道？

**A:** 修改 `SimulationConfig.num_lanes`

```python
config = SimulationConfig(num_lanes=6)
```

### Q5: 怎樣測試新行為？

**A:** 使用提供的測試模板創建單元測試

---

## 🎓 進階主題

### 添加事件系統

```python
class EventBus:
    def publish(self, event_type, data):
        for listener in self.listeners[event_type]:
            listener(data)

# 使用
bus.publish('car_spawned', car)
bus.publish('light_changed', new_state)
```

### 添加配置文件支持

```python
import json

with open('config.json') as f:
    data = json.load(f)
    config = SimulationConfig(**data)
```

### 添加數據持久化

```python
class SimulationState:
    def save(self, filename):
        # 保存狀態
        pass
    
    @staticmethod
    def load(filename):
        # 加載狀態
        pass
```

---

## 📚 參考文獻

- **SOLID 原則**：Uncle Bob 提出的面向對象設計五大原則
- **設計模式**：Gang of Four 設計模式
- **Python 最佳實踐**：PEP 8, PEP 20

---

## ✅ 檢查清單

重構完成度檢查：

- ✅ S - 單一責任：每個類職責明確
- ✅ O - 開放封閉：支持擴展不需修改
- ✅ L - 里氏替換：統一的接口
- ✅ I - 介面隔離：細化的接口
- ✅ D - 依賴反轉：依賴抽象

重構結果：

- ✅ 代碼組織清晰
- ✅ 易於擴展
- ✅ 易於測試
- ✅ 易於維護
