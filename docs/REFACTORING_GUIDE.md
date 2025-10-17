# Traffic Simulator - SOLID 原則重構指南

## 重構概述

本文檔說明根據 SOLID 原則對交通模擬器的重構。

## SOLID 原則應用

### 1. **S - Single Responsibility Principle (單一責任原則)**

**問題**：原始代碼中，`TrafficSimulation` 類負責：

- 初始化 pygame
- 管理汽車生成
- 處理輸入
- 更新狀態
- 渲染所有內容

**解決方案**：

- `SimulationEngine` - 核心模擬邏輯
- `InputHandler` - 輸入處理
- `SceneRenderer` - 場景渲染
- `CarSpawner` - 汽車生成管理
- `StatisticsCollector` - 統計收集
- `TrafficSimulatorApp` - 應用協調器

### 2. **O - Open/Closed Principle (開放封閉原則)**

**問題**：很難添加新的駕駛行為或渲染器，需要修改現有代碼。

**解決方案**：

- 創建 `DrivingBehavior` 抽象類
  - `TrafficLightAwareBehavior` - 交通燈感知
  - `CollisionAvoidanceBehavior` - 碰撞迴避
  - 易於添加新行為而無需修改 `Car` 類

- 創建渲染器層次
  - `RoadRenderer` - 渲染道路
  - `TrafficLightZoneRenderer` - 渲染檢測區域
  - `SceneRenderer` - 協調渲染

### 3. **L - Liskov Substitution Principle (里氏替換原則)**

**解決方案**：

- `IVehicle` 接口確保所有車輛可互相替換
- `ITrafficLight` 接口確保交通燈實現可互相替換
- `IDrawable` 和 `IUpdatable` 接口統一對象行為

### 4. **I - Interface Segregation Principle (介面隔離原則)**

**問題**：物件之間耦合度高，難以測試和擴展。

**解決方案**：

- 分離 `IUpdatable` 和 `IDrawable` 接口
- `DrivingContext` 只傳遞必要的信息給行為
- 專門的工廠類 (`CarFactory`)
- 專門的配置類 (`SimulationConfig`, `ColorScheme`)

### 5. **D - Dependency Inversion Principle (依賴反轉原則)**

**解決方案**：

- 高層模組 (`TrafficSimulatorApp`) 依賴抽象 (`IVehicle`, `ITrafficLight`)
- 低層模組 (`Car`, `TrafficLight`) 實現抽象
- 依賴注入通過配置對象 (`SimulationConfig`)

## 主要改進

### 結構改進

```txt
原始結構：
- TrafficSimulation (做所有事)
- Car
- TrafficLight

新結構：
- SimulationEngine (核心邏輯)
- Car (實現 IVehicle)
- DrivingBehavior (可擴展行為)
- TrafficLight (實現 ITrafficLight)
- InputHandler
- SceneRenderer
- CarFactory & CarSpawner
- StatisticsCollector
- TrafficSimulatorApp (協調器)
```

### 易於擴展

添加新功能無需修改現有代碼：

- **新駕駛行為**：繼承 `DrivingBehavior`
- **新渲染器**：實現 `IDrawable` 和 `IUpdatable`
- **新車型**：繼承 `IVehicle`
- **配置變更**：修改 `SimulationConfig`

### 易於測試

- 可以單獨測試每個組件
- 可以注入模擬依賴
- 邏輯與渲染分離

### 易於維護

- 清晰的責任分界線
- 減少耦合
- 更好的代碼組織
- 類型提示和文檔
