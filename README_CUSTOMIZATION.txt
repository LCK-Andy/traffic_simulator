"""Quick reference examples for traffic light customization."""

# 📝 自訂交通燈位置快速參考

# ==========================================
# 最簡單的方法: 直接修改 main.py
# ==========================================

# 1. 只需修改這些值在 main.py 中:

config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],   # ← 改這裡 (水平燈 X 座標)
    traffic_light_y_list=[150, 300, 450],   # ← 改這裡 (垂直燈 Y 座標)
    enable_vertical_road=True                # ← 改這裡 (是否啟用垂直道路)
)


# ==========================================
# 常見配置模板 (複製即用)
# ==========================================

# 模板 1: 只有水平燈
"""
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    enable_vertical_road=False
)
"""

# 模板 2: 只有垂直燈
"""
config = SimulationConfig(
    traffic_light_x_list=[],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)
"""

# 模板 3: 簡單十字路口
"""
config = SimulationConfig(
    traffic_light_x_list=[300, 900],
    traffic_light_y_list=[150, 450],
    enable_vertical_road=True
)
"""

# 模板 4: 複雜交叉口 (3x3)
"""
config = SimulationConfig(
    traffic_light_x_list=[300, 600, 900],
    traffic_light_y_list=[150, 300, 450],
    enable_vertical_road=True
)
"""

# 模板 5: 高速公路
"""
config = SimulationConfig(
    window_width=1500,
    window_height=300,
    num_lanes=2,
    traffic_light_x_list=[250, 550, 850, 1150],
    enable_vertical_road=False
)
"""


# ==========================================
# 位置計算公式
# ==========================================

def calculate_positions(count, max_value):
    """均勻分佈 N 個燈在 max_value 範圍內."""
    spacing = max_value // (count + 1)
    return [spacing * i for i in range(1, count + 1)]

# 例: 4 個燈均勻分佈在寬度 1200 中
# positions = calculate_positions(4, 1200)  # [240, 480, 720, 960]


# ==========================================
# 預配置場景
# ==========================================

SCENARIOS = {
    "highway": {
        "traffic_light_x_list": [250, 550, 850, 1150],
        "enable_vertical_road": False,
        "description": "高速公路配置"
    },
    
    "simple_intersection": {
        "traffic_light_x_list": [300, 900],
        "traffic_light_y_list": [150, 450],
        "enable_vertical_road": True,
        "description": "簡單十字路口"
    },
    
    "complex_intersection": {
        "traffic_light_x_list": [300, 600, 900],
        "traffic_light_y_list": [150, 300, 450],
        "enable_vertical_road": True,
        "description": "複雜交叉口 (3x3)"
    },
    
    "horizontal_only": {
        "traffic_light_x_list": [300, 600, 900],
        "enable_vertical_road": False,
        "description": "只有水平道路"
    },
    
    "vertical_only": {
        "traffic_light_x_list": [],
        "traffic_light_y_list": [150, 450],
        "enable_vertical_road": True,
        "description": "只有垂直道路"
    }
}


# ==========================================
# 使用預配置
# ==========================================

def use_scenario(scenario_name):
    """使用預定義場景."""
    from config import SimulationConfig
    
    if scenario_name not in SCENARIOS:
        print(f"❌ 場景 '{scenario_name}' 不存在")
        return None
    
    scenario = SCENARIOS[scenario_name]
    config = SimulationConfig(**scenario)
    return config

# 例: config = use_scenario("complex_intersection")


# ==========================================
# 驗證配置
# ==========================================

def print_config_info(config):
    """打印配置信息."""
    print(f"窗口大小: {config.window_width} × {config.window_height}")
    print(f"車道數: {config.num_lanes}")
    print(f"水平交通燈: {len(config.traffic_light_x_list)}")
    print(f"垂直交通燈: {len(config.traffic_light_y_list)}")
    print(f"水平位置: {config.traffic_light_x_list}")
    print(f"垂直位置: {config.traffic_light_y_list}")
    print(f"垂直道路啟用: {config.enable_vertical_road}")


# ==========================================
# 一行命令啟動
# ==========================================

# 水平燈
# python -c "from config import SimulationConfig; from engine import TrafficSimulatorApp; config = SimulationConfig(traffic_light_x_list=[300, 600, 900], enable_vertical_road=False); app = TrafficSimulatorApp(config); app.run()"

# 垂直燈
# python -c "from config import SimulationConfig; from engine import TrafficSimulatorApp; config = SimulationConfig(traffic_light_y_list=[150, 450]); app = TrafficSimulatorApp(config); app.run()"

# 十字路口
# python -c "from config import SimulationConfig; from engine import TrafficSimulatorApp; config = SimulationConfig(traffic_light_x_list=[300, 900], traffic_light_y_list=[150, 450]); app = TrafficSimulatorApp(config); app.run()"


# ==========================================
# 坐標參考
# ==========================================

# 標準窗口 1200×600:
# 
# 水平燈:
#   ├─ X=300  (四分之一處)
#   ├─ X=600  (中間)
#   └─ X=900  (四分之三處)
#   Y=270 (固定)
#
# 垂直燈:
#   ├─ Y=150  (上方)
#   ├─ Y=300  (中間)
#   └─ Y=450  (下方)
#   X=270 (固定)


# ==========================================
# 快速調整
# ==========================================

# 要改變燈的位置，只需修改這些列表中的數字:

# 少燈:
traffic_light_x_list = [600]                    # 1 個燈

# 多燈:
traffic_light_x_list = [200, 500, 800, 1100]   # 4 個燈

# 不均勻:
traffic_light_x_list = [200, 400, 1000]        # 左+中+右

# 密集:
traffic_light_x_list = [400, 500, 600, 700, 800]  # 密集分佈


# ==========================================
# 需要幫助?
# ==========================================

# 1. 查看完整指南:     TRAFFIC_LIGHT_CUSTOMIZATION.md
# 2. 查看快速參考:     QUICK_REFERENCE.md
# 3. 查看範例:         examples_custom_config.py
# 4. 使用生成器:       python config_generator.py
# 5. 查看此檔案:       README_CUSTOMIZATION.txt
