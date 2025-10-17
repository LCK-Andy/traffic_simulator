# 交通模擬器 - SOLID 原則重構

## 📋 概述

原始程式碼已根據 SOLID 原則進行了全面重構。此次重構大幅改進了代碼的可維護性、可擴展性和可測試性。

---

## 🎯 SOLID 原則應用

### 1️⃣ **S - Single Responsibility Principle（單一責任原則）**

**問題（原始代碼）：**

- `TrafficSimulation` 類負責太多職責：
  - pygame 初始化和顯示管理
  - 汽車生成和管理
  - 輸入處理
  - 狀態更新
  - 渲染和統計

**解決方案（重構後）：**
每個類只負責一項功能：

| 類名 | 責任 |
|------|------|
| `SimulationConfig` | 配置管理 |
| `SimulationEngine` | 核心模擬邏輯 |
| `InputHandler` | 用戶輸入處理 |
| `CarSpawner` | 汽車生成管理 |
| `SceneRenderer` | 場景渲染 |
| `StatisticsCollector` | 統計數據收集 |
| `TrafficSimulatorApp` | 應用程序協調 |

---

### 2️⃣ **O - Open/Closed Principle（開放封閉原則）**

**問題（原始代碼）：**

- 添加新的駕駛行為需要修改 `Car` 類
- 無法輕鬆擴展系統功能

**解決方案（重構後）：**

#### 使用策略模式添加新行為

```python
# 抽象基類
class DrivingBehavior(ABC):
    @abstractmethod
    def calculate_desired_speed(self, car: 'Car', context: 'DrivingContext') -> float:
        pass

# 現有行為
class TrafficLightAwareBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context) -> float:
        # 實現交通燈感知邏輯
        pass

class CollisionAvoidanceBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context) -> float:
        # 實現碰撞迴避邏輯
        pass

# 添加新行為（無需修改現有代碼）
class LaneChangeBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context) -> float:
        # 實現車道變更邏輯
        pass
```

**優勢：**

- ✅ 對擴展開放：可添加無限多的新行為
- ✅ 對修改封閉：無需改動 `Car` 或其他類

---

### 3️⃣ **L - Liskov Substitution Principle（里氏替換原則）**

**解決方案（重構後）：**

#### 統一的接口

```python
# 所有可更新的對象
class IUpdatable(ABC):
    @abstractmethod
    def update(self) -> None:
        pass

# 所有可繪製的對象
class IDrawable(ABC):
    @abstractmethod
    def draw(self, screen: pygame.Surface) -> None:
        pass

# 所有車輛都可互相替換
class IVehicle(IUpdatable, IDrawable):
    @property
    @abstractmethod
    def position_x(self) -> float:
        pass
    # ... 其他屬性
```

**優勢：**

- ✅ 可以使用任何實現這些接口的對象
- ✅ 新的車型只需實現 `IVehicle` 即可
- ✅ 易於進行多態操作

---

### 4️⃣ **I - Interface Segregation Principle（介面隔離原則）**

**問題（原始代碼）：**

- 物件之間耦合度高
- `Car` 需要訪問整個 `TrafficSimulation` 對象

**解決方案（重構後）：**

#### 最小化接口依賴

```python
# 只傳遞必要信息的上下文
@dataclass
class DrivingContext:
    config: SimulationConfig
    traffic_light: ITrafficLight = None
    nearby_vehicles: List[IVehicle] = None

# Car 只依賴於需要的接口
class Car(IVehicle):
    def update(self, context: DrivingContext) -> None:
        # 只需要 DrivingContext 中的必要信息
        pass
```

**優勢：**

- ✅ 減少耦合
- ✅ 便於單元測試（易於構造模擬對象）
- ✅ 提高代碼的可重用性

---

### 5️⃣ **D - Dependency Inversion Principle（依賴反轉原則）**

**問題（原始代碼）：**

- 高層模組依賴低層模組的具體實現
- 難以進行單元測試

**解決方案（重構後）：**

#### 依賴於抽象而不是具體實現

```python
# ❌ 不好的做法（原始）
class TrafficSimulation:
    def update(self):
        for car in self.cars:
            car.update(self.cars, self.traffic_light)

# ✅ 好的做法（重構）
class SimulationEngine:
    def update(self, spawner: CarSpawner) -> None:
        context = DrivingContext(
            config=self._config,
            traffic_light=self._traffic_light,      # ITrafficLight 接口
            nearby_vehicles=self._vehicles
        )
        for vehicle in self._vehicles:
            vehicle.update(context)  # IVehicle 接口
```

**架構圖：**

```
高層 (TrafficSimulatorApp)
    ↓
抽象層 (ITrafficLight, IVehicle, IUpdatable, IDrawable)
    ↑
低層 (TrafficLight, Car, DrivingBehavior等)
```

**優勢：**

- ✅ 高層模組不依賴低層模組的改變
- ✅ 易於添加新的實現
- ✅ 支持依賴注入進行測試

---

## 📊 架構改進

### 原始架構

```
TrafficSimulation
├── Car (多個)
├── TrafficLight
└── [混合的 I/O、更新、渲染邏輯]
```

