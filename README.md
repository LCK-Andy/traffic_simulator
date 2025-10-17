# 🚗 交通流模擬器 - SOLID 原則重構版本

## 概述

此項目是原始交通模擬器的完整重構，應用了 SOLID 設計原則以提高代碼質量、可維護性和可擴展性。

## ✨ 重構特色

- ✅ Single Responsibility - 每個類職責單一明確
- ✅ Open/Closed - 對擴展開放，對修改封閉
- ✅ Liskov Substitution - 統一的接口設計
- ✅ Interface Segregation - 細化的接口
- ✅ Dependency Inversion - 依賴抽象而非具體

## 📁 文件清單

```
traffic_simulator/
├── main.py                      ⭐ 重構後的程式碼
├── main.py.bak                  備份：原始代碼
├── README.md                    此文件
├── SOLID_REFACTORING.md         詳細的 SOLID 應用
├── REFACTORING_SUMMARY.md       重構總結
├── QUICK_REFERENCE.md           快速參考
└── CHANGELOG.md                 變更日誌
```

## 🚀 快速開始

```bash
python3 main.py
```

### 控制方式

- SPACE - 暫停/恢復
- S - 顯示/隱藏統計
- UP - 增加綠燈時長
- DOWN - 減少綠燈時長
- R - 重置模擬

## 📚 文檔導航

1. **README.md** - 此文件（快速概述）
2. **QUICK_REFERENCE.md** - 快速查找類和方法
3. **SOLID_REFACTORING.md** - SOLID 原則詳解
4. **REFACTORING_SUMMARY.md** - 重構總結
5. **CHANGELOG.md** - 變更記錄

## 🏗️ 核心改進

### 從單一大類分解為 24 個單一職責的類

**原始結構：**

- TrafficSimulation（做所有事）
- Car
- TrafficLight

**重構結構：**

- SimulationEngine（核心邏輯）
- InputHandler（輸入）
- SceneRenderer（渲染）
- CarSpawner（生成）
- 以及更多...

## 💡 設計模式應用

- 策略模式 - DrivingBehavior
- 狀態機 - TrafficLightStateMachine
- 工廠模式 - CarFactory
- 組合模式 - SceneRenderer

## 🚀 易於擴展

```python
# 添加新行為
class MyBehavior(DrivingBehavior):
    def calculate_desired_speed(self, car, context):
        return desired_speed

car._behaviors.append(MyBehavior())
```

## ✅ 質量改進

| 指標 | 改進 |
|------|------|
| 代碼組織 | 清晰的層次結構 |
| 可維護性 | 責任分離 |
| 可擴展性 | 開放/封閉原則 |
| 可測試性 | 單元測試支持 |

## 📊 統計

| 項目 | 原始 | 重構 |
|------|------|------|
| 行數 | 266 | 694 |
| 類數 | 4 | 24 |
| 耦合度 | 高 | 低 |

**功能完全相同！** ✅

## 🎓 推薦閱讀順序

1. 運行程式了解功能
2. 閱讀 QUICK_REFERENCE.md 了解類
3. 閱讀 SOLID_REFACTORING.md 理解設計
4. 閱讀 main.py 代碼實現

## 🎯 下一步

- 研究 DrivingBehavior 策略模式
- 了解 TrafficLightStateMachine 狀態機
- 學習如何添加新功能
- 嘗試編寫測試
