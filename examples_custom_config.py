"""Examples of custom traffic light configurations."""

from config import SimulationConfig
from engine import TrafficSimulatorApp


# 示例 1: 預設配置
def example_default():
    """Use default configuration with 3 horizontal and 3 vertical traffic lights."""
    config = SimulationConfig()
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 2: 只有水平道路
def example_horizontal_only():
    """Configure only horizontal road with 3 traffic lights."""
    config = SimulationConfig(
        traffic_light_x_list=[300, 600, 900],
        enable_vertical_road=False
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 3: 只有垂直道路
def example_vertical_only():
    """Configure only vertical road with 2 traffic lights."""
    config = SimulationConfig(
        traffic_light_x_list=[],
        traffic_light_y_list=[200, 400],
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 4: 4x2 交叉路口
def example_4x2_intersection():
    """Create a 4x2 intersection with 8 traffic lights total."""
    config = SimulationConfig(
        window_width=1400,
        window_height=600,
        # 4 horizontal traffic lights (left to right)
        traffic_light_x_list=[250, 550, 850, 1150],
        # 2 vertical traffic lights (top to bottom)
        traffic_light_y_list=[200, 400],
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 5: 不均勻分佈
def example_uneven_distribution():
    """Create an intersection with uneven traffic light distribution."""
    config = SimulationConfig(
        # Horizontal lights: concentrated at left and right
        traffic_light_x_list=[200, 400, 1000],
        # Vertical lights: concentrated in middle
        traffic_light_y_list=[300],
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 6: 單一十字路口
def example_single_intersection():
    """Create a simple single intersection (1 horizontal, 1 vertical light)."""
    config = SimulationConfig(
        window_width=600,
        window_height=400,
        num_lanes=3,
        traffic_light_x_list=[300],
        traffic_light_y_list=[200],
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 7: 多個交叉口 (3x3 網格)
def example_3x3_grid():
    """Create a 3x3 grid of intersections."""
    config = SimulationConfig(
        window_width=1200,
        window_height=900,
        num_lanes=5,
        # 3 horizontal rows
        traffic_light_x_list=[300, 600, 900],
        # 3 vertical columns
        traffic_light_y_list=[225, 450, 675],
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 8: 高速公路配置
def example_highway():
    """Configure as a highway with 5 horizontal traffic lights."""
    config = SimulationConfig(
        window_width=1500,
        window_height=300,
        num_lanes=2,
        traffic_light_x_list=[200, 450, 700, 950, 1200],
        enable_vertical_road=False
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 9: 高流量十字路口
def example_high_traffic_intersection():
    """Create a high-traffic intersection configuration."""
    config = SimulationConfig(
        window_width=1200,
        window_height=600,
        num_lanes=6,
        # More horizontal lights
        traffic_light_x_list=[250, 500, 750, 1000],
        # More vertical lights
        traffic_light_y_list=[150, 300, 450],
        enable_vertical_road=True,
        # Increase traffic
        spawn_rate=5,
        spawn_chance=0.9
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 10: 自訂配置類
class CustomIntersectionConfig(SimulationConfig):
    """Custom configuration class for reusable intersection setup."""

    def __init__(self, 
                 horizontal_positions=None,
                 vertical_positions=None,
                 high_traffic=False):
        """Initialize custom intersection.
        
        Args:
            horizontal_positions: List of x-coordinates for horizontal lights
            vertical_positions: List of y-coordinates for vertical lights
            high_traffic: Whether to enable high traffic mode
        """
        if horizontal_positions is None:
            horizontal_positions = [300, 600, 900]
        if vertical_positions is None:
            vertical_positions = [150, 450]

        spawn_rate = 5 if high_traffic else 10
        spawn_chance = 0.9 if high_traffic else 0.7

        super().__init__(
            traffic_light_x_list=horizontal_positions,
            traffic_light_y_list=vertical_positions,
            enable_vertical_road=len(vertical_positions) > 0,
            spawn_rate=spawn_rate,
            spawn_chance=spawn_chance
        )


# 示例 11: 使用自訂配置類
def example_custom_class():
    """Use custom configuration class."""
    config = CustomIntersectionConfig(
        horizontal_positions=[200, 600, 1000],
        vertical_positions=[200, 400],
        high_traffic=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


# 示例 12: 動態生成交通燈位置
def example_dynamic_positions():
    """Generate traffic light positions dynamically."""
    num_horizontal = 4
    num_vertical = 3
    
    # Generate evenly spaced horizontal positions
    h_spacing = 1200 // (num_horizontal + 1)
    horizontal_positions = [h_spacing * i for i in range(1, num_horizontal + 1)]
    
    # Generate evenly spaced vertical positions
    v_spacing = 600 // (num_vertical + 1)
    vertical_positions = [v_spacing * i for i in range(1, num_vertical + 1)]
    
    print(f"Generated horizontal positions: {horizontal_positions}")
    print(f"Generated vertical positions: {vertical_positions}")
    
    config = SimulationConfig(
        traffic_light_x_list=horizontal_positions,
        traffic_light_y_list=vertical_positions,
        enable_vertical_road=True
    )
    app = TrafficSimulatorApp(config)
    app.run()


if __name__ == "__main__":
    # 執行示例: 取消註解想要執行的示例
    
    # example_default()
    # example_horizontal_only()
    # example_vertical_only()
    # example_4x2_intersection()
    # example_uneven_distribution()
    # example_single_intersection()
    # example_3x3_grid()
    # example_highway()
    # example_high_traffic_intersection()
    # example_custom_class()
    example_dynamic_positions()