### 重構後架構

```
TrafficSimulatorApp (協調者)
├── SimulationEngine (邏輯)
│   ├── Car (IVehicle 實現)
│   │   ├── DrivingBehavior (策略)
│   │   ├── TrafficLightAwareBehavior
│   │   └── CollisionAvoidanceBehavior
│   └── TrafficLight (ITrafficLight 實現)
│       └── TrafficLightStateMachine
├── SceneRenderer (渲染)
│   ├── RoadRenderer
│   └── TrafficLightZoneRenderer
├── InputHandler (輸入)
├── CarSpawner (生成)
│   └── CarFactory
├── StatisticsCollector (統計)
└── UIRenderer (UI)
```

---

## 🚀 易擴展性示例

### 添加新的駕駛行為

```python
# 只需 3 個步驟，無需修改現有代碼

# 1. 定義新行為
class RushHourBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car: Car, context: DrivingContext) -> float:
        # 根據車流量調整速度
        if len(context.nearby_vehicles) > 10:
            return context.config.max_speed * 0.6
        return context.config.max_speed

# 2. 添加到汽車
class Car(IVehicle):
    def __init__(self, x: float, y: float, lane: int, config: SimulationConfig):
        self._behaviors: List[DrivingBehavior] = [
            TrafficLightAwareBehavior(),
            CollisionAvoidanceBehavior(),
            RushHourBehavior(),  # 新行為
        ]
```

### 添加新的渲染器

```python
# 添加自定義渲染器

class WeatherRenderer(IDrawable):
    def draw(self, screen: pygame.Surface) -> None:
        # 繪製天氣效果
        pass

class SceneRenderer:
    def render(self, traffic_light: ITrafficLight, vehicles: List[IVehicle]) -> None:
        # ... 現有渲染代碼 ...
        weather_renderer = WeatherRenderer()
        weather_renderer.draw(self._screen)  # 新增
```

---

## 🧪 可測試性改進

### 原始代碼的測試困難

```python
# ❌ 難以測試
def test_car_behavior():
    # 需要創建整個 TrafficSimulation
    sim = TrafficSimulation()
    car = sim.cars[0]
    car.update(sim.cars, sim.traffic_light)
    # 很難隔離和測試 car.update()
```

### 重構後的測試

```python
# ✅ 易於測試
def test_traffic_light_aware_behavior():
    config = SimulationConfig()
    car = Car(0, 0, 0, config)
    
    # 創建模擬對象
    mock_light = Mock(spec=ITrafficLight)
    mock_light.position = (100, 0)
    mock_light.state = TrafficLightState.RED
    
    context = DrivingContext(
        config=config,
        traffic_light=mock_light,
        nearby_vehicles=[]
    )
    
    behavior = TrafficLightAwareBehavior()
    speed = behavior.calculate_desired_speed(car, context)
    
    assert speed < config.max_speed  # 應該減速
```

---

## 📈 改進指標

| 指標 | 原始代碼 | 重構後 | 改進 |
|------|---------|-------|------|
| **類的責任數** | 8+ | 1-2 | ✅ 大幅降低 |
| **耦合度** | 高 | 低 | ✅ 顯著降低 |
| **可擴展性** | 差 | 優秀 | ✅ 極大提升 |
| **可測試性** | 低 | 高 | ✅ 大幅提升 |
| **代碼行數** | 266 | 694 | 代碼組織更清晰 |

---

## 💡 關鍵改進點

1. **配置管理** - `SimulationConfig` 將所有常數和配置集中管理
2. **策略模式** - `DrivingBehavior` 允許靈活添加新行為
3. **狀態機** - `TrafficLightStateMachine` 清晰管理交通燈狀態
4. **工廠模式** - `CarFactory` 統一創建汽車對象
5. **組合模式** - `SceneRenderer` 協調多個渲染器
6. **依賴注入** - 通過 `DrivingContext` 注入依賴
7. **分層架構** - 清晰的應用層、業務邏輯層、數據層

---

## 🔄 數據流

```
用戶輸入 (InputHandler)
    ↓
應用協調 (TrafficSimulatorApp)
    ↓
引擎更新 (SimulationEngine)
    ├─→ 生成汽車 (CarSpawner)
    ├─→ 更新交通燈 (TrafficLight)
    ├─→ 更新汽車 (Car.update with DrivingContext)
    │   └─→ 應用行為 (DrivingBehavior策略)
    └─→ 收集統計 (StatisticsCollector)
    ↓
場景渲染 (SceneRenderer)
    ├─→ 渲染道路 (RoadRenderer)
    ├─→ 渲染區域 (TrafficLightZoneRenderer)
    ├─→ 渲染交通燈 (TrafficLight.draw)
    ├─→ 渲染汽車 (Car.draw)
    └─→ 渲染 UI (UIRenderer)
    ↓
顯示到屏幕
```

---

## 🎓 學習資源

- SOLID 原則：<https://en.wikipedia.org/wiki/SOLID>
- 設計模式：<https://refactoring.guru/design-patterns>
- Clean Code: Robert C. Martin
